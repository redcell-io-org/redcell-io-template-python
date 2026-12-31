import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import app


class RouteTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(app.route("/healthz"), (200, {"status": "ok"}))

    def test_version_default(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(app.route("/version"), (200, {"version": "dev"}))

    def test_version_env(self):
        with mock.patch.dict(os.environ, {"APP_VERSION": "1.2.3"}):
            self.assertEqual(app.route("/version"), (200, {"version": "1.2.3"}))

    def test_unknown_path(self):
        status, _ = app.route("/nope")
        self.assertEqual(status, 404)


if __name__ == "__main__":
    unittest.main()
