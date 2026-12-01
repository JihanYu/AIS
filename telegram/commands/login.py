from api.auth import fn_au10001
from config.config import (
    paper_host_url, paper_app_key, paper_app_secret,
    real_host_url, real_app_key, real_app_secret,
)
from utils.session import set_session
from telegram.tel_send import send_message

_MODE_MAP = {
    "paper": ("모의투자", paper_host_url, paper_app_key, paper_app_secret),
    "real":  ("실제투자", real_host_url,  real_app_key,  real_app_secret),
}


def handle(args: str) -> None:
    """login paper | login real 처리"""
    mode = args.strip().lower()

    if mode not in _MODE_MAP:
        send_message("⚠️ 사용법: <code>login paper</code> 또는 <code>login real</code>")
        return

    label, host_url, app_key, app_secret = _MODE_MAP[mode]
    send_message(f"⏳ {label} 토큰 발급 중...")

    token = fn_au10001(host_url, app_key, app_secret)
    if token:
        set_session(token, mode, host_url)
        print(f"[로그인 성공] {label} | 토큰: {token}")
        send_message(
            f"✅ {label} 로그인 성공\n"
            f"토큰: <code>{token[:20]}…</code>"
        )
    else:
        print(f"[로그인 실패] {label} | 토큰 발급 실패")
        send_message(f"❌ {label} 토큰 발급 실패. API 키와 서버 상태를 확인하세요.")
