FROM node:24-bookworm-slim AS node-runtime

FROM python:3.12-slim-bookworm AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

FROM base AS static-legacy
COPY src/ ./src/
USER 10001:10001
EXPOSE 8080
CMD ["python", "-m", "http.server", "8080", "--bind", "0.0.0.0", "--directory", "/app/src"]

FROM base AS tests
COPY --from=node-runtime /usr/local/bin/node /usr/local/bin/node

COPY requirements-dev.txt ./
RUN python -m pip install --no-cache-dir -r requirements-dev.txt

COPY pytest.ini ./
COPY src/ ./src/
COPY tests/ ./tests/

CMD ["sh", "-c", "python --version && node --version && python -m pytest -v -p no:cacheprovider && node tests/api.tests.js"]

FROM nginxinc/nginx-unprivileged:1.28-alpine AS web
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
COPY src/ /usr/share/nginx/html/
EXPOSE 8080
