"""지정된 시각에 토큰을 자동 갱신하는 백그라운드 스레드."""

import threading
from datetime import datetime

_renewal_time: list[int] = [8, 55]   # [hour, minute], 기본 08:55
_stop_event: threading.Event = threading.Event()
_thread: threading.Thread | None = None
_last_renewed_key: int = -1           # 같은 분에 중복 갱신 방지


def set_renewal_time(hour: int, minute: int) -> None:
    _renewal_time[0] = hour
    _renewal_time[1] = minute


def get_renewal_time() -> tuple[int, int]:
    return _renewal_time[0], _renewal_time[1]


def _do_renewal() -> None:
    # 순환 임포트 방지를 위해 함수 내부에서 임포트
    from utils.session import get_mode, get_host_url, set_session
    from api.auth import fn_au10001
    from config.config import (
        paper_app_key, paper_app_secret,
        real_app_key, real_app_secret,
    )
    from telegram.tel_send import send_message

    mode = get_mode()
    if mode is None:
        return

    host_url = get_host_url()
    if mode == "paper":
        app_key, app_secret, label = paper_app_key, paper_app_secret, "모의투자"
    else:
        app_key, app_secret, label = real_app_key, real_app_secret, "실제투자"

    result = fn_au10001(host_url, app_key, app_secret)
    now_str = datetime.now().strftime("%H:%M")
    if result["success"]:
        set_session(result["token"], mode, host_url, result["expires_dt"])
        print(f"[토큰 갱신 성공] {label} {now_str} | 토큰: {result['token']}")
        send_message(
            f"🔄 {label} 토큰 갱신 성공 ({now_str})\n"
            f"토큰: <code>{result['token'][:20]}…</code>"
        )
    else:
        error_msg = ""
        if result.get("return_code") is not None:
            error_msg = f"[{result['return_code']}] "
        if result.get("return_msg"):
            error_msg += result["return_msg"]
        print(f"[토큰 갱신 실패] {label} {now_str} | {error_msg}")
        fail_detail = f"\n{error_msg}" if error_msg else ""
        send_message(f"❌ {label} 토큰 갱신 실패 ({now_str}){fail_detail}")


def _renewal_loop() -> None:
    global _last_renewed_key
    while not _stop_event.is_set():
        now = datetime.now()
        current_key = now.hour * 100 + now.minute
        target_key = _renewal_time[0] * 100 + _renewal_time[1]
        if current_key == target_key and _last_renewed_key != current_key:
            _last_renewed_key = current_key
            _do_renewal()
        _stop_event.wait(timeout=30)


def start(stop_event: threading.Event) -> None:
    global _thread, _stop_event
    _stop_event = stop_event
    if _thread is not None and _thread.is_alive():
        return
    _thread = threading.Thread(target=_renewal_loop, daemon=True, name="renewal")
    _thread.start()
