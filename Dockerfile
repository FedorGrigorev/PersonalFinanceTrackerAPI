FROM python:3.14-slim AS base

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000
ENV PYTHONUNBUFFERED=1

FROM base AS debug

CMD ["sh", "-c", "exec flask run --host=0.0.0.0 --port=${PORT:-5000}"]
FROM base AS production

CMD ["sh", "-c", "exec flask run --host=0.0.0.0 --port=${PORT:-5000}"]