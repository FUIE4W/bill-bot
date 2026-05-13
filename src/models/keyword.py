from extensions import db
from models.base import BaseModel


class Keyword(BaseModel):
    __tablename__ = "keywords"

    name = db.Column(db.String(255), unique=True, nullable=False)
