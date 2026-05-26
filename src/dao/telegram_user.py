from sqlalchemy import select

from extensions import db
from models.telegram_user import TelegramUserModel


class TelegramUserDAO:
    def get_all(self) -> list[TelegramUserModel]:
        stmt = select(TelegramUserModel)
        return list(db.session.scalars(stmt))

    def get_by_username(self, username: str) -> TelegramUserModel | None:
        stmt = select(TelegramUserModel).where(TelegramUserModel.username == username)
        return db.session.scalars(stmt).first()

    def create(self, chat_id: int, username: str) -> TelegramUserModel:
        user = TelegramUserModel(chat_id=chat_id, username=username)
        db.session.add(user)
        db.session.commit()
        return user

    def update_chat_id(self, user: TelegramUserModel, chat_id: int) -> None:
        user.chat_id = chat_id
        db.session.commit()
