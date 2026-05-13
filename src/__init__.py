import sys
from pathlib import Path

_pkg_dir = Path(__file__).resolve().parent
_project_root = _pkg_dir.parent
for _p in (_project_root, _pkg_dir):
    _s = str(_p)
    if _s not in sys.path:
        sys.path.insert(0, _s)

from flask import Flask
from auth.views import bp as auth_bp
from config import Config
from extensions import admin, db, login_manager
from admin import SecureAdminIndexView, register_admin
from web.routes import bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    admin.init_app(app, index_view=SecureAdminIndexView(name="Главная"))
    register_admin()
    app.register_blueprint(auth_bp)
    app.register_blueprint(bp)
    return app
