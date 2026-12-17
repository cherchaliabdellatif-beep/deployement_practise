FROM python:3.14-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
COPY app.py ./app.py

RUN useradd --system --no-create-home appuser
USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD python -c "from urllib.request import urlopen; urlopen('http://127.0.0.1:8000/health', timeout=2)" || exit 1

CMD ["python", "app.py"]
