import os
import shutil
import sys

from config import RunEnv
from src import create_app

app = create_app()


def main() -> None:
    app.run(
        host=RunEnv.DEV_HOST,
        port=RunEnv.DEV_PORT,
        debug=RunEnv.DEV_DEBUG,
        use_reloader=RunEnv.DEV_USE_RELOADER,
    )


def run_prod() -> None:
    gunicorn = shutil.which("gunicorn")
    if not gunicorn:
        print("gunicorn не найден в PATH", file=sys.stderr)
        sys.exit(1)
    os.execvp(
        gunicorn,
        [
            gunicorn,
            "-w",
            RunEnv.GUNICORN_WORKERS,
            "-b",
            f"{RunEnv.GUNICORN_HOST}:{RunEnv.GUNICORN_PORT}",
            "--access-logfile",
            "-",
            "--error-logfile",
            "-",
            "--log-level",
            RunEnv.GUNICORN_LOG_LEVEL,
            "src.wsgi:app",
        ],
    )


if __name__ == "__main__":
    main()
