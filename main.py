import time

from telegram.tel_recv import get_updates, parse_text
from telegram.commands import dispatch
from telegram.tel_send import send_message
from utils.session import stop_event


def main() -> None:
    print("자동매매 시스템 시작")
    send_message("🤖 자동매매 시스템 시작. 명령을 입력하세요.")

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
