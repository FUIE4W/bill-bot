from flask import Flask
from config import Config
from extensions import db, admin
from admin import register_admin
from web.routes import bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    admin.init_app(app)
    register_admin()
    app.register_blueprint(bp)
    return app
