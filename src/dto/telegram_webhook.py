from dataclasses import dataclass
from typing import Optional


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
