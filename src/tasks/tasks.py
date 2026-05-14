from huey import crontab
from extensions import huey
from src.services.browser import run_browser
from src.services.detail_scraper import DetailScraper
from src.services.filters import KeywordFilter

@huey.periodic_task(crontab(minute='*'))
def task_scrape():
    raw, page, browser, pw = run_browser()
    browser.close()
    pw.stop()

    if not raw:
        return

    filtered = KeywordFilter(raw).filter()

    if not filtered:
        return

    for item in filtered:
        task_detail_paper(item["url"])

@huey.task()
def task_detail_paper(url: str) -> None:
    result = DetailScraper().parse(url)
    print(result)

