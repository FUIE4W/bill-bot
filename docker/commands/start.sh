#!/bin/bash
poetry run cli set_telegram_webhook_for_send

alembic upgrade head

case "$ENV" in
"DEV")
    flask run --host 0.0.0.0 --port 5001 --debug --reload
    ;;
"PRODUCTION")
    gunicorn src.wsgi:app --worker-class gevent --bind 0.0.0.0:5001 --workers $GUNICORN_WORKERS --timeout $GUNICORN_TIMEOUT --access-logfile -
    ;;
*)
    echo "NO ENV SPECIFIED!"
    exit 1
    ;;
esac
