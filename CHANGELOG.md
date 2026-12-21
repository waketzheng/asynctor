# ChangeLog

### Unrelease

#### Added
- feat: support `AsyncRedisDep` for the FastAPI entrypoint

#### Changed
- Set default timeout for AsyncRedis

## 0.17

### [0.17.2](../../releases/tag/v0.17.2) - 2026-12-13

#### Added
- feat: support `cors_origins` for the FastAPI factory

### [0.17.1](../../releases/tag/v0.17.1) - 2026-12-04

#### Added
- feat: support `app: FastAPI = FastapiFactory.create()`

### [0.17.0](../../releases/tag/v0.17.0) - 2026-11-29

#### Changed
- The `reload` argument of `runserver` now defaults to `True` when `--prod` is not specified.

## 0.16

### [0.16.2](../../releases/tag/v0.16.2) - 2026-11-24

#### Added
- Support `asynctor[api]` for fastapi project

### [0.16.1](../../releases/tag/v0.16.1) - 2026-11-22

#### Changed

- feat: auto set `protocol=2` for local Redis on Windows
- refactor: only honor `REDIS_HOST` when not localhost
- warn: emit deprecation warning when using external `REDIS_HOST`'

### [0.16.0](../../releases/tag/v0.16.0) - 2026-11-02

#### Changed
- feat: use `anyio.AsyncContextManagerMixin` in `AsyncTestClient` and bump the anyio dependency to `>=4.10.0`
- refactor: use `monkeypatch.chdir` instead of `contextlib.chdir` for `tmp_workdir_fixture`

#### Fixes
- refactor: `FastJson.dumps(..., output=str)` no longer triggle mypy complaint

## 0.15

### [0.15.5](../../releases/tag/v0.15.5) - 2026-09-30

#### Added
- Add parameter `return_type` to improve type hints for `json_loads`/`FastJson.loads`

### [0.15.4](../../releases/tag/v0.15.4) - 2026-09-27

#### Fixes
- refactor: use `time.perf_counter` instead of `time.time` for cost calculating

### [0.15.3](../../releases/tag/v0.15.3) - 2026-09-20

#### Added
- feat: expose the `echo` parameter for runserver

### [0.15.2](../../releases/tag/v0.15.2) - 2026-09-06

#### Added
- feat: support passing a `pathlib.Path` instance to `FastJson.loads`

### [0.15.1](../../releases/tag/v0.15.1) - 2026-08-27

#### Fixes
- refactor: improve type hints of `aio.run_async`

### [0.15.0](../../releases/tag/v0.15.0) - 2026-08-23

#### Added
- feat: add `asynctor._types` module
- Use `Unpack[TypedDict]` to improve type hints of `kwargs`

#### Fixes
- fix: lint issues of ruff rule `ANN`

## 0.14

### [0.14.0](../../releases/tag/v0.14.0) - 2026-08-09

#### Added
- feat: add `Timer.utcnow` function

#### Changed
- refactor: use localtime zoneinfo for `Timer.now`

## 0.13

### [0.13.3](../../releases/tag/v0.13.3) - 2026-08-02
- refactor: add typos pre-commit hook and fix issues
- refactor: apply style of `ruff>=0.16`

### [0.13.2](../../releases/tag/v0.13.2) - 2026-07-10

#### Added
- feat: add `expand_user` function to `Shell` class
- feat: add `asynctor.utils.TempExtendSyspath`

#### Changed
- refactor: call `.resolve()` use abspath when `path` param of ExtendSyspath is pathlib.Path or None

### [0.13.1](../../releases/tag/v0.13.1) - 2026-07-05

#### Changed
- feat: prefer to use `anyio.current_time` when async with Timer
- refactor: simplify examples

#### Fixes
- refactor: simplify utils.AsyncTestClient

### [0.13.0](../../releases/tag/v0.13.0) - 2026-07-04

#### Added
- feat: prefer to use `httpx2` for the testing module (#33)

## 0.12

### [0.12.12](../../releases/tag/v0.12.12) - 2026-07-02

#### Added
- docs: add zensical documentation and publish to `waketzheng.github.io/asynctor/`

#### Changed
- refactor: use Coroutine instead of Awaitable for aio module to fix mypy complaints

#### Fixes
- refactor: improve type hints for `asynctor.contrib.fastapi.config_access_log`
- refactor: full test for utils module

### [0.12.11](../../releases/tag/v0.12.11) - 2026-06-10

#### Fixes
- fix: show Redis installation guidance when optional dependency is missing

#### Changed
- docs: add xlsx helper documentation

### [0.12.10](../../releases/tag/v0.12.10) - 2026-06-10

#### Fixes
- fix: preserve registered Redis connection options during FastAPI dependency reuse
- fix: avoid stale `sniffio` asyncio context when running async helpers
- fix: batch generator inputs correctly in `asynctor.aio.bulk_gather`
- fix: improve FastAPI client IP parsing for proxy headers
- fix: pass `check_connection` when registering Redis lifespan
- fix: pass `mount_lifespan` through `async_client_fixture`
- fix: avoid mutating keyword arguments in `Shell.run`

### [0.12.9](../../releases/tag/v0.12.9) - 2026-05-23

#### Changed
- refactor: expand JSON type aliases to support basic JSON keys and tuple values

### [0.12.8](../../releases/tag/v0.12.8) - 2026-04-28
- feat: add `asynctor.utils.local_dict`

### [0.12.7](../../releases/tag/v0.12.7) - 2026-04-16
- feat: support `insert` argument for ExtendSyspath

### [0.12.6](../../releases/tag/v0.12.6) - 2026-03-13
- feat: enums support python3.10

### [0.12.5](../../releases/tag/v0.12.5) - 2026-03-05

#### Changed
- refactor: improve type hints of `asynctor.enums.IntegerChoices`

### [0.12.4](../../releases/tag/v0.12.4) - 2026-02-17

#### Changed
- refactor: move `is_async_callable` from aio module to timing

### [0.12.3](../../releases/tag/v0.12.3) - 2026-02-09

#### Added
- feat: `asynctor.aio.is_async_callable`

### [0.12.2](../../releases/tag/v0.12.2) - 2026-01-30

#### Added
- feat: a middleware to show process time in headers for fastapi

### [0.12.1](../../releases/tag/v0.12.1) - 2026-01-27

#### Added
- feat: add `asynctor.utils.ExtendSyspath`

### [0.12.0](../../releases/tag/v0.12.0) - 2026-01-06

#### Added
- feat: default to show request time for access log when runserver

## 0.11

### [0.11.9](../../releases/tag/v0.11.9) - 2025-12-28

#### Fixes
- fix: runserver reload not work when argument passed to command line

#### Added
- feat: `json_dumps` support not string keys and auto covert datetime to string

### [0.11.8](../../releases/tag/v0.11.8) - 2025-12-15

#### Added
- feat: add IntegerChoices/TextChoices from source code of Django

### [0.11.7](../../releases/tag/v0.11.7) - 2025-12-14

- feat: support `open_browser` for runserver
- feat: add `load_bool` to utils

### [0.11.6](../../releases/tag/v0.11.6) - 2025-12-13

#### Added
- feat: support `ASYNCTOR_PORT` for runserver
- feat: support `pre_start` for runserver

### [0.11.5](../../releases/tag/v0.11.5) - 2025-12-11

#### Added
- feat: support `ASYNCTOR_HOST` for runserver

### [0.11.4](../../releases/tag/v0.11.4) - 2025-12-05

#### Changed
- refactor: no longer depends on sniffio
- Rename `chdir_tmp_fixture` to `tmp_workdir_fixture`

### [0.11.3](../../releases/tag/v0.11.3) - 2025-12-04

#### Changed
- refactor: import `current_async_library` from anyio instead of sniffio

### [0.11.2](../../releases/tag/v0.11.2) - 2025-11-28

#### Added
- feat: add `Timer.get_cost` function
- feat: add `Shell.run_and_echo`

### [0.11.1](../../releases/tag/v0.11.1) - 2025-11-26

#### Added
- feat: echo docs url when runserver

### [0.11.0](../../releases/tag/v0.11.0) - 2025-11-24

#### Added
- feat: runserver function for fastapi project (#28)

#### Changed
- Migrate from Makefile to justfile (#27)

## 0.10

### [0.10.3](../../releases/tag/v0.10.3) - 2025-11-09

#### Added
- Add `config_access_log_to_show_time` for fastapi
- refactor: add property `zone` to ZoneInfo for pytz-compatible

### [0.10.2](../../releases/tag/v0.10.2) - 2025-11-04

#### Added
- Add `asynctor.jsons.FastJson`
- Add some type alias for asynctor.jsons

#### Changed
- Remove 'ParamSpec' from asynctor.compat as it can be imported from typing

### [0.10.1](../../releases/tag/v0.10.1) - 2025-10-29

#### Added
- Add `asynctor.testing` module
- Add `testing` extra

#### Changed
- refactor: use async func for ClientIpDep
- refactor: export Timer to support `from asynctor import Timer`

### [0.10.0](../../releases/tag/v0.10.0) - 2025-10-16

#### Changed
- refactor: drop support for Python3.9

## 0.9

### [0.9.1](../../releases/tag/v0.9.1) - 2025-10-16

#### Added
- Add `be_awaitable` decorator to the aio module

#### Changed
- refactor: simplify `run_async`

### [0.9.0](../../releases/tag/v0.9.0) - 2025-09-22

#### Changed
- refactor: rename `asynctor.xls` to `asynctor.xlsx`

## 0.8

### [0.8.8](../../releases/tag/v0.8.8) - 2025-09-07

#### Added
- Add `asynctor.xls.Excel`
- Add `asynctor.jsons`

### [0.8.7](../../releases/tag/v0.8.7) - 2025-08-15

#### Added
- Add `asynctor.xls.pd_read_excel`
- Add `NotRequired` and `ParamSpec` to asynctor.compat

#### Changed
- refactor: use `ZoneInfo("Asia/Shanghai")` instead `timedelta(hours=8)` for `Timer.beijing_now`
- `asynctor.util.Shell.run` support `**kw`
- `asynctor.xls.read_excel` accept UploadFile as parameter

### [0.8.6](../../releases/tag/v0.8.6) - 2025-08-07

#### Added
- Add `StrEnum` to `asynctor.compat`
- Add `Self` to `asynctor.compat`
- Add `load_toml` to `asynctor.compat`
- feat: support `from asynctor import Shell`

### [0.8.5](../../releases/tag/v0.8.5) - 2025-08-07

#### Added
- Add `async_to_sync` and `run_until_complete` to aio
- Add `chdir` to new module `asynctor.compat`

### [0.8.4](../../releases/tag/v0.8.4) - 2025-07-19

#### Added
- Support `limit` for `asynctor.gather()`
- Add `ClientIpDep` to fastapi contrib

#### Changed
- Use `AioRedisDep` instead of `AioRedis`

### [0.8.3](../../releases/tag/v0.8.3) - 2025-07-09

#### Fixes
- Fix mypy complaint for `asynctor.aio.bulk_gather`

### [0.8.2](../../releases/tag/v0.8.2) - 2025-07-09

#### Changed
- Run `anyio.lowlevel.checkpoint` when pass empty list to `bulk_gather`

#### Fixes
- Only append None to results when argument is generator for `bulk_gather`

### [0.8.1](../../releases/tag/v0.8.1) - 2025-07-05

#### Added
- Support `Timer.now()` and `Timer.beijing_now()`
- Add `run_until_complete` to `asynctor.aio`

#### Changed
- Use `TypeAlias` to improve type hints
- Migrate manage tool from poetry to pdm
