FROM python:3.12-slim

WORKDIR /app

ENV PATH="/root/.local/bin/:$PATH"
ENV UV_PROJECT_ENVIRONMENT="/usr/local"

RUN apt-get update -y \
    && apt-get install -y curl ca-certificates \
    && apt-get -y clean all \
    && rm -rf /var/lib/apt/lists/*

# install uv
ADD https://astral.sh/uv/install.sh /uv-installer.sh
RUN sh /uv-installer.sh && rm /uv-installer.sh

COPY . /app/

RUN uv sync --frozen

# CMD ["gunicorn", "-c", "gunicorn.conf.py"]
