"""A tiny standard-library web app for DevOps practice: an addition calculator."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json


PAGE = b"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Little Calculator</title>
    <style>
      * { box-sizing: border-box; }
      body {
        min-height: 100vh;
        margin: 0;
        display: grid;
        place-items: center;
        padding: 24px;
        background: linear-gradient(135deg, #6558f5, #37c8c2);
        color: #20213b;
        font-family: system-ui, sans-serif;
      }
      main {
        width: min(100%, 420px);
        padding: 32px;
        border-radius: 24px;
        background: #fff;
        box-shadow: 0 18px 50px #24205b44;
      }
      h1 { margin: 0 0 8px; font-size: 1.8rem; }
      p { margin: 0 0 24px; color: #666981; }
      .equation {
        display: grid;
        grid-template-columns: 1fr auto 1fr;
        align-items: center;
        gap: 12px;
      }
      input {
        width: 100%;
        min-width: 0;
        padding: 14px 10px;
        border: 2px solid #e5e5f1;
        border-radius: 12px;
        font: inherit;
        font-size: 1.25rem;
        text-align: center;
      }
      .plus { font-size: 1.5rem; font-weight: 700; }
      button {
        width: 100%;
        margin-top: 18px;
        padding: 14px;
        border: 0;
        border-radius: 12px;
        background: #6558f5;
        color: white;
        font: inherit;
        font-size: 1rem;
        font-weight: 700;
        cursor: pointer;
      }
      button:hover { background: #5043df; }
      #result {
        min-height: 32px;
        margin: 22px 0 0;
        color: #29264f;
        font-size: 1.35rem;
        font-weight: 700;
        text-align: center;
      }
    </style>
  </head>
  <body>
    <main>
      <h1>Little Calculator</h1>
      <p>Release 2: fast, simple addition practice.</p>
      <form id="calculator">
        <div class="equation">
          <input id="first" type="number" step="any" value="1" aria-label="First number">
          <span class="plus" aria-hidden="true">+</span>
          <input id="second" type="number" step="any" value="1" aria-label="Second number">
        </div>
        <button type="submit">Add</button>
      </form>
      <output id="result" aria-live="polite">1 + 1 = 2</output>
    </main>
    <script>
      const form = document.querySelector('#calculator');
      const first = document.querySelector('#first');
      const second = document.querySelector('#second');
      const result = document.querySelector('#result');

      form.addEventListener('submit', (event) => {
        event.preventDefault();
        const a = Number(first.value);
        const b = Number(second.value);
        result.textContent = `${a} + ${b} = ${a + b}`;
      });
    </script>
  </body>
</html>
"""


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            body = json.dumps({"status": "ok"}).encode("utf-8")
            content_type = "application/json; charset=utf-8"
            status = 200
        elif self.path == "/":
            body = PAGE
            content_type = "text/html; charset=utf-8"
            status = 200
        else:
            body = b"Not found\n"
            content_type = "text/plain; charset=utf-8"
            status = 404

        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format_string, *args):
        print(f"{self.address_string()} - {format_string % args}")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), RequestHandler)
    print("Serving on http://localhost:8000")
    server.serve_forever()
