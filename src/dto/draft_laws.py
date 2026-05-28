from dataclasses import dataclass
from datetime import datetime


@dataclass
class DraftLawDTO:
    site_id: str
    title: str
    published_at: datetime | None = None
    discussion_end: datetime | None = None
    project_type: str | None = None
    developer: str | None = None
    url: str | None = None
