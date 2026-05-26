FROM python:3.14 AS base

## Base setup
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONFAULTHANDLER=1
ENV PYTHONUNBUFFERED=1
ENV ROOT=/app
ENV PYTHONPATH=/app/src/

WORKDIR ${ROOT}

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    gettext \
    && rm -rf /var/lib/apt/lists/*

# Install poetry
RUN pip install poetry

# Poetry configs
RUN poetry config virtualenvs.create false

# Install packages
COPY pyproject.toml poetry.lock ${ROOT}/
RUN poetry install --no-root --without dev
RUN playwright install chromium --with-deps
# Add commands
COPY docker/commands ${ROOT}/commands
RUN chmod +x ${ROOT}/commands/*
ENV PATH=${ROOT}/commands:$PATH


FROM base AS dev

## Base setup
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONFAULTHANDLER=1
ENV PYTHONUNBUFFERED=1
ENV ROOT=/app
ENV PYTHONPATH=/app/src/

RUN poetry install --no-root --with dev


FROM base AS api

## Base setup
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONFAULTHANDLER=1
ENV PYTHONUNBUFFERED=1
ENV ROOT=/app
ENV PYTHONPATH=/app/src/

COPY src ${ROOT}/src

WORKDIR ${ROOT}/src

ENTRYPOINT [ "entrypoint.sh" ]
CMD [ "start.sh" ]
