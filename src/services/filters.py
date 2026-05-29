from collections.abc import Sequence

from choices import SEARCH_FIELDS
from dao.keyword import KeywordDAO
from dto import DraftLawDTO
from dto.kenesh import KeneshDTO

AnyDTO = DraftLawDTO | KeneshDTO


class KeywordFilter:
    def __init__(self, records: Sequence[AnyDTO]):
        self.records = records
        self.results: list[AnyDTO] = []
        self.keywords = KeywordDAO.get_all_names()

    def match(self, item: AnyDTO) -> bool:
        for field in SEARCH_FIELDS:
            value = (getattr(item, field, None) or "").lower()
            if any(kw.lower() in value for kw in self.keywords):
                return True
        return False

    def filter(self) -> list[AnyDTO]:
        self.results = []
        for item in self.records:
            if self.match(item):
                self.results.append(item)
        return self.results
