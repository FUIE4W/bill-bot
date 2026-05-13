from flask import redirect, request, url_for
from flask_admin import AdminIndexView
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user


class SecureAdminIndexView(AdminIndexView):
    def is_accessible(self) -> bool:
        return current_user.is_authenticated

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for("auth.login", next=request.url))


class SecureModelView(ModelView):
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


def register_admin() -> None:
    """Регистрируйте модели: from extensions import admin, db — затем admin.add_view(SecureModelView(MyModel, db.session))."""
    from flask_admin.menu import MenuLink

    from extensions import admin, db

    if not getattr(register_admin, "_logout_added", False):
        admin.add_link(
            MenuLink(
                name="Выйти",
                endpoint="auth.logout",
                icon_type="fa",
                icon_value="fa-sign-out",
            )
        )
        register_admin._logout_added = True

    if not getattr(register_admin, "_keyword_view_added", False):
        from models.keyword import Keyword

        admin.add_view(
            KeywordAdminView(
                Keyword,
                db.session,
                name="Ключевые слова",
                endpoint="keywords",
            )
        )
        register_admin._keyword_view_added = True
