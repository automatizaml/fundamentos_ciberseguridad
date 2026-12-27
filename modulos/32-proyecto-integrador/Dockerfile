# Candidato de sandbox. Sustituir tag por digest verificado y lock con hashes antes de release.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY requirements-app.txt requirements-postgres.txt ./
# El adaptador PostgreSQL se incluye para staging, pero no se verificó su construcción aquí.
RUN pip install --no-cache-dir -r requirements-app.txt -r requirements-postgres.txt
COPY app/ ./app/
USER 10001:10001
EXPOSE 8000
CMD ["python","-m","uvicorn","app.api:factory","--factory","--host","0.0.0.0","--port","8000","--no-access-log","--no-proxy-headers","--limit-concurrency","32","--timeout-keep-alive","5"]
