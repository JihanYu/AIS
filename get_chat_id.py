import sys
import requests
sys.path.insert(0, ".")
from config.config import telegram_token


def get_chat_id():
    if not telegram_token:
        print("오류: config/config.py의 telegram_token 값이 비어 있습니다.")
        return

    url = f"https://api.telegram.org/bot{telegram_token}/getUpdates"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"API 요청 실패: {e}")
        return

    if not data.get("ok"):
        print(f"Telegram API 오류: {data.get('description', '알 수 없는 오류')}")
        return

    updates = data.get("result", [])
    if not updates:
        print("수신된 메시지가 없습니다. 봇에게 먼저 메시지를 보낸 후 다시 실행하세요.")
        return

    # 가장 최신 업데이트에서 chat_id 추출
    latest = updates[-1]
    message = latest.get("message") or latest.get("channel_post") or latest.get("edited_message")

    if not message:
        print("최신 업데이트에서 메시지를 찾을 수 없습니다.")
        return

    chat = message.get("chat", {})
    chat_id = chat.get("id")
    chat_type = chat.get("type", "")
    chat_title = chat.get("title") or chat.get("username") or chat.get("first_name", "")

    print(f"채팅방 이름 : {chat_title}")
    print(f"채팅방 유형 : {chat_type}")
    print(f"Chat ID    : {chat_id}")
    print()
    print(f"config/config.py의 telegram_chat_id에 아래 값을 입력하세요:")
    print(f'telegram_chat_id = "{chat_id}"')


if __name__ == "__main__":
    get_chat_id()
