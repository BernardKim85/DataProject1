FROM python:3.13-slim

LABEL org.opencontainers.image.title="Penguin Species Aggregation"
LABEL org.opencontainers.image.description="Aggregating measurements for penguins: Data Project 1"
LABEL org.opencontainers.image.source="https://github.com/BernardKim85/DataProject1"

COPY --from=ghcr.io/astral-sh/uv:0.12.18 /uv /bin/uv

RUN useradd --create-home app

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev --no-install-project --no-cache

COPY src/ ./src/

ENV PATH=/app/.venv/bin:${PATH}
ENV PYTHONPATH=/app/src

RUN mkdir -p /app/output && chown app:app /app/output

USER app

ENTRYPOINT ["python", "-m", "data_project_1.etl"]
