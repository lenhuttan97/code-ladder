import httpx

BASE_URL = "http://127.0.0.1:8025"


def search_books(author):
    response = httpx.get(f"{BASE_URL}/books", params={"author": author}, timeout=2)
    response.raise_for_status()
    return response.json()["books"]


books = search_books("Lan")
print("Số sách:", len(books))
for book in books:
    print(f"- {book['title']} ({book['year']})")
