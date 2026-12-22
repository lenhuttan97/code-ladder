"""A small local API for this lesson. Start it with: python3 fake_api.py"""

import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

BOOKS = [
    {"id": 1, "title": "Học Python", "author": "Lan", "year": 2024},
    {"id": 2, "title": "Học SQL", "author": "Lan", "year": 2025},
    {"id": 3, "title": "Học Redis", "author": "Minh", "year": 2026},
]
flaky_calls = 0


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global flaky_calls
        url = urlparse(self.path)
        if url.path == "/books":
            author = parse_qs(url.query).get("author", [None])[0]
            books = [b for b in BOOKS if author is None or b["author"] == author]
            self.send_json(200, {"books": books})
        elif url.path == "/books/1":
            self.send_json(200, BOOKS[0])
        elif url.path == "/books/slow":
            time.sleep(2)
            self.send_json(200, BOOKS[0])
        elif url.path == "/broken":
            self.send_json(500, {"error": "máy chủ hỏng"})
        elif url.path == "/flaky":
            flaky_calls += 1
            if flaky_calls % 3 == 0:
                self.send_json(200, {"status": "ok"})
            else:
                self.send_json(503, {"error": "đang bận"})
        elif url.path == "/page":
            self.send_body(200, "text/html", "<h1>Trang web</h1>")
        else:
            self.send_json(404, {"error": "không có sách"})

    def send_json(self, status, data):
        self.send_body(status, "application/json", json.dumps(data, ensure_ascii=False))

    def send_body(self, status, content_type, text):
        try:
            self.send_response(status)
            self.send_header("Content-Type", f"{content_type}; charset=utf-8")
            self.end_headers()
            self.wfile.write(text.encode("utf-8"))
        except BrokenPipeError:
            pass

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    print("API chạy ở http://127.0.0.1:8025, nhấn Ctrl-C để dừng", flush=True)
    ThreadingHTTPServer(("127.0.0.1", 8025), Handler).serve_forever()
