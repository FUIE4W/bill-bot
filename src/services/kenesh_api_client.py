from datetime import datetime

import requests

from config import Config
from dto.kenesh import KeneshDTO


class KeneshApiClient:
    def _parse_dt(self, value: str | None) -> datetime | None:
        if not value:
            return None
        try:
            return datetime.fromisoformat(value).replace(tzinfo=None)
        except (ValueError, TypeError):
            return None

    def _item_to_dto(self, item: dict) -> KeneshDTO:
        site_id = str(item["id"])
        return KeneshDTO(
            site_id=site_id,
            title=item.get("titleRu") or "",
            published_at=self._parse_dt(item.get("publishDate")),
            url=Config.KENESH_LAW_URL.format(site_id),
        )

    def fetch_detail(self, site_id: str) -> dict:
        resp = requests.get(Config.KENESH_API_DETAIL.format(site_id), timeout=30)
        resp.raise_for_status()
        data = resp.json()
        return {
            "title": data.get("titleRu") or "",
            "published_at": self._parse_dt(data.get("publishDate")),
            "url": Config.KENESH_LAW_URL.format(site_id),
        }

    def fetch_today(self) -> list[KeneshDTO]:
        date = datetime.now().strftime("%Y-%m-%d")
        results: list[KeneshDTO] = []
        for page in range(0, 2):
            params: dict[str, str | int] = {
                "page": page,
                "limit": 20,
                "sortBy": "publishDate",
                "sortDirection": "desc",
                "from": f"{date}T00:00:00",
                "to": f"{date}T23:59:59",
                "lang": "ru",
            }
            resp = requests.get(Config.KENESH_API_URL, params=params, timeout=30)
            resp.raise_for_status()
            data = resp.json()
            items = data.get("content") or []
            if not items:
                break
            for item in items:
                results.append(self._item_to_dto(item))
        return results
