from sqlalchemy import select

from dto import DraftLawDTO
from extensions import db
from models.draft_laws import DraftLawsModel


class DraftLawsDAO:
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
        data: DraftLawDTO,
        commit: bool = True,
    ) -> DraftLawsModel:
        row = DraftLawsModel(
            title=data.title,
            published_at=data.published_at,
            discussion_end=data.discussion_end,
            project_type=data.project_type,
            developer=data.developer,
            site_id=data.site_id,
            url=data.url,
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
        data: DraftLawDTO,
        commit: bool = True,
    ) -> DraftLawsModel:
        row.title = data.title
        row.published_at = data.published_at
        row.discussion_end = data.discussion_end
        row.project_type = data.project_type
        row.developer = data.developer
        row.site_id = data.site_id
        row.url = data.url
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
        data: DraftLawDTO,
        commit: bool = True,
    ) -> tuple[DraftLawsModel, bool]:
        existing = DraftLawsDAO.get_by_site_id(data.site_id)
        if existing is None:
            return (
                DraftLawsDAO.create(
                    data=data,
                    commit=commit,
                ),
                True,
            )
        return (
            DraftLawsDAO.update(
                existing,
                data=data,
                commit=commit,
            ),
            False,
        )
