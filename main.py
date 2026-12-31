import time

from telegram.tel_recv import get_updates, parse_text
from telegram.commands import dispatch, login
from telegram.tel_send import send_message
from utils.session import stop_event


def main() -> None:
    print("자동매매 시스템 시작")
    send_message("🤖 자동매매 시스템이 시작되었습니다.\n모의투자 모드로 자동 로그인합니다.")

    # 시작 시 모의투자 모드로 자동 로그인 (실거래는 'login real' 명령으로 수동 전환)
    try:
        login.handle("paper")
    except Exception as e:
        print(f"[자동 로그인 오류] {e}")
        send_message(f"❌ 모의투자 자동 로그인 중 오류 발생\n{e}")

    offset = 0
    while not stop_event.is_set():
        try:
            updates = get_updates(offset=offset)
            for update in updates:
                offset = update["update_id"] + 1
                text = parse_text(update)
                if text:
                    print(f"[수신] {text}")
                    dispatch(text)
        except Exception as e:
            print(f"[오류] {e}")
            time.sleep(5)

    print("자동매매 시스템 종료")


if __name__ == "__main__":
    main()
