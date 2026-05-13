import os


def _env_bool(name: str, default: bool) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.lower() in ("1", "true", "yes", "on")


_dev_debug_default = _env_bool("FLASK_DEBUG", True)


class RunEnv:
    DEV_HOST = os.environ.get("FLASK_RUN_HOST") or os.environ.get("HOST", "0.0.0.0")
    DEV_PORT = int(os.environ.get("FLASK_RUN_PORT") or os.environ.get("PORT", "5000"))
    DEV_DEBUG = _dev_debug_default
    DEV_USE_RELOADER = _env_bool("FLASK_USE_RELOADER", _dev_debug_default)

    GUNICORN_HOST = os.environ.get("HOST", "0.0.0.0")
    GUNICORN_PORT = os.environ.get("PORT", "5000")
    GUNICORN_WORKERS = os.environ.get("WEB_CONCURRENCY", "4")
    GUNICORN_LOG_LEVEL = os.environ.get("GUNICORN_LOG_LEVEL", "info")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5432/app_db",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
