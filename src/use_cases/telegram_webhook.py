from dataclasses import dataclass
from typing import Optional

from dao.telegram_user import TelegramUserDAO
from services.telegram_service import TelegramService


@dataclass
class TelegramChat:
    id: int
    type: str = ""

@dataclass
class TelegramFrom:
    username: Optional[str] = None

@dataclass
class TelegramMessage:
    message_id: int
    chat: Optional[TelegramChat] = None
    text: Optional[str] = None
    from_user: Optional[TelegramFrom] = None

@dataclass
class TelegramChannelWebhookDTO:
    message: Optional[TelegramMessage] = None

@dataclass
class TelegramChannelWebhookResponseDTO:
    status: bool = True


class TelegramWebhookUseCase:
    def __init__(self, bot_token: str):
        self.telegram_service = TelegramService(bot_token)
        self.dao = TelegramUserDAO()

    def handle(self, input_data: TelegramChannelWebhookDTO) -> TelegramChannelWebhookResponseDTO:
        message = input_data.message
        if message is None or message.chat is None:
            return TelegramChannelWebhookResponseDTO(status=True)

        chat_id = str(message.chat.id)
        message_text = (message.text or "").strip()

        telegram_username = None
        if message.from_user and message.from_user.username:
            telegram_username = message.from_user.username.strip().lstrip("@")

        if message_text == "/start":
            if not telegram_username:
                self.telegram_service.send_message(
                    chat_id,
                    "Пожалуйста, укажите имя пользователя в своём профиле Telegram "
                    "(Настройки → Имя пользователя), затем снова отправьте /start.",
                )
                return TelegramChannelWebhookResponseDTO(status=True)

            self._register_or_update_user(chat_id, telegram_username)
            return TelegramChannelWebhookResponseDTO(status=True)

        if not telegram_username:
            self.telegram_service.send_message(
                chat_id,
                "Пожалуйста, сначала укажите имя пользователя в своём профиле Telegram.",
            )
            return TelegramChannelWebhookResponseDTO(status=True)

        self._register_or_update_user(chat_id, telegram_username)
        return TelegramChannelWebhookResponseDTO(status=True)

    def _register_or_update_user(self, chat_id: str, username: str) -> None:
        user = self.dao.get_by_username(username)
        print(f"[DEBUG] username={username}, user={user}, chat_id={chat_id}")
        if user:
            self.dao.update_chat_id(user, int(chat_id))
            print(f"[DEBUG] updated chat_id={chat_id} for {username}")
            self.telegram_service.send_message(
                chat_id,
                "Вы успешно настроили Telegram-бота для отправки уведомлений.",
            )
        else:
            self.dao.create(chat_id=int(chat_id), username=username)
            print(f"[DEBUG] created new user username={username}, chat_id={chat_id}")
            self.telegram_service.send_message(
                chat_id,
                "Вы успешно зарегистрированы! Теперь вы будете получать уведомления.",
            )


def parse_webhook_body(data: dict) -> TelegramChannelWebhookDTO:
    msg = data.get("message")
    if not msg:
        return TelegramChannelWebhookDTO(message=None)

    chat = msg.get("chat")
    from_data = msg.get("from") or {}
    from_user = TelegramFrom(username=from_data.get("username")) if from_data else None
    chat_obj = (
        TelegramChat(id=chat["id"], type=chat.get("type", ""))
        if chat and "id" in chat
        else None
    )
    message_obj = TelegramMessage(
        message_id=msg.get("message_id", 0),
        chat=chat_obj,
        text=msg.get("text"),
        from_user=from_user,
    )
    return TelegramChannelWebhookDTO(message=message_obj)