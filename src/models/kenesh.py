from extensions import db
from models.base import BaseModel


class KeneshModel(BaseModel):
    __tablename__ = "kenesh"

    site_id = db.Column(db.String(255), doc="Site ID")
    title = db.Column(db.String(500))
    published_at = db.Column(db.DateTime)
    url = db.Column(db.String(500), nullable=True)
