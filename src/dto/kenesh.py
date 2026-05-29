from dataclasses import dataclass
from datetime import datetime


@dataclass
class KeneshDTO:
    site_id: str
    title: str
    published_at: datetime | None = None
    url: str | None = None
