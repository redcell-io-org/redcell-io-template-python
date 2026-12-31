"""Tiny HTTP service: /healthz and /version. Standard library only."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer


def route(path):
    """Return (status_code, body_dict) for a request path."""
    if path == "/healthz":
        return 200, {"status": "ok"}
    if path == "/version":
        return 200, {"version": os.environ.get("APP_VERSION", "dev")}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = route(self.path)
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, fmt, *args):  # keep logs quiet
        pass


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
