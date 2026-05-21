from flask_admin import Admin
from flask_admin.theme import Bootstrap4Theme
from flask_babel import Babel
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from huey import RedisHuey

from config import Config

db = SQLAlchemy()
babel = Babel()
admin = Admin(
    name="",
    theme=Bootstrap4Theme(base_template="admin/admin_base.html"),
)
login_manager = LoginManager()


@login_manager.user_loader
def load_user(user_id: str):
    if user_id != "1":
        return None
    from auth.user import AdminUser

    return AdminUser()


huey = RedisHuey(
    name="app",
    host=Config.REDIS_HOST,
    port=Config.REDIS_PORT,
)

# Воркер Huey должен указывать на extensions_huey.huey (или `poetry run huey-worker`),
# иначе tasks.tasks не импортируется и @huey.task не регистрируются.
