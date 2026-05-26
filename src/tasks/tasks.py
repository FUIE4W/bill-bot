from urllib.parse import urldefrag

from huey import crontab

from dao import DraftLawsDAO
from dto import DraftLawDTO
from extensions import huey
from services.browser import run_browser
from services.detail_scraper import DetailScraper
from services.filters import KeywordFilter
from services.utils import parse_date
from src import create_app, Config
from use_cases.notify_draft_law import DraftLawNotificationService

app = create_app()


@huey.periodic_task(crontab(minute="0", hour="*/2"))
def task_scrape():
    for url in Config.SCRAPE_URLS:
        raw = run_browser(url)

        if not raw:
            continue

        with app.app_context():
            filtered = KeywordFilter(raw).filter()

        if not filtered:
            continue

        for item in filtered:
            task_detail_paper(item["url"])


@huey.task()
def task_detail_paper(url: str) -> None:
    result = DetailScraper().parse(url)
    site_id, _ = urldefrag(url.strip())
    if not site_id:
        return

    published_at = parse_date(result.get("published_at") or "")
    discussion_end = parse_date(result.get("discussion_end") or "")

    with app.app_context():
        data = DraftLawDTO(
            site_id=site_id,
            title=result.get("title") or "",
            published_at=published_at,
            discussion_end=discussion_end,
            project_type=result.get("project_type") or None,
            developer=result.get("developer") or None,
        )
        row, is_new = DraftLawsDAO.upsert_by_site_id(
            data=data,
        )
        if is_new:
            DraftLawNotificationService().notify_new(row)
