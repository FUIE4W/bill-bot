from datetime import datetime
from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeout

from config import Config
from services.utils import clean, parse_date

MAX_CONSECUTIVE_OLD = 3


class Scraper:
    def __init__(self, page, source_url: str = ""):
        self.page = page
        self.source_url = source_url
        self.row_selector = ""
        self.consecutive_old = 0
        self.results: list[dict] = []
        self.today = datetime.now().strftime("%d.%m.%Y")

    def detect_row_selector(self) -> str:
        candidates = [
            "table tbody tr",
            ".v-data-table tbody tr",
            ".npa-list .npa-item",
            ".project-list .project-item",
            "[class*='table'] [class*='row']",
            "[class*='list'] [class*='item']",
            ".el-table__row",
            "tbody tr",
        ]
        for sel in candidates:
            try:
                count = self.page.locator(sel).count()
                if count > 0:
                    self.row_selector = sel
                    return sel
            except Exception:
                continue

        Path("debug_page.html").write_text(self.page.content(), encoding="utf-8")
        return ""

    def detect_next_button(self):
        candidates = [
            "button[aria-label='Next page']",
            "button[aria-label='Следующая страница']",
            ".v-pagination__next:not([disabled])",
            "[class*='next']:not([disabled])",
            "button:has-text('›')",
            "button:has-text('»')",
            "a:has-text('Следующая')",
            "li.page-item:not(.disabled) a[aria-label*='ext']",
        ]
        for sel in candidates:
            try:
                btn = self.page.locator(sel).first
                if btn.is_visible():
                    return btn
            except Exception:
                continue
        return None

    def parse_row(self, row) -> dict:
        def cell_text(index: int) -> str:
            loc = row.locator("td").nth(index)
            if loc.count() == 0:
                return ""
            return clean(loc.inner_text())

        def get(selector: str) -> str:
            loc = row.locator(selector).first
            if loc.count() == 0:
                return ""
            return clean(loc.inner_text())

        def get_url() -> str:
            loc = row.locator("a").first
            if loc.count() == 0:
                return ""
            href = loc.get_attribute("href") or ""
            if href.startswith("http"):
                return href
            return f"https://koomtalkuu.gov.kg{href}"

        cells_count = row.locator("td").count()

        if cells_count >= 7:
            return {
                "title": cell_text(1),
                "published_at": cell_text(6),
                "url": get_url(),
            }

        if cells_count >= 5 and "zakonoproekty" in self.source_url:
            return {
                "title": cell_text(1),
                "published_at": cell_text(4),
                "url": get_url(),
            }

        return {
            "title": get(".title")
            or get(".name")
            or get("h3")
            or get("h4")
            or get("[class*='title']")
            or get("[class*='name']"),
            "published_at": get(".date")
            or get(".publish-date")
            or get("[class*='date']"),
            "url": get_url(),
        }

    def collect_rows(self, max_pages: int) -> list[dict]:
        self.results = []
        page_num = 1
        self.consecutive_old = 0
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)

        while page_num <= max_pages:

            try:
                self.page.wait_for_selector(
                    self.row_selector, timeout=Config.NETWORK_IDLE_TIMEOUT
                )
            except PlaywrightTimeout:
                break

            rows = self.page.locator(self.row_selector).all()

            stop_early = False
            page_items = []

            for row in rows:
                try:
                    item = self.parse_row(row)
                    if not any(item.values()):
                        continue

                    pub = item.get("published_at", "")

                    if pub:
                        parsed = parse_date(pub)
                        if parsed and parsed != today:
                            self.consecutive_old += 1
                            if self.consecutive_old >= MAX_CONSECUTIVE_OLD:
                                stop_early = True
                                break
                            continue
                        else:
                            self.consecutive_old = 0
                            page_items.append(item)

                except Exception:
                    continue

            self.results.extend(page_items)

            if stop_early:
                break

            next_btn = self.detect_next_button()
            if not next_btn:
                break

            next_btn.click()
            self.page.wait_for_timeout(2000)

            try:
                self.page.wait_for_load_state(
                    "networkidle", timeout=Config.NETWORK_IDLE_TIMEOUT
                )
            except PlaywrightTimeout:
                pass

            page_num += 1

        return self.results
