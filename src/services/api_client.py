from datetime import datetime

import requests

from choices import VIEW_TYPES
from config import Config
from dto import DraftLawDTO


class ApiClient:
    def _parse_dt(self, value: str | None) -> datetime | None:
        if not value:
            return None
        try:
            return datetime.fromisoformat(value).replace(tzinfo=None)
        except (ValueError, TypeError):
            return None

    def _item_to_dto(self, item: dict) -> DraftLawDTO:
        return DraftLawDTO(
            site_id=str(item["id"]),
            title=item.get("transName") or "",
            published_at=self._parse_dt(item.get("publish_date")),
            discussion_end=self._parse_dt(item.get("discussion_period_date_to")),
            project_type=(item.get("view") or {}).get("transName"),
            developer=(item.get("developer") or {}).get("transName"),
        )

    def fetch_detail(self, site_id: str) -> dict:
        resp = requests.get(Config.KOOMTALKUU_API_DETAIL.format(site_id), timeout=30)
        resp.raise_for_status()
        data = resp.json()
        npa = data.get("npa") or {}
        return {
            "title": npa.get("transName") or "",
            "published_at": self._parse_dt(npa.get("publish_date")),
            "discussion_end": self._parse_dt(npa.get("discussion_period_date_to")),
            "project_type": (npa.get("view") or {}).get("transName"),
            "developer": (npa.get("developer") or {}).get("transName"),
            "url": Config.KOOMTALKUU_TELEGRAM_URL.format(site_id),
        }

    def fetch_today(self) -> list[DraftLawDTO]:
        date = datetime.now().strftime("%Y-%m-%d")
        results: list[DraftLawDTO] = []
        for view_type in VIEW_TYPES:
            for page in range(1, 3):
                params: dict[str, str | int] = {
                    "page": page,
                    "orderBy": "publishDate",
                    "orderDir": "desc",
                    "viewType": view_type,
                    "publishDate": date,
                }
                resp = requests.get(
                    Config.KOOMTALKUU_API_LIST, params=params, timeout=30
                )
                resp.raise_for_status()
                data = resp.json()
                items = data.get("items") or []
                if not items:
                    break
                for item in items:
                    results.append(self._item_to_dto(item))
                pagination = data.get("paginationData") or {}
                if pagination.get("current", 1) >= pagination.get("last", 1):
                    break
        return results
