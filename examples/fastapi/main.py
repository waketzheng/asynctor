from __future__ import annotations

from asynctor.contrib.fastapi import AsyncRedisDep, FastapiFactory
from pydantic import BaseModel

app = FastapiFactory.create(enable_timing=True)


@app.get("/redis/keys")
async def get_redis_keys(redis: AsyncRedisDep, pattern: str | None = None) -> list[str]:
    _cursor, keys = await redis.scan(0, pattern, count=10)
    return [i.decode() if isinstance(i, bytes) else i for i in keys]


class KeyValueExpire(BaseModel):
    key: str
    value: str
    expire: int | None = None


class MsgResponse(BaseModel):
    msg: str


@app.post("/redis/set", response_model=MsgResponse)
async def cache_to_redis(redis: AsyncRedisDep, data: KeyValueExpire) -> dict[str, str]:
    await redis.set(data.key, data.value, data.expire)
    return {"msg": "OK"}


@app.get("/redis/get")
async def get_cached_string_from_redis(redis: AsyncRedisDep, key: str) -> dict[str, str | None]:
    value = await redis.get(key)
    if isinstance(value, bytes):
        value = value.decode()
    elif value is not None and not isinstance(value, str):
        value = str(value)
    return {key: value}


if __name__ == "__main__":
    from asynctor.contrib.fastapi import runserver

    runserver(app)
