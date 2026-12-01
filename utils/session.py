"""프로그램 실행 중 로그인 상태를 메모리에 보관합니다."""

import threading

stop_event = threading.Event()

_state: dict = {
    "token": None,
    "mode": None,      # "paper" | "real"
    "host_url": None,
}


def set_session(token: str, mode: str, host_url: str) -> None:
    _state["token"] = token
    _state["mode"] = mode
    _state["host_url"] = host_url


def get_token() -> str | None:
    return _state["token"]


def get_mode() -> str | None:
    return _state["mode"]


def get_host_url() -> str | None:
    return _state["host_url"]


def clear_session() -> None:
    _state["token"] = None
    _state["mode"] = None
    _state["host_url"] = None


def is_logged_in() -> bool:
    return _state["token"] is not None
