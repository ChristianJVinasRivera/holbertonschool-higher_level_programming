#!/usr/bin/python3
"""A small API implemented with Python's built-in HTTP server."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class APIHandler(BaseHTTPRequestHandler):
    """Serve a few simple GET endpoints."""

    def do_GET(self):
        """Send a text or JSON response for the requested endpoint."""
        if self.path == "/":
            status, content_type = 200, "text/plain"
            body = "Hello, this is a simple API!"
        elif self.path == "/data":
            status, content_type = 200, "application/json"
            body = json.dumps({"name": "John", "age": 30, "city": "New York"})
        elif self.path == "/status":
            status, content_type, body = 200, "text/plain", "OK"
        elif self.path == "/info":
            status, content_type = 200, "application/json"
            body = json.dumps({"version": "1.0", "description":
                               "A simple API built with http.server"})
        else:
            status, content_type = 404, "text/plain"
            body = "Endpoint not found"
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))


if __name__ == "__main__":
    HTTPServer(("", 8000), APIHandler).serve_forever()
