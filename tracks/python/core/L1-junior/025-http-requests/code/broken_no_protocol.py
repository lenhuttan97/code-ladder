import httpx

httpx.get("127.0.0.1:8025/books", timeout=2)
