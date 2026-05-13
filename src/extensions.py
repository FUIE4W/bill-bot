import os
from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin
from flask_login import LoginManager
from huey import RedisHuey

db = SQLAlchemy()
admin = Admin(name="Admin")
login_manager = LoginManager()


@login_manager.user_loader
def load_user(user_id: str):
    if user_id != "1":
        return None
    from auth.user import AdminUser

    return AdminUser()
huey = RedisHuey(
    "app",
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", "6379")),
)
