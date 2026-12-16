FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /uvx /bin/
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
RUN --mount=type=secret,id=build_ca \
    if [ -f /run/secrets/build_ca ]; then SSL_CERT_FILE=/run/secrets/build_ca uv sync --frozen --no-dev; \
    else uv sync --frozen --no-dev; fi
COPY src ./src
COPY data ./data
RUN useradd --create-home --uid 10001 appuser && chown appuser:appuser /app && chown -R appuser:appuser /app/data
USER appuser
EXPOSE 8000
CMD ["/app/.venv/bin/uvicorn", "src.adapters.inbound.api.app:app", "--host", "0.0.0.0", "--port", "8000"]
