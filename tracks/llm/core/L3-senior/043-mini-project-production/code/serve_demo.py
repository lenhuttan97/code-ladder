"""Chạy dịch vụ thật bằng uvicorn, gọi qua HTTP. Mô hình là server giả."""
import socket
import threading
import time

import httpx
import uvicorn

from factory import build
from fake_claude import FakeClaude, message, text, tool_use

script = [message(tool_use("request_cancel", {"order_id": "DH-1"})),
          message(text("Bạn bấm xác nhận để hủy đơn DH-1 nhé."))]

with FakeClaude(script) as fake, socket.socket() as sock:
    app, _ = build(fake.base_url)
    sock.bind(("127.0.0.1", 0))
    server = uvicorn.Server(uvicorn.Config(app, log_level="critical"))
    thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]})
    thread.start()
    while not server.started:
        time.sleep(0.01)
    try:
        with httpx.Client(base_url=f"http://127.0.0.1:{sock.getsockname()[1]}") as http:
            me = {"x-api-key": "demo-key-code-ladder"}
            print("health:", http.get("/health").json())
            print("không khóa:", http.post("/chat", json={"question": "a"}).status_code)
            reply = http.post("/chat", headers=me, json={"question": "Hủy đơn DH-1"}).json()
            print("chat:", reply["answer"])
            action = reply["confirm_action"]
            other = {"x-api-key": "demo-key-b"}
            print("khách B xác nhận:", http.post(f"/confirm/{action}", headers=other).status_code)
            print("chủ đơn xác nhận:", http.post(f"/confirm/{action}", headers=me).json())
            print("bấm lần hai:", http.post(f"/confirm/{action}", headers=me).status_code)
            metrics = http.get("/metrics", headers={"x-api-key": "demo-key-operator"}).json()
            print("metrics:", metrics["requests"], metrics["outcomes"])
    finally:
        server.should_exit = True
        thread.join()
