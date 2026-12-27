"""프로그램 실행 중 로그인 상태를 메모리에 보관합니다."""

import threading
from datetime import datetime

stop_event = threading.Event()

_state: dict = {
    "token": None,
    "mode": None,      # "paper" | "real"
    "host_url": None,
    "expires_dt": None, # "YYYYMMDDHHMMSS" 형식
}


def set_session(token: str, mode: str, host_url: str,
                expires_dt: str | None = None) -> None:
    _state["token"] = token
    _state["mode"] = mode
    _state["host_url"] = host_url
    _state["expires_dt"] = expires_dt


def get_token() -> str | None:
    return _state["token"]


def get_mode() -> str | None:
    return _state["mode"]


def get_host_url() -> str | None:
    return _state["host_url"]


def get_expires_dt() -> str | None:
    return _state["expires_dt"]


def clear_session() -> None:
    _state["token"] = None
    _state["mode"] = None
    _state["host_url"] = None
    _state["expires_dt"] = None


def is_token_expired() -> bool:
    dt_str = _state["expires_dt"]
    if dt_str is None:
        return False
    try:
        expires = datetime.strptime(dt_str, "%Y%m%d%H%M%S")
        return datetime.now() >= expires
    except ValueError:
        return False


def is_logged_in() -> bool:
    return _state["token"] is not None and not is_token_expired()
