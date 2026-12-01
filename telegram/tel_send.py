import requests
import sys
import os

# 이 파일 위치(telegram/)에서 한 단계 위(AIS/)를 경로에 추가
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import telegram_token, telegram_chat_id


def send_message(message: str) -> bool:
    """텔레그램으로 메시지를 전송합니다."""
    if not telegram_token:
        print("오류: config/config.py의 telegram_token 값이 비어 있습니다.")
        return False
    if not telegram_chat_id:
        print("오류: config/config.py의 telegram_chat_id 값이 비어 있습니다.")
        return False

    url = f"https://api.telegram.org/bot{telegram_token}/sendMessage"
    payload = {
        "chat_id": telegram_chat_id,
        "text": message,
        "parse_mode": "HTML",
    }

    try:
        response = requests.post(url, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"전송 실패: {e}")
        return False

    if not data.get("ok"):
        print(f"Telegram API 오류: {data.get('description', '알 수 없는 오류')}")
        return False

    return True


if __name__ == "__main__":
    test_msg = "텔레그램 메시지 전송 테스트입니다."
    success = send_message(test_msg)
    print("전송 성공" if success else "전송 실패")
