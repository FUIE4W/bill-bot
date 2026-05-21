"""Запуск Huey consumer с регистрацией тасков (см. extensions_huey)."""

import os
import shutil
import subprocess
import sys


def main() -> None:
    huey_exe = shutil.which("huey_consumer")
    if not huey_exe:
        print(
            "huey_consumer не найден в PATH (установите зависимости: poetry install)",
            file=sys.stderr,
        )
        raise SystemExit(1)

    env = os.environ.copy()
    src_dir = os.path.dirname(os.path.abspath(__file__))
    prev = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = os.pathsep.join([p for p in (src_dir, prev) if p])

    workers = os.environ.get("HUEY_WORKERS", default="4")
    cmd = [huey_exe, "extensions_huey.huey", "-w", workers]
    raise SystemExit(subprocess.call(cmd, env=env))
