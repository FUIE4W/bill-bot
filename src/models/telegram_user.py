from extensions import db
from models.base import BaseModel


class TelegramUserModel(BaseModel):
    __tablename__ = "telegram_users"

    chat_id = db.Column(
        db.BigInteger, unique=True, nullable=True, doc="Telegram chat ID"
    )
    username = db.Column(db.String(255), doc="Telegram username")
