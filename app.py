"""A tiny standard-library web app for the DevOps practice project."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = json.dumps({"status": "ok"}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
        elif self.path == "/":
            body = b"""<!doctype html>
<html lang="en">
  <head><meta charset="utf-8"><title>DevOps Practice App</title></head>
  <body>
    <h1>It works!</h1>
    <p>This tiny app is our safe DevOps practice project.</p>
    <p>Health check: <a href="/health">/health</a></p>
  </body>
</html>
"""
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
        else:
            body = b"Not found\n"
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")

        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        print(f"{self.address_string()} - {format_string % args}")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), RequestHandler)
    print("Serving on http://localhost:8000")
    server.serve_forever()
