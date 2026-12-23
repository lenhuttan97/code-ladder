"""Server giả thêm ba đường dẫn Message Batches. Batch xong ở lần hỏi thứ hai."""
import json
import re

from fake_claude import FakeClaude, _Handler, error

CUSTOM_ID = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")


class BatchHandler(_Handler):
    def do_POST(self):
        if self.path.split("?")[0] != "/v1/messages/batches":
            return super().do_POST()
        requests = json.loads(self.rfile.read(int(self.headers["content-length"])))["requests"]
        if not all(CUSTOM_ID.match(r["custom_id"]) for r in requests):
            return self.send_api_error(error(400, "custom_id: String should match pattern"))
        self.server.batch = {"requests": requests, "polls": 0}
        self.send_json(200, self.batch_object())

    def do_GET(self):
        path = self.path.split("?")[0]
        batch = self.server.batch
        if path.endswith("/results"):
            lines = [json.dumps(self.result(r)) for r in reversed(batch["requests"])]  # thứ tự không được bảo đảm
            data = "\n".join(lines).encode()
            self.send_response(200)
            self.send_header("content-type", "application/x-jsonl")
            self.send_header("content-length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            batch["polls"] += 1
            self.send_json(200, self.batch_object())

    def batch_object(self):
        batch = self.server.batch
        done = batch["polls"] >= 2
        count = len(batch["requests"])
        return {"id": "msgbatch_fake", "type": "message_batch",
                "processing_status": "ended" if done else "in_progress",
                "request_counts": {"processing": 0 if done else count, "succeeded": count - 1 if done else 0,
                                   "errored": 1 if done else 0, "canceled": 0, "expired": 0},
                "created_at": "2026-12-23T00:00:00Z", "expires_at": "2026-12-24T00:00:00Z",
                "ended_at": None, "cancel_initiated_at": None, "archived_at": None,
                "results_url": self.server.fake.base_url + "/v1/messages/batches/msgbatch_fake/results"
                if done else None}

    def result(self, request):
        """Theo kịch bản: request có câu hỏi rỗng thì errored."""
        content = request["params"]["messages"][0]["content"]
        if not content:
            return {"custom_id": request["custom_id"], "result": {"type": "errored", "error": {
                "type": "error", "error": {"type": "invalid_request_error", "message": "empty content"}}}}
        return {"custom_id": request["custom_id"], "result": {"type": "succeeded", "message": {
            "id": "msg_fake", "type": "message", "role": "assistant", "model": request["params"]["model"],
            "content": [{"type": "text", "text": "nhãn: shipping"}], "stop_reason": "end_turn",
            "stop_sequence": None, "usage": {"input_tokens": 1000, "output_tokens": 100}}}}


class FakeBatches(FakeClaude):
    def __enter__(self):
        super().__enter__()
        self.server.RequestHandlerClass = BatchHandler
        return self
