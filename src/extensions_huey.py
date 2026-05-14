from extensions import huey

import tasks.tasks  # noqa: F401 — побочный эффект: регистрация @huey.task

__all__ = ["huey"]
