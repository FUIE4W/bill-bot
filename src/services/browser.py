from playwright.sync_api import TimeoutError as PlaywrightTimeout
from playwright.sync_api import sync_playwright

from config import Config
from services.scraper import Scraper


def run_browser():
    pw = sync_playwright().start()
    browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
    context = browser.new_context(
        locale="ru-RU",
        user_agent=(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        ),
    )
    page = context.new_page()
    try:
        page.goto(
            Config.PROEKTY_PODZAKONNYCH_AKTOV,
            wait_until="networkidle",
            timeout=Config.PAGE_TIMEOUT,
        )
    except PlaywrightTimeout:
        page.wait_for_timeout(3000)

    scraper = Scraper(page)
    row_selector = scraper.detect_row_selector()
    if not row_selector:
        browser.close()
        pw.stop()
        return [], None, None

    raw = scraper.collect_rows(Config.MAX_PAGES)
    return raw, page, browser, pw
