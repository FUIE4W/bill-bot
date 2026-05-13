from flask_admin.contrib.sqla import ModelView
from extensions import admin, db
from models.base import BaseModel

def register_admin():
    try:
        admin.add_view(ModelView(BaseModel, db.session))
    except Exception:
        pass
