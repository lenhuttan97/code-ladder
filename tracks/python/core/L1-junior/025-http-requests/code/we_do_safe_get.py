import httpx

BASE_URL = "http://127.0.0.1:8025"


def describe_book(book_id):
    try:
        response = httpx.get(f"{BASE_URL}/books/{book_id}", timeout=0.5)
        response.raise_for_status()
    except httpx.HTTPStatusError as error:
        return f"Máy chủ báo lỗi {error.response.status_code}"
    except httpx.RequestError:
        return "Không kết nối được, thử lại sau"
    return response.json()["title"]


for book_id in ["1", "99", "slow"]:
    print(describe_book(book_id))
