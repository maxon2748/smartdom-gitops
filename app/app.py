"""СмартДом: сервис показаний датчиков (вариант 19).

Порог перегрева не захардкожен: он приходит из ConfigMap readings-config,
созданного Terraform, через переменную окружения ALERT_THRESHOLD_C.
"""
from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

APP_NAME = "smartdom-readings"
VARIANT = os.environ.get("APP_VARIANT", "19")
SLUG = os.environ.get("APP_SLUG", "230258-v19")
PORT = int(os.environ.get("PORT", "8099"))
THRESHOLD_C = float(os.environ.get("ALERT_THRESHOLD_C", "28"))
VERSION = os.environ.get("APP_VERSION", "local")
FEATURE = "readings-v2"
HUMIDITY_LIMIT = 75.0


def evaluate_reading(temp_c: float, humidity: float, threshold_c: float) -> dict:
    """Оценить показания датчика по порогу из ConfigMap."""
    alerts: list[str] = []
    if temp_c >= threshold_c:
        alerts.append("overheat")
    if humidity >= HUMIDITY_LIMIT:
        alerts.append("humid")
    severity = "critical" if "overheat" in alerts else ("warning" if alerts else "normal")
    return {
        "alerts": alerts,
        "decision": "alert" if alerts else "ok",
        "severity": severity,
        "threshold_c": threshold_c,
    }


def root_response() -> dict:
    return {
        "service": APP_NAME,
        "version": VERSION,
        "variant": VARIANT,
        "slug": SLUG,
        "port": PORT,
        "threshold_c": THRESHOLD_C,
        "feature": FEATURE,
    }


class Handler(BaseHTTPRequestHandler):
    def _json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/healthz":
            self._json(200, {"status": "ok"})
            return
        if parsed.path == "/":
            self._json(200, root_response())
            return
        if parsed.path == "/readings/evaluate":
            query = parse_qs(parsed.query)
            try:
                temp_c = float(query.get("temp", ["0"])[0])
                humidity = float(query.get("humidity", ["0"])[0])
            except ValueError:
                self._json(400, {"error": "temp and humidity must be numbers"})
                return
            result = evaluate_reading(temp_c, humidity, THRESHOLD_C)
            result["device"] = query.get("device", ["sensor-19"])[0]
            self._json(200, result)
            return
        self._json(404, {"error": "not found"})

    def log_message(self, fmt: str, *args) -> None:
        print(f"{self.address_string()} - {fmt % args}", flush=True)


if __name__ == "__main__":
    print(f"{APP_NAME} {VERSION} on :{PORT} threshold={THRESHOLD_C} feature={FEATURE}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
