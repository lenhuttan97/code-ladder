import httpx

response = httpx.get("http://127.0.0.1:8025/books/99", timeout=2)
print(response.json()["title"])
