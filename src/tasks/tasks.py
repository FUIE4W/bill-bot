from huey import crontab

from dao import DraftLawsDAO
from dto import DraftLawDTO
from extensions import huey
from services.api_client import ApiClient
from services.browser import run_browser
from services.filters import KeywordFilter
from src import Config, create_app
from use_cases.notify_draft_law import DraftLawNotificationService

app = create_app()


@huey.periodic_task(crontab(minute="0", hour="*/2"))
def task_scrape():
    raw = ApiClient().fetch_today()
    if not raw:
        return

    with app.app_context():
        filtered = KeywordFilter(raw).filter()

    for item in filtered:
        task_detail_paper(item.site_id)


@huey.task()
def task_detail_paper(site_id: str) -> None:
    detail = ApiClient().fetch_detail(site_id)

    with app.app_context():
        data = DraftLawDTO(
            site_id=site_id,
            title=detail.get("title") or "",
            published_at=detail.get("published_at"),
            discussion_end=detail.get("discussion_end"),
            project_type=detail.get("project_type") or None,
            developer=detail.get("developer") or None,
            url=detail.get("url") or None,
        )
        row, is_new = DraftLawsDAO.upsert_by_site_id(data=data)
        if is_new:
            DraftLawNotificationService().notify_new(row)