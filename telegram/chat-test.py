import time
import requests
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import telegram_token, telegram_chat_id
from telegram.tel_send import send_message


def get_updates(offset: int = None) -> list:
    url = f"https://api.telegram.org/bot{telegram_token}/getUpdates"
    params = {"timeout": 30}
    if offset is not None:
        params["offset"] = offset

    try:
        response = requests.get(url, params=params, timeout=35)
        response.raise_for_status()
        data = response.json()
        if data.get("ok"):
            return data.get("result", [])
    except requests.exceptions.RequestException as e:
        print(f"getUpdates 오류: {e}")
        time.sleep(3)

    return []


def main():
    if not telegram_token:
        print("오류: config/config.py의 telegram_token 값이 비어 있습니다.")
        return
    if not telegram_chat_id:
        print("오류: config/config.py의 telegram_chat_id 값이 비어 있습니다.")
        return

    print("메시지 수신 대기 중... (종료: Ctrl+C)")

    offset = None

    while True:
        updates = get_updates(offset)

        for update in updates:
            offset = update["update_id"] + 1

            message = update.get("message") or update.get("edited_message")
            if not message:
                continue

            # 지정된 채팅방 메시지만 처리
            chat_id = str(message.get("chat", {}).get("id", ""))
            if chat_id != str(telegram_chat_id):
                continue

            text = message.get("text", "")
            if not text:
                continue

            sender = message.get("from", {}).get("first_name", "알 수 없음")
            print(f"수신 [{sender}]: {text}")

            reversed_text = text[::-1]
            print(f"전송 (역순): {reversed_text}")
            send_message(reversed_text)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n종료합니다.")
