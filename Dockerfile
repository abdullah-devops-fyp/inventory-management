FROM python:3.12.16-alpine3.25

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt ./
# requirements.txt holds runtime dependencies only (tests use requirements-dev.txt).
# pip, setuptools and wheel are removed afterwards: they are not needed at runtime
# and were the source of HIGH CVEs in the base image (ADR 0020).
# The uninstall is grouped so `|| true` can never hide a failed install.
RUN apk upgrade --no-cache \
  && pip install --no-cache-dir -r requirements.txt \
  && (pip uninstall -y pip setuptools wheel || true)

RUN adduser -D -u 10001 appuser

COPY --chown=appuser:appuser app ./app

USER appuser

EXPOSE 8001

HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8001/health', timeout=2)"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
