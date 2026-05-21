from playwright.sync_api import sync_playwright

from services.utils import clean


class DetailScraper:
    def _get_table_row(self, page, label: str) -> str:
        rows = page.locator(".table-data tr").all()
        for row in rows:
            cells = row.locator("td").all()
            if len(cells) >= 2:
                if label.lower() in clean(cells[0].inner_text()).lower():
                    return clean(cells[1].inner_text())
        return ""

    def _get_step_date(self, page, label: str) -> str:
        items = page.locator(".step-status__list li").all()
        for item in items:
            lbl = (
                clean(item.locator("label").inner_text())
                if item.locator("label").count()
                else ""
            )
            if label.lower() in lbl.lower():
                date = (
                    item.locator(".step-date").inner_text()
                    if item.locator(".step-date").count()
                    else ""
                )
                return clean(date)
        return ""

    def _get_title(self, page) -> str:
        return clean(page.locator(".title-view").inner_text())

    def parse(self, url: str) -> dict:
        pw = sync_playwright().start()
        browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("networkidle")

        result = {
            "title": self._get_title(page),
            "published_at": self._get_step_date(page, "Публикация"),
            "discussion_end": self._get_step_date(page, "Обсуждение"),
            "project_type": self._get_table_row(page, "Вид проекта НПА"),
            "developer": self._get_table_row(page, "Разработчик"),
        }

        browser.close()
        pw.stop()
        return result
