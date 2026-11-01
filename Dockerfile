FROM python:3.14-slim AS base

WORKDIR /app

RUN pip install --no-cache-dir flask

COPY . /app

EXPOSE 5000
ENV PYTHONUNBUFFERED=1

FROM base AS debug

CMD ["flask", "--app", "app", "run", "--debug", "--host=0.0.0.0", "--port=5000"]

FROM base AS production

CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000"]
