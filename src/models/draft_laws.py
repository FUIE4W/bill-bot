from extensions import db
from models.base import BaseModel


class DraftLawsModel(BaseModel):
    __tablename__ = "draft_laws"

    title = db.Column(db.String(500))
    published_at = db.Column(db.DateTime)
    discussion_end = db.Column(db.DateTime, nullable=True, doc="Discussion end date")
    project_type = db.Column(db.String(255), nullable=True)
    developer = db.Column(db.String(255), nullable=True)
    site_id = db.Column(db.String(255), doc="Site ID")
    url = db.Column(db.String(500), nullable=True)
