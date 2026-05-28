import os
from pathlib import Path

from dotenv import load_dotenv

_ROOT = Path(__file__).resolve().parent.parent
# Сначала .env (секреты и DATABASE_URL), затем .flaskenv — не перезаписывает уже заданные ключи.
load_dotenv(_ROOT / ".env", override=False)
load_dotenv(_ROOT / ".flaskenv", override=False)


def _env_bool(name: str, default: bool) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.lower() in ("1", "true", "yes", "on")


_dev_debug_default = _env_bool("FLASK_DEBUG", True)


class RunEnv:
    DEV_HOST = os.environ.get("FLASK_RUN_HOST") or os.environ.get("HOST", "0.0.0.0")
    DEV_PORT = int(os.environ.get("FLASK_RUN_PORT") or os.environ.get("PORT", "5001"))
    DEV_DEBUG = _dev_debug_default
    DEV_USE_RELOADER = _env_bool("FLASK_USE_RELOADER", _dev_debug_default)

    GUNICORN_HOST = os.environ.get("HOST", "0.0.0.0")
    GUNICORN_PORT = os.environ.get("PORT", "5001")
    GUNICORN_WORKERS = os.environ.get("WEB_CONCURRENCY", "4")
    GUNICORN_LOG_LEVEL = os.environ.get("GUNICORN_LOG_LEVEL", "info")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    # Пароль по умолчанию «admin»; в продакшене задайте ADMIN_PASSWORD_HASH
    ADMIN_PASSWORD_HASH = os.getenv(
        "ADMIN_PASSWORD_HASH",
        "scrypt:32768:8:1$nMqdf7i1iGB7qgLL$a9c3fa1f3321151de799f200ba5ece4e238146cebad667177cc5d782c0d9cdc3c6b94c30a7a717af85004841f27473ff8bbceddffca649e1460ddbfe03e2da83",
    )
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5432/app_db",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
    # Локаль Babel (форматы дат, gettext); только русская
    BABEL_DEFAULT_LOCALE = "ru_RU"
    BABEL_DEFAULT_TIMEZONE = os.getenv("TIME_ZONE", "Asia/Bishkek")
    PROEKTY_PODZAKONNYCH_AKTOV = "https://admin.koomtalkuu.gov.kg/ru/api/public/search/"
    PROEKTY_PODZAKONNYCH_AKTOV_DETAIL = "https://admin.koomtalkuu.gov.kg/ru/api/public/search/npa/{}"
    PROEKTY_PODZAKONNYCH_AKTOV_VIEW = "https://koomtalkuu.gov.kg/ru/view-npa/{}"
    ZAKONOPROEKTY = "https://koomtalkuu.gov.kg/ru/npa/zakonoproekty"
    SCRAPE_URLS = [PROEKTY_PODZAKONNYCH_AKTOV, ZAKONOPROEKTY]
    LOG_FILE = "parser.log"
    PAGE_TIMEOUT = 30_000
    NETWORK_IDLE_TIMEOUT = 10_000
    MAX_PAGES = 5
    APP_BASE_URL = os.getenv("APP_BASE_URL", "http://localhost:5001")

    TELEGRAM_SEND_SECRET_TOKEN = os.getenv("TELEGRAM_SEND_SECRET_TOKEN", "")
    TELEGRAM_SEND_BOT_TOKEN = os.getenv("TELEGRAM_SEND_BOT_TOKEN", "")
