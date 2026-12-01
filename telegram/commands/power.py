from utils.session import stop_event
from telegram.tel_send import send_message


def handle(args: str) -> None:
    """power off — 프로그램 종료"""
    if args.strip().lower() != "off":
        send_message("⚠️ 사용법: <code>power off</code>")
        return

    print("[종료] power off 명령 수신 — 프로그램 종료합니다.")
    send_message("🔴 자동매매 시스템을 종료합니다.")
    stop_event.set()
