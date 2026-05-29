from sqlalchemy import select

from dto.kenesh import KeneshDTO
from extensions import db
from models.kenesh import KeneshModel


class KeneshDAO:
    @staticmethod
    def get_by_site_id(site_id: str) -> KeneshModel | None:
        stmt = select(KeneshModel).where(KeneshModel.site_id == site_id).limit(1)
        return db.session.scalars(stmt).first()

    @staticmethod
    def create(*, data: KeneshDTO, commit: bool = True) -> KeneshModel:
        row = KeneshModel(
            site_id=data.site_id,
            title=data.title,
            published_at=data.published_at,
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
        row: KeneshModel, *, data: KeneshDTO, commit: bool = True
    ) -> KeneshModel:
        row.site_id = data.site_id
        row.title = data.title
        row.published_at = data.published_at
        row.url = data.url
        if commit:
            db.session.commit()
        else:
            db.session.flush()
        return row

    @staticmethod
    def upsert_by_site_id(
        *, data: KeneshDTO, commit: bool = True
    ) -> tuple[KeneshModel, bool]:
        existing = KeneshDAO.get_by_site_id(data.site_id)
        if existing is None:
            return KeneshDAO.create(data=data, commit=commit), True
        return KeneshDAO.update(existing, data=data, commit=commit), False
