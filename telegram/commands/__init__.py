from telegram.commands import login, power
from telegram.tel_send import send_message

_COMMANDS = {
    "login": login.handle,
    "power": power.handle,
}


def dispatch(text: str) -> None:
    """수신된 텍스트를 파싱해 적절한 핸들러로 라우팅합니다."""
    text = text.strip()
    parts = text.split(maxsplit=1)
    cmd = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""

    handler = _COMMANDS.get(cmd)
    if handler:
        handler(args)
    else:
        send_message(f"⚠️ 알 수 없는 명령어: <code>{text}</code>")
