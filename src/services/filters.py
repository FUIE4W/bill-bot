from choices import SEARCH_FIELDS
from dao.keyword import KeywordDAO
from dto import DraftLawDTO


class KeywordFilter:
    def __init__(self, records: list[DraftLawDTO]):
        self.records = records
        self.results: list[DraftLawDTO] = []
        self.keywords = KeywordDAO.get_all_names()

    def match(self, item: DraftLawDTO) -> bool:
        for field in SEARCH_FIELDS:
            value = (getattr(item, field, None) or "").lower()
            if any(kw.lower() in value for kw in self.keywords):
                return True
        return False

    def filter(self) -> list[DraftLawDTO]:
        self.results = []
        for item in self.records:
            if self.match(item):
                self.results.append(item)
        return self.results
