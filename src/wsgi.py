"""WSGI: `gunicorn src.wsgi:app` или `flask --app src.wsgi:app run`."""

from .run import app

__all__ = ["app"]
