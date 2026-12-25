"""Тесты сервиса readings (вариант 19)."""
import unittest

import app


class TestReadings(unittest.TestCase):
    def test_threshold_overheat(self):
        res = app.evaluate_reading(31.5, 40.0, 28.0)
        self.assertEqual(res["alerts"], ["overheat"])
        self.assertEqual(res["decision"], "alert")
        self.assertEqual(res["severity"], "critical")
        self.assertEqual(res["threshold_c"], 28.0)

    def test_normal_reading(self):
        res = app.evaluate_reading(21.0, 50.0, 28.0)
        self.assertEqual(res["alerts"], [])
        self.assertEqual(res["decision"], "ok")
        self.assertEqual(res["severity"], "normal")

    def test_humidity_and_overheat(self):
        res = app.evaluate_reading(30.0, 80.0, 28.0)
        self.assertEqual(res["alerts"], ["overheat", "humid"])
        self.assertEqual(res["decision"], "alert")
        self.assertEqual(res["severity"], "critical")

    def test_root_metadata(self):
        payload = app.root_response()
        self.assertEqual(payload["service"], "smartdom-readings")
        self.assertEqual(payload["variant"], "19")
        self.assertEqual(payload["slug"], "230258-v19")


if __name__ == "__main__":
    unittest.main()
