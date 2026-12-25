FROM python:3.12-alpine3.20

LABEL org.bstu.course="RSIOT" \
      org.bstu.student.id="230258" \
      org.bstu.variant="19" \
      org.bstu.student.slug="230258-v19"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8099

WORKDIR /app
COPY app.py test_app.py ./

RUN python -m unittest -v test_app.py

EXPOSE 8099
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8099/healthz', timeout=2)" || exit 1

CMD ["python", "app.py"]
