from __future__ import annotations

import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Annotated

import pytest
import typer
import uvicorn
from asynctor.compat import chdir
from asynctor.contrib.fastapi import ACCESS_LOG_FMT, RunServer, runserver
from asynctor.utils import get_machine_ip
from fastapi import FastAPI


def get_log_config() -> dict:
    log_config = dict(uvicorn.config.LOGGING_CONFIG)
    log_config["formatters"] = dict(log_config["formatters"])
    log_config["formatters"]["access"] = dict(log_config["formatters"]["access"])
    log_config["formatters"]["access"]["fmt"] = ACCESS_LOG_FMT
    return log_config


EXPECTED_LOG_CONFIG = get_log_config()


@pytest.fixture
def mock_uvicorn_run(mocker):
    mock_object = mocker.patch("uvicorn.run")
    yield mock_object


@pytest.fixture
def mock_no_args(mocker):
    mocker.patch.object(sys, "argv", sys.argv[:1])
    yield


@dataclass
class CliOpts:
    addrport: Annotated[str | None, "Optional port number, or ipaddr:port"] = None
    port: int | None = None
    host: str = "0.0.0.0"
    reload: bool = False
    prod: bool = False
    verbose: bool = False

    def as_dict(self):
        return asdict(self)


def test_no_args(mock_uvicorn_run, mock_no_args):
    app = FastAPI()
    runserver(app)
    mock_uvicorn_run.assert_called_once_with(
        "__main__:app", host="0.0.0.0", reload=True, log_config=EXPECTED_LOG_CONFIG
    )


def test_no_args_no_log_time(mock_uvicorn_run, mock_no_args):
    app = FastAPI()
    runserver(app, log_access_time=False)
    mock_uvicorn_run.assert_called_once_with("__main__:app", host="0.0.0.0", reload=True)


class TestAsynctorPort:
    @pytest.fixture
    def mock_port(self, monkeypatch):
        monkeypatch.setenv("ASYNCTOR_PORT", "9000")
        yield

    def test_no_args_env_asynctor_port(self, mock_uvicorn_run, mock_no_args, mock_port):
        app = FastAPI()
        runserver(app)
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", port=9000, reload=True, log_config=EXPECTED_LOG_CONFIG
        )

    def test_no_args_but_port_passed(self, mock_uvicorn_run, mock_no_args, mock_port):
        app = FastAPI()
        runserver(app, port=8888)
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", port=8888, reload=True, log_config=EXPECTED_LOG_CONFIG
        )

    def test_no_args_but_port_passed_and_log_time_false(
        self, mock_uvicorn_run, mock_no_args, mock_port
    ):
        app = FastAPI()
        runserver(app, port=8888, log_access_time=False)
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", port=8888, reload=True
        )

    def test_with_args(self, mock_uvicorn_run, mock_port):
        opts = CliOpts(reload=True)
        RunServer.run(FastAPI(), echo=typer.secho, **opts.as_dict())
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", port=9000, reload=True
        )


class TestOpenBrowser:
    @pytest.fixture
    def mock_subprocess(self, mocker):
        mock_object = mocker.patch("subprocess.run")
        yield mock_object

    def test_no_args(self, mock_uvicorn_run, mock_subprocess, mock_no_args):
        app = FastAPI()
        runserver(app, open_browser=True)
        if sys.platform.lower().startswith("win"):
            mock_subprocess.assert_called_once_with(
                ["explorer", "http://127.0.0.1:8000/docs"], check=False
            )
        else:
            mock_subprocess.assert_called_once_with(
                ["open", "http://127.0.0.1:8000/docs"], check=False
            )
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", reload=True, log_config=EXPECTED_LOG_CONFIG
        )

    def test_no_args_with_env(self, mock_uvicorn_run, mock_subprocess, mock_no_args, monkeypatch):
        monkeypatch.setenv("ASYNCTOR_BROWSER", "1")
        app = FastAPI()
        runserver(app)
        if sys.platform.lower().startswith("win"):
            mock_subprocess.assert_called_once_with(
                ["explorer", "http://127.0.0.1:8000/docs"], check=False
            )
        else:
            mock_subprocess.assert_called_once_with(
                ["open", "http://127.0.0.1:8000/docs"], check=False
            )
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", reload=True, log_config=EXPECTED_LOG_CONFIG
        )

    def test_no_args_with_env_0(self, mock_uvicorn_run, mock_subprocess, mock_no_args, monkeypatch):
        monkeypatch.setenv("ASYNCTOR_BROWSER", "0")
        app = FastAPI()
        runserver(app)
        mock_subprocess.assert_not_called()
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", reload=True, log_config=EXPECTED_LOG_CONFIG
        )

    def test_no_args_but_port_defined(self, mock_uvicorn_run, mock_subprocess, mock_no_args):
        app = FastAPI()
        runserver(app, port=9000, open_browser=True)
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="0.0.0.0", port=9000, reload=True, log_config=EXPECTED_LOG_CONFIG
        )
        if sys.platform.lower().startswith("win"):
            mock_subprocess.assert_called_once_with(
                ["explorer", "http://127.0.0.1:9000/docs"], check=False
            )
        else:
            mock_subprocess.assert_called_once_with(
                ["open", "http://127.0.0.1:9000/docs"], check=False
            )

    def test_no_args_but_host_defined(self, mock_uvicorn_run, mock_subprocess, mock_no_args):
        app = FastAPI()
        runserver(app, host="192.168.0.3", open_browser=True)
        if sys.platform.lower().startswith("win"):
            mock_subprocess.assert_called_once_with(
                ["explorer", "http://192.168.0.3:8000/docs"], check=False
            )
        else:
            mock_subprocess.assert_called_once_with(
                ["open", "http://192.168.0.3:8000/docs"], check=False
            )
        mock_uvicorn_run.assert_called_once_with(
            "__main__:app", host="192.168.0.3", reload=True, log_config=EXPECTED_LOG_CONFIG
        )

    def test_with_args(self, mock_uvicorn_run, mock_subprocess, monkeypatch):
        monkeypatch.setenv("ASYNCTOR_BROWSER", "True")
        opts = CliOpts(reload=True)
        RunServer.run(FastAPI(), echo=typer.secho, **opts.as_dict())
        mock_uvicorn_run.assert_called_once_with("__main__:app", host="0.0.0.0", reload=True)
        if sys.platform.lower().startswith("win"):
            mock_subprocess.assert_called_once_with(
                ["explorer", "http://127.0.0.1:8000/docs"], check=False
            )
        else:
            mock_subprocess.assert_called_once_with(
                ["open", "http://127.0.0.1:8000/docs"], check=False
            )


def test_custom_echo(mocker, mock_uvicorn_run, mock_no_args):
    mock_secho = mocker.patch("typer.secho")
    app = FastAPI()

    class Counter:
        called = 0

    def silent(msg: str) -> None:
        Counter.called += 1

    runserver(app, "localhost", verbose=True, echo=silent)
    mock_secho.assert_not_called()
    assert Counter.called > 0
    mock_uvicorn_run.assert_called()


def test_reload(mock_uvicorn_run):
    opts = CliOpts(reload=True)
    RunServer.run(FastAPI(), echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with("__main__:app", host="0.0.0.0", reload=True)


def test_host(mock_uvicorn_run):
    host = "127.0.0.1"
    _test_host(mock_uvicorn_run, host)


def _test_host(mock_uvicorn_run, host):
    app = FastAPI()
    opts = CliOpts(host=host)
    RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host=host, reload=False)


def test_host_ip(mock_uvicorn_run):
    host = get_machine_ip()
    _test_host(mock_uvicorn_run, host)


def test_host_domain(mock_uvicorn_run):
    host = "example.com"
    _test_host(mock_uvicorn_run, host)


def test_prod(mock_uvicorn_run):
    opts = CliOpts(prod=True)
    app = FastAPI()
    RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host=opts.host, reload=False)


def test_prod_hint(mock_uvicorn_run):
    opts = CliOpts(prod=True)
    app = FastAPI()
    with chdir(Path(__file__).parent):
        RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host=opts.host, port=9001, reload=False)


def test_port(mock_uvicorn_run):
    opts = CliOpts(port=9001)
    app = FastAPI()
    RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host=opts.host, port=9001, reload=False)


def test_addrport(mock_uvicorn_run):
    opts = CliOpts(addrport="9001")
    app = FastAPI()
    RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host=opts.host, port=9001, reload=False)


def test_addrport_localhost(mock_uvicorn_run):
    opts = CliOpts(addrport=":9001")
    app = FastAPI()
    RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host="127.0.0.1", port=9001, reload=False)


def test_addrport_zero_host(mock_uvicorn_run):
    opts = CliOpts(addrport="0:9001")
    app = FastAPI()
    RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host="0.0.0.0", port=9001, reload=False)


def test_addrport_ip_host(mock_uvicorn_run):
    host = get_machine_ip()
    opts = CliOpts(addrport=f"{host}:9001")
    app = FastAPI()
    RunServer.run(app, echo=typer.secho, **opts.as_dict())
    mock_uvicorn_run.assert_called_once_with(app, host=host, port=9001, reload=False)


def test_noreload(mocker):
    mocker.patch.object(sys, "argv", [sys.argv[0], "--noreload"])
    mock_object = mocker.patch("typer.run")
    runserver(FastAPI())
    assert sys.argv[1] == "--no-reload"
    mock_object.assert_called_once()


def test_parse_host_port(mocker):
    mock_object = mocker.patch("typer.echo")
    RunServer.parse_host_port("help", verbose=True, echo=typer.echo)
    mock_object.assert_called_once_with("Ignore argument addrport = 'help'")
