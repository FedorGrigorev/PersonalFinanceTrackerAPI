FROM python:3.14-slim

WORKDIR /app

RUN pip install --no-cache-dir flask

COPY . /app

EXPOSE 5001
ENV PYTHONUNBUFFERED=1

CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000"]