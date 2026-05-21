from extensions import db
from models.telegram_user import TelegramUserModel


class TelegramUserDAO:
    def get_all(self) -> list[TelegramUserModel]:
        return TelegramUserModel.query.all()

    def get_by_username(self, username: str):
        return TelegramUserModel.query.filter_by(username=username).first()

    def create(self, chat_id: int, username: str) -> TelegramUserModel:
        user = TelegramUserModel(chat_id=chat_id, username=username)
        db.session.add(user)
        db.session.commit()
        return user

    def update_chat_id(self, user: TelegramUserModel, chat_id: int) -> None:
        user.chat_id = chat_id
        db.session.commit()
