FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /srv/play-nice

RUN pip install --no-cache-dir fastapi jinja2 uvicorn

COPY main.py ./
COPY templates ./templates
COPY static ./static

RUN useradd --create-home --uid 10001 playnice \
    && chmod -R go+rX /srv/play-nice
USER 10001

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--forwarded-allow-ips", "172.16.0.0/12"]
