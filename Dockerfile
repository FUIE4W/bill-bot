FROM python:3.13-slim
WORKDIR /app
COPY pyproject.toml poetry.lock* ./
RUN pip install poetry && poetry config virtualenvs.create false
RUN poetry install --no-interaction --no-ansi
COPY . .
ENV PYTHONPATH=/app/src
CMD ["sh", "-c", "poetry run alembic upgrade head && poetry run web"]
