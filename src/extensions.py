import os
from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin
from huey import RedisHuey

db = SQLAlchemy()
admin = Admin(name="Admin", template_mode="bootstrap4")
huey = RedisHuey(
    "app",
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", "6379")),
)
