import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import answers
import ollama


class Handler(BaseHTTPRequestHandler):
    """Ollama giả: đủ cho ba đường dẫn mà bài dùng."""

    def do_GET(self):
        self.send(200, [{"models": [{"name": "a:1"}]}])

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["content-length"])))
        if body["model"] == "missing":
            return self.send(404, [{"error": "model 'missing' not found"}])
        parts = [{"message": {"content": c}, "done": c == "!"} for c in ("Chào", "!")]
        self.send(200, parts if body.get("stream", True) else parts[:1])

    def send(self, status, lines):
        self.send_response(status)
        self.end_headers()
        self.wfile.write("".join(json.dumps(line) + "\n" for line in lines).encode())

    def log_message(self, *args):
        pass


class AnswersTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.real_url, ollama.URL = ollama.URL, f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        ollama.URL = cls.real_url
        cls.server.shutdown()
        cls.server.server_close()

    def test_models_and_running(self):
        self.assertEqual(ollama.installed_models(), ["a:1"])
        self.assertTrue(answers.is_running())

    def test_stream(self):
        self.assertEqual(answers.join_stream(ollama.chat_stream("a:1", [])), "Chào!")

    def test_missing_model_is_reported(self):
        with self.assertRaisesRegex(ollama.OllamaError, "404.*not found"):
            ollama.chat("missing", [])

    def test_pick_model(self):
        self.assertEqual(answers.pick_model(["b:1", "a:1"], ["a:1"]), "a:1")
        with self.assertRaises(ollama.OllamaError):
            answers.pick_model(["b:1"], ["a:1"])

    def test_was_truncated(self):
        self.assertTrue(answers.was_truncated({"done_reason": "length"}))
        self.assertFalse(answers.was_truncated({"done_reason": "stop"}))


if __name__ == "__main__":
    unittest.main()
