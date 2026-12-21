from __future__ import annotations

import os
import platform
import warnings
from typing import TYPE_CHECKING, Annotated, Any, cast

if TYPE_CHECKING:
    from fastapi import FastAPI, Request
    from redis.asyncio import Redis

    from .compat import Self
else:
    try:
        from redis.asyncio import Redis
    except ImportError:  # pragma: no cover
        import types
        from contextlib import AbstractAsyncContextManager

        class Redis(AbstractAsyncContextManager):  # type:ignore[no-redef]
            def __init__(self, *args: Any, **kwargs: Any) -> None: ...
            async def __aexit__(
                self,
                exc_type: type[BaseException] | None,
                exc_val: BaseException | None,
                exc_tb: types.TracebackType | None,
            ) -> bool | None: ...
            async def ping(self) -> bool:
                return False


def ensure_redis_is_installed() -> None:
    try:
        import redis  # NOQA:F401
    except ImportError:
        raise RuntimeError(
            "AsyncRedis requires redis to be installed. \n"
            "You can install it with: \n\n"
            "    pip install redis\n"
            "Or:\n"
            '    pip install "asynctor[redis]"\n'
        ) from None


def _get_app_state(app: Any) -> Any | None:
    if app is None or isinstance(app, str):
        return None
    fastapi_app = getattr(app, "app", app)
    return getattr(fastapi_app, "state", None)


class RedisClient(Redis):  # ty: ignore[unsupported-base]
    def __init__(
        self, *, protocol: int | None = None, **kw: Annotated[Any, "Same as redis.asyncio.Redis"]
    ) -> None:
        """Expand `redis.asyncio.Redis` to auto load REDIS_HOST from os environ,
        if host parameter not explicitly set.

        Example::

            import os
            os.environ['REDIS_HOST'] = '192.168.0.2'
            r = RedisClient()
            assert r.connection_pool.connection_kwargs['host'] == '192.168.0.2'

            r = RedisClient(host='127.0.0.1')
            assert r.connection_pool.connection_kwargs['host'] == '127.0.0.1'

        """
        default_host = ("localhost", "127.0.0.1")
        if "host" not in kw and (host := os.getenv("REDIS_HOST")) and host not in default_host:
            warnings.warn(f"Use {host!r} as redis host from env REDIS_HOST", stacklevel=2)
            kw["host"] = host
        if protocol is not None:
            kw["protocol"] = protocol
        elif (not (h := kw.get("host")) or h in default_host) and platform.system() == "Windows":
            # Local Redis on Windows is typically version 5.0
            # Explicitly set protocol to 2 to avoid HELLO command errors
            kw["protocol"] = 2
        super().__init__(**kw)


class TimedRedis(RedisClient):
    def __init__(
        self, check_connection: bool = True, **kw: Annotated[Any, "Same as redis.asyncio.Redis"]
    ) -> None:
        kw.setdefault("socket_connect_timeout", 3)
        kw.setdefault("socket_timeout", 2)
        kw.setdefault("retry_on_timeout", False)
        super().__init__(**kw)
        self._check_connection = check_connection

    async def __aenter__(self) -> Self:
        if not hasattr(self, "aclose"):
            ensure_redis_is_installed()
        # Check connection when app startup
        if self._check_connection:
            await self.ping()
        return self


class AsyncRedis(TimedRedis):
    """Async redis client for FastAPI

    Usage::
        >>> from contextlib import asynccontextmanager
        >>> from fastapi import FastAPI, Request
        >>> @asynccontextmanager
        ... async def lifespan(fastapi_app: FastAPI):
        ...     async with AsyncRedis(fastapi_app):
        ...         yield
        ...
        >>> app = FastAPI(lifespan=lifespan)
        >>> @app.get('/keys')
        ... async def show_redis_keys(request: Request) -> list[str]:
        ...     redis: AsyncRedis = AsyncRedis(request)
        ...     return await redis.keys()
        ...
        >>> async def use_outside_fastapi():
        ...     async with AsyncRedis(host='localhost') as redis:
        ...         keys: list[str] = await redis.keys()
        ...
    """

    def __new__(
        cls,
        app: FastAPI | Request | Annotated[str, "redis host, e.g.: 127.0.0.1"] | None = None,
        check_connection: bool = True,
        **kw: Annotated[Any, "kwargs that pass to the Redis class"],
    ) -> Self:
        """Create a new redis instance or get the redis instance from fastapi state

        :param app: fastapi/fastapi.Request/redis host, if None get redis host from os environ
        :param check_connection: whether check redis host pingable when __aenter__
        :param kw: kwargs that pass to the Redis class when initial
        """
        if (state := _get_app_state(app)) is not None and (
            redis := getattr(state, "redis", None)
        ) is not None:
            # app isinstance of fastapi.FastAPI or fastapi.Request
            return cast("Self", redis)
        return super().__new__(cls)

    def __init__(
        self,
        app: FastAPI | Request | Annotated[str, "redis host, e.g.: 127.0.0.1"] | None = None,
        check_connection: bool = True,
        **kw: Annotated[Any, "kwargs that pass to the Redis class"],
    ) -> None:
        """Create a new redis instance, and then mount to the state if app is a fastapi application

        :param app: fastapi/fastapi.Request/redis host, if None get redis host from os environ
        :param check_connection: whether check redis host pingable when __aenter__
        :param kw: kwargs that pass to the Redis class when initial
        """
        state = _get_app_state(app)
        if state is not None and getattr(state, "redis", None) is self:
            return
        if isinstance(app, str):
            kw.setdefault("host", app)
        super().__init__(**kw)
        if state is not None:
            # isinstance(app, FastAPI)
            state.redis = self
