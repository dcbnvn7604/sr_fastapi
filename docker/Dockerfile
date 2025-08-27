from python:3.12.11-slim-bookworm
copy src /app
workdir /app
run apt update \
    && pip install -r requirements.txt \
    && pip install -r requirements.dev.txt
