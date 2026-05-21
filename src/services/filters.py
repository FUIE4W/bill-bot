from choices import SEARCH_FIELDS
from dao.keyword import KeywordDAO


class KeywordFilter:
    def __init__(self, records: list[dict]):
        self.records = records
        self.results: list[dict] = []
        self.keywords = KeywordDAO.get_all_names()

    def match(self, item: dict) -> bool:
        for field in SEARCH_FIELDS:
            value = item.get(field, "").lower()
            if any(kw.lower() in value for kw in self.keywords):
                return True
        return False

    def filter(self) -> list[dict]:
        self.results = []
        for item in self.records:
            if self.match(item):
                self.results.append(item)
        return self.results
