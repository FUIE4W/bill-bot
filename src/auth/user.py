from flask_login import UserMixin


class AdminUser(UserMixin):
    """Служебный пользователь панели администратора (без записи в БД)."""

    def get_id(self) -> str:
        return "1"
