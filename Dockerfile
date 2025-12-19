FROM python:3.12-slim-bookworm AS builder

ENV UV_PROJECT_ENVIRONMENT=/opt/app/.venv
WORKDIR /opt/app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock ./
COPY src ./src

RUN uv sync --frozen --no-dev

FROM python:3.12-slim-bookworm

ARG UID=10001
ARG GID=10001

RUN groupadd --gid "${GID}" appgroup && \
    adduser \
    --disabled-password \
    --gecos "" \
    --home "/opt/app" \
    --shell "/usr/sbin/nologin" \
    --uid "${UID}" \
    --gid "${GID}" \
    appuser

WORKDIR /opt/app
ENV PATH="/opt/app/.venv/bin:$PATH"

COPY --from=builder --chown=appuser:appgroup /opt/app/.venv ./.venv
COPY --from=builder --chown=appuser:appgroup /opt/app/src ./src

USER appuser

EXPOSE 8080

# CMD ["uvicorn", "--app-dir", "src", "mysalary_mcp_server.main:app", "--host", "0.0.0.0", "--port", "8080", "--proxy-headers"]
CMD ["fastmcp", "run", "src/mysalary_mcp_server/main.py", "--transport", "http", "--host", "0.0.0.0", "--port", "8080"]
