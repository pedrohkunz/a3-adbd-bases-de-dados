FROM python:3.12-slim

RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /opt/venv

COPY requirements.txt /tmp/requirements.txt
RUN /opt/venv/bin/pip install --upgrade pip && \
    /opt/venv/bin/pip install -r /tmp/requirements.txt

WORKDIR /app
COPY . /app

ENV PATH="/opt/venv/bin:$PATH"

CMD ["sh", "-c", "python seed_postgres.py && python seed_mongo.py"]

