# flake8: noqa: E402
import sys
from pathlib import Path

_pkg_dir = Path(__file__).resolve().parent
_project_root = _pkg_dir.parent
for _p in (_project_root, _pkg_dir):
    _s = str(_p)
    if _s not in sys.path:
        sys.path.insert(0, _s)

import flask_admin
from flask import Flask, redirect, url_for
from jinja2 import ChoiceLoader, FileSystemLoader

import models  # noqa: F401 — регистрация моделей в metadata SQLAlchemy
from admin import SecureAdminIndexView, register_admin
from auth.views import bp as auth_bp
from config import Config
from extensions import admin, babel, db, login_manager
from notifications.telegram_views import bp as telegram_bp


def create_app() -> Flask:
    app = Flask(__name__)
    _fa_templates = Path(flask_admin.__file__).resolve().parent / "templates"
    app.jinja_env.loader = ChoiceLoader(
        [app.jinja_env.loader, FileSystemLoader(str(_fa_templates))]
    )

    app.config.from_object(Config)
    babel.init_app(app)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    admin.init_app(app, index_view=SecureAdminIndexView(name="Главная"))
    register_admin()
    app.register_blueprint(auth_bp)
    app.register_blueprint(telegram_bp)

    @app.get("/")
    def _root():
        return redirect(url_for("admin.index"))

    return app
