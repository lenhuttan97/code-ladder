import httpx

for path in ["/books/1", "/books/99", "/broken"]:
    print(httpx.get(f"http://127.0.0.1:8025{path}", timeout=2).status_code)
