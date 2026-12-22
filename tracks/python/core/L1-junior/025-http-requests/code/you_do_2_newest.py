import httpx

response = httpx.get("http://127.0.0.1:8025/books", timeout=2)
response.raise_for_status()
newest = max(response.json()["books"], key=lambda book: book["year"])
print(newest["title"])
