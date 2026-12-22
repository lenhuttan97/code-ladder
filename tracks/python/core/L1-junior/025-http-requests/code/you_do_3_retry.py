import httpx


def get_with_retry(url, attempts):
    for attempt in range(1, attempts + 1):
        response = httpx.get(url, timeout=2)
        if response.status_code < 500:
            break
        print(f"Lần {attempt}: {response.status_code}")
    response.raise_for_status()
    return response.json()


print(get_with_retry("http://127.0.0.1:8025/flaky", 3)["status"])
