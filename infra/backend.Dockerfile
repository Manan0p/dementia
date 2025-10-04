# syntax=docker/dockerfile:1
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    git \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace/app/backend
COPY app/backend/requirements.txt /workspace/app/backend/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY app/backend /workspace/app/backend
COPY models /workspace/models
ENV PYTHONPATH=/workspace

EXPOSE 8000
