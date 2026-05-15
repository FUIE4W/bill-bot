from __future__ import annotations
from sqlalchemy import select
from extensions import db
from models.keyword import Keyword


class KeywordDAO:

    @staticmethod
    def get_all_names() -> list[str]:
        stmt = select(Keyword.name)
        return list(db.session.scalars(stmt))