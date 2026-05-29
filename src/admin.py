from datetime import datetime

from flask import redirect, request, url_for
from flask_admin import AdminIndexView
from flask_admin.contrib.sqla import ModelView
from flask_admin.menu import MenuLink
from flask_admin.model import typefmt
from flask_babel import format_datetime
from flask_login import current_user
from markupsafe import Markup

from extensions import admin, db
from models import DraftLawsModel, Keyword, TelegramUserModel
from models.kenesh import KeneshModel

_logout_added = False
_keyword_view_added = False
_draft_laws_view_added = False
_telegram_user_view_added = False
_kenesh_view_added = False


def _admin_datetime_formatter(view, value, name):
    if value is None:
        return ""
    if isinstance(value, datetime):
        return format_datetime(value, format="medium")
    return str(value)


class SecureAdminIndexView(AdminIndexView):
    def is_accessible(self) -> bool:
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for("auth.login", next=request.url))


class SecureModelView(ModelView):
    column_type_formatters = {
        **typefmt.BASE_FORMATTERS,
        datetime: _admin_datetime_formatter,
    }
    column_type_formatters_detail = {
        **typefmt.DETAIL_FORMATTERS,
        datetime: _admin_datetime_formatter,
    }
    column_type_formatters_export = {
        **typefmt.EXPORT_FORMATTERS,
        datetime: _admin_datetime_formatter,
    }

    def is_accessible(self) -> bool:
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for("auth.login", next=request.url))


class KeywordAdminView(SecureModelView):
    column_list = ("id", "name", "created_at", "updated_at")
    column_searchable_list = ("name",)
    column_default_sort = ("name", False)
    form_columns = ("name",)
    column_labels = {
        "id": "ID",
        "name": "Ключевое слово",
        "created_at": "Создано",
        "updated_at": "Обновлено",
    }


class DraftLawsAdminView(SecureModelView):
    can_create = False
    can_edit = False
    can_delete = False
    can_view_details = False

    column_list = (
        "id",
        "title",
        "published_at",
        "discussion_end",
        "project_type",
        "developer",
        "site_id",
        "created_at",
    )
    column_formatters = {
        "site_id": lambda v, c, m, p: (
            Markup(f'<a href="{m.site_id}" target="_blank">{m.site_id}</a>')
            if m.site_id
            else ""
        )
    }
    column_searchable_list = ("title", "site_id", "developer", "project_type")
    column_filters = (
        "published_at",
        "discussion_end",
        "project_type",
        "developer",
        "site_id",
    )
    column_default_sort = ("published_at", True)
    column_labels = {
        "id": "ID",
        "title": "Название",
        "published_at": "Публикация",
        "discussion_end": "Окончание обсуждения",
        "project_type": "Вид проекта",
        "developer": "Разработчик",
        "site_id": "ID на сайте",
        "created_at": "Создано",
    }


class KeneshAdminView(SecureModelView):
    can_create = False
    can_edit = False
    can_delete = False
    can_view_details = False

    column_list = (
        "id",
        "title",
        "published_at",
        "site_id",
        "created_at",
    )
    column_formatters = {
        "site_id": lambda v, c, m, p: (
            Markup(f'<a href="{m.url}" target="_blank">{m.site_id}</a>')
            if m.site_id
            else ""
        )
    }
    column_searchable_list = ("title", "site_id")
    column_filters = ("published_at", "site_id")
    column_default_sort = ("published_at", True)
    column_labels = {
        "id": "ID",
        "title": "Название",
        "published_at": "Публикация",
        "site_id": "ID на сайте",
        "created_at": "Создано",
    }


class TelegramUserAdminView(SecureModelView):
    can_create = True
    can_edit = True
    can_delete = True

    column_list = ("id", "chat_id", "username", "created_at", "updated_at")
    column_searchable_list = ("username",)
    column_default_sort = ("created_at", True)
    form_columns = ("chat_id", "username")
    column_labels = {
        "id": "ID",
        "chat_id": "Chat ID",
        "username": "Telegram Username",
        "created_at": "Создано",
        "updated_at": "Обновлено",
    }


def register_admin() -> None:
    global _draft_laws_view_added
    global _keyword_view_added
    global _logout_added
    global _telegram_user_view_added
    global _kenesh_view_added

    if not _logout_added:
        admin.add_link(
            MenuLink(
                name="Выйти",
                endpoint="auth.logout",
                icon_type="fa",
                icon_value="fa-sign-out",
            )
        )
        _logout_added = True

    if not _keyword_view_added:
        admin.add_view(
            KeywordAdminView(
                Keyword,
                db.session,
                name="Ключевые слова",
                endpoint="keywords",
            )
        )
        _keyword_view_added = True

    if not _draft_laws_view_added:
        admin.add_view(
            DraftLawsAdminView(
                DraftLawsModel,
                db.session,
                name="Проекты НПА",
                endpoint="draft_laws",
            )
        )
        _draft_laws_view_added = True

    if not _kenesh_view_added:
        admin.add_view(
            KeneshAdminView(
                KeneshModel,
                db.session,
                name="Кенеш",
                endpoint="kenesh",
            )
        )
        _kenesh_view_added = True

    if not _telegram_user_view_added:
        admin.add_view(
            TelegramUserAdminView(
                TelegramUserModel,
                db.session,
                name="Telegram пользователи",
                endpoint="telegram_users",
            )
        )
        _telegram_user_view_added = True
