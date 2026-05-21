# Bill Bot

Flask-приложение со скрапингом через Playwright, фоновой обработкой через Huey/Redis и PostgreSQL.

## Требования

- Python 3.14
- Poetry
- PostgreSQL
- Redis
- Docker и Docker Compose, если запускаете через контейнеры

## Переменные окружения

Приложение читает `.env` и `.flaskenv` из корня проекта.

Минимальный локальный пример:

```env
SECRET_KEY=dev-secret-key
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/app_db
REDIS_HOST=localhost
REDIS_PORT=6379
FLASK_RUN_PORT=5001
```

Для Telegram-интеграции дополнительно:

```env
APP_BASE_URL=http://localhost:5001
TELEGRAM_SEND_SECRET_TOKEN=
TELEGRAM_SEND_BOT_TOKEN=
```

## Установка через Poetry

```bash
poetry install
```

Playwright требует отдельно скачать браузер:

```bash
poetry run python -m playwright install chromium
```

## Миграции Alembic

Применить миграции:

```bash
poetry run alembic upgrade head
```

Если команда запускается внутри Docker-контейнера или окружения, где Poetry уже установил зависимости без virtualenv:

```bash
alembic upgrade head
```

Создать новую миграцию автоматически по моделям:

```bash
poetry run alembic revision --autogenerate -m "описание миграции"
```

Откатить последнюю миграцию:

```bash
poetry run alembic downgrade -1
```

## Запуск Flask локально

Перед запуском убедитесь, что PostgreSQL и Redis доступны, а миграции применены.

Через Poetry script:

```bash
poetry run web-dev
```

Или напрямую через Flask:

```bash
poetry run flask --app src.wsgi:app run --host 0.0.0.0 --port 5001 --debug
```

Админка будет доступна по адресу:

```text
http://localhost:5001/admin/
```

## Запуск Huey worker

Для фоновых задач используйте отдельный процесс:

```bash
poetry run huey-worker
```

Важно: не запускайте worker как `huey_consumer extensions.huey`, иначе модуль с задачами не импортируется и задачи не зарегистрируются.

## Production через Gunicorn

```bash
poetry run web
```

Скрипт запускает `gunicorn` с приложением `src.wsgi:app`.

## Docker Compose

Собрать и запустить сервисы:

```bash
docker compose up --build
```

Запустить в фоне:

```bash
docker compose up -d --build
```

Посмотреть логи приложения:

```bash
docker compose logs -f app
```

Посмотреть логи worker:

```bash
docker compose logs -f app-huey-worker
```

Остановить контейнеры:

```bash
docker compose down
```

Удалить контейнеры и локальные volumes проекта:

```bash
docker compose down -v
```

## Полезные проверки

Форматирование и статический анализ:

```bash
make all
```

