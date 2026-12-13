import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlsplit

from portfolio_demo import evaluate

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status = 200
        values = parse_qs(urlsplit(self.path).query)
        try:
            result = evaluate(
                values.get("dataset", ["penguins"])[0],
                values.get("model", ["tree"])[0],
                int(values.get("chunk", ["40"])[0]),
            )
            data = json.dumps(result, allow_nan=False)
        except ValueError as error:
            status = 400
            data = json.dumps({"error": str(error)})
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data.encode())
