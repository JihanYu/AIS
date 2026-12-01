import requests
from config.config import telegram_token, telegram_chat_id


def get_updates(offset: int = 0, timeout: int = 30) -> list[dict]:
    """텔레그램 업데이트를 롱폴링으로 수신합니다."""
    url = f"https://api.telegram.org/bot{telegram_token}/getUpdates"
    params = {"offset": offset, "timeout": timeout, "allowed_updates": ["message"]}
    try:
        response = requests.get(url, params=params, timeout=timeout + 5)
        data = response.json()
        if data.get("ok"):
            return data.get("result", [])
    except requests.exceptions.RequestException:
        pass
    return []


def parse_text(update: dict) -> str | None:
    """업데이트에서 허가된 chat_id의 텍스트 메시지를 추출합니다."""
    message = update.get("message", {})
    chat_id = str(message.get("chat", {}).get("id", ""))
    if chat_id != str(telegram_chat_id):
        return None
    return message.get("text")
