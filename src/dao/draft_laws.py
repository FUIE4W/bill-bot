from __future__ import annotations

from datetime import datetime
from typing import Any

from sqlalchemy import select

from extensions import db
from models.draft_laws import DraftLawsModel


class DraftLawsDAO:
    """Запросы к таблице draft_laws (изоляция SQLAlchemy от сервисов/тасков)."""

    @staticmethod
    def get_by_id(item_id: int) -> DraftLawsModel | None:
        return db.session.get(DraftLawsModel, item_id)

    @staticmethod
    def get_by_site_id(site_id: str) -> DraftLawsModel | None:
        stmt = select(DraftLawsModel).where(DraftLawsModel.site_id == site_id).limit(1)
        return db.session.scalars(stmt).first()

    @staticmethod
    def list_recent(*, limit: int = 100, offset: int = 0) -> list[DraftLawsModel]:
        stmt = (
            select(DraftLawsModel)
            .order_by(DraftLawsModel.published_at.desc().nulls_last())
            .offset(offset)
            .limit(limit)
        )
        return list(db.session.scalars(stmt))

    @staticmethod
    def create(
        *,
        title: str,
        published_at: datetime | None,
        discussion_end: datetime | None = None,
        project_type: str | None = None,
        developer: str | None = None,
        site_id: str | None = None,
        commit: bool = True,
    ) -> DraftLawsModel:
        row = DraftLawsModel(
            title=title,
            published_at=published_at,
            discussion_end=discussion_end,
            project_type=project_type,
            developer=developer,
            site_id=site_id,
        )
        db.session.add(row)
        if commit:
            db.session.commit()
        else:
            db.session.flush()
        return row

    @staticmethod
    def update(
        row: DraftLawsModel,
        *,
        commit: bool = True,
        **fields: Any,
    ) -> DraftLawsModel:
        skip = frozenset({"id", "created_at", "updated_at"})
        for key, value in fields.items():
            if key in skip or not hasattr(row, key):
                continue
            setattr(row, key, value)
        if commit:
            db.session.commit()
        else:
            db.session.flush()
        return row

    @staticmethod
    def delete(row: DraftLawsModel, *, commit: bool = True) -> None:
        db.session.delete(row)
        if commit:
            db.session.commit()
        else:
            db.session.flush()

    @staticmethod
    def upsert_by_site_id(
        *,
        site_id: str,
        title: str,
        published_at: datetime | None,
        discussion_end: datetime | None = None,
        project_type: str | None = None,
        developer: str | None = None,
        commit: bool = True,
    ) -> DraftLawsModel:
        existing = DraftLawsDAO.get_by_site_id(site_id)
        if existing is None:
            return DraftLawsDAO.create(
                title=title,
                published_at=published_at,
                discussion_end=discussion_end,
                project_type=project_type,
                developer=developer,
                site_id=site_id,
                commit=commit,
            ), True
        return DraftLawsDAO.update(
            existing,
            title=title,
            published_at=published_at,
            discussion_end=discussion_end,
            project_type=project_type,
            developer=developer,
            commit=commit,
        ), False
