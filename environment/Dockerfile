FROM python:3.13-slim-bookworm@sha256:4efa69bf17acab9bc1a162bce5731d580f8f01c28ea5e9bcde76f7c4f3d5e84d

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
