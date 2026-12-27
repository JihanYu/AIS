from api.auth import fn_au10001
from config.config import (
    paper_host_url, paper_app_key, paper_app_secret,
    real_host_url, real_app_key, real_app_secret,
)
from utils.session import set_session, stop_event
from utils import renewal
from telegram.tel_send import send_message

_MODE_MAP = {
    "paper": ("모의투자", paper_host_url, paper_app_key, paper_app_secret),
    "real":  ("실제투자", real_host_url,  real_app_key,  real_app_secret),
}


def _handle_renewal(time_str: str) -> None:
    """login renewal HH:MM — 자동 갱신 시각 변경"""
    try:
        h_str, m_str = time_str.split(":")
        hour, minute = int(h_str), int(m_str)
        assert 0 <= hour <= 23 and 0 <= minute <= 59
    except Exception:
        send_message("⚠️ 형식 오류: <code>login renewal HH:MM</code> (예: login renewal 8:50)")
        return

    renewal.set_renewal_time(hour, minute)
    print(f"[갱신 시간 변경] {hour:02d}:{minute:02d}")
    send_message(f"⏰ 토큰 자동 갱신 시간이 <b>{hour:02d}:{minute:02d}</b>으로 설정됐습니다.")


def handle(args: str) -> None:
    """login paper | login real | login renewal HH:MM 처리"""
    args = args.strip()

    if args.lower().startswith("renewal"):
        _handle_renewal(args[len("renewal"):].strip())
        return

    mode = args.lower()
    if mode not in _MODE_MAP:
        send_message(
            "⚠️ 사용법:\n"
            "• <code>login paper</code>\n"
            "• <code>login real</code>\n"
            "• <code>login renewal HH:MM</code>"
        )
        return

    label, host_url, app_key, app_secret = _MODE_MAP[mode]
    send_message(f"⏳ {label} 토큰 발급 중...")

    result = fn_au10001(host_url, app_key, app_secret)
    if result["success"]:
        set_session(result["token"], mode, host_url, result["expires_dt"])
        h, m = renewal.get_renewal_time()
        renewal.start(stop_event)

        exp = result["expires_dt"] or ""
        exp_display = f"{exp[4:6]}/{exp[6:8]} {exp[8:10]}:{exp[10:12]}" if len(exp) >= 12 else "알 수 없음"

        print(f"[로그인 성공] {label} | 토큰: {result['token']}")
        send_message(
            f"✅ {label} 로그인 성공\n"
            f"토큰: <code>{result['token'][:20]}…</code>\n"
            f"만료: {exp_display}\n"
            f"자동 갱신: 매일 <b>{h:02d}:{m:02d}</b>"
        )
    else:
        error_msg = ""
        if result.get("return_code") is not None:
            error_msg = f"[{result['return_code']}] "
        if result.get("return_msg"):
            error_msg += result["return_msg"]
        if not error_msg:
            error_msg = "API 키와 서버 상태를 확인하세요."
        print(f"[로그인 실패] {label} | {error_msg}")
        send_message(f"❌ {label} 토큰 발급 실패\n{error_msg}")
