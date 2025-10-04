# syntax=docker/dockerfile:1
FROM node:20-alpine

WORKDIR /workspace/app/frontend
COPY app/frontend/package.json app/frontend/package-lock.json* ./
RUN npm install || true
COPY app/frontend /workspace/app/frontend
EXPOSE 3000
