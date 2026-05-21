import tasks.tasks  # noqa: F401 — побочный эффект: регистрация @huey.task
from extensions import huey

__all__ = ["huey"]
