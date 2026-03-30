FROM python:3.11-slim

WORKDIR /app

COPY apps/api /app/apps/api
RUN pip install --no-cache-dir -e /app/apps/api

WORKDIR /app/apps/api
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
