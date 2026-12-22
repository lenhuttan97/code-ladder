"""Open the lesson pages in a headless browser and run checks.js against them.

Usage: python3 check.py [folder with the pages] [checks file]
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = Path(sys.argv[1] if len(sys.argv) > 1 else HERE).resolve()
CHECKS = Path(sys.argv[2] if len(sys.argv) > 2 else HERE / "checks.js").resolve()

# Runs before the page's own scripts, so checks.js can read what the page printed.
RECORDER = b"""<script>
window.logs = [];
console.log = (...parts) => logs.push(parts.join(" "));
window.addEventListener("error", (e) => logs.push(e.message));
</script>"""

RUNNER = """<!doctype html><meta charset="utf-8"><pre id="result"></pre><script>
const checks = [];
function check(page, width, run) { checks.push({ page, width, run }); }
function open(page, width) {
  return new Promise((resolve) => {
    const frame = document.createElement("iframe");
    frame.style.cssText = `width:${width}px;height:800px;border:0`;
    frame.src = page;
    frame.onload = () => resolve(frame);
    document.body.append(frame);
  });
}
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
</script><script src="/__checks__.js"></script><script>
(async () => {
  const lines = [];
  for (const { page, width, run } of checks) {
    const frame = await open(page, width);
    const equal = (name, actual, expected) => {
      const [a, b] = [JSON.stringify(actual), JSON.stringify(expected)];
      lines.push(a === b ? `ok ${page} ${width}px: ${name}` : `FAIL ${page} ${width}px: ${name}: got ${a}, want ${b}`);
    };
    try {
      await run(frame.contentDocument, frame.contentWindow, equal, frame);
    } catch (error) {
      lines.push(`FAIL ${page} ${width}px: ${error}`);
    }
    frame.remove();
  }
  document.getElementById("result").textContent = lines.join("\\n") + "\\nEND";
})();
</script>"""


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/__runner__":
            self.reply(RUNNER.encode(), "text/html; charset=utf-8")
        elif path == "/__checks__.js":
            self.reply(CHECKS.read_bytes(), "text/javascript; charset=utf-8")
        elif path.endswith(".html") and (PAGES / path.lstrip("/")).is_file():
            page = (PAGES / path.lstrip("/")).read_bytes()
            self.reply(page.replace(b"<head>", b"<head>" + RECORDER, 1), "text/html; charset=utf-8")
        else:
            super().do_GET()

    def reply(self, body, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def find_browser():
    names = ["chromium", "chromium-browser", "google-chrome", "google-chrome-stable"]
    candidates = [os.environ.get("BROWSER_BIN"), *map(shutil.which, names)]
    candidates.append("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return candidate
    sys.exit("FAIL: no Chromium or Chrome found; set BROWSER_BIN to its path")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(PAGES)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        dom = subprocess.run(
            [find_browser(), "--headless", "--no-sandbox", "--disable-gpu", f"--user-data-dir={profile}",
             "--virtual-time-budget=20000", "--dump-dom",
             f"http://127.0.0.1:{server.server_port}/__runner__"],
            capture_output=True, text=True, timeout=90,
        ).stdout
    found = re.search(r'<pre id="result">(.*?)\nEND</pre>', dom, re.S)
    if not found:
        sys.exit("FAIL: the browser returned no result")
    result = html.unescape(found[1])
    print(result)
    if "FAIL" in result or not result.strip():
        sys.exit(1)


main()
