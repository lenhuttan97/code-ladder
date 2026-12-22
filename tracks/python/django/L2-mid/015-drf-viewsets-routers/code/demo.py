import setup_demo  # noqa: F401
from rest_framework.test import APIClient

from shop.models import Category

for name in ("Đồ uống", "Bánh"):
    Category.objects.create(name=name)
client = APIClient()

for name, price in (("Trà", 30), ("Cà phê", 35), ("Sữa", 25)):
    print(client.post("/api/products/", {"name": name, "price": price, "category": "Đồ uống"}).status_code, end=" ")
print()
client.post("/api/products/1/review/", {"stars": 4})
client.post("/api/products/1/review/", {"stars": 5})

page = client.get("/api/products/").json()
print(page["count"], page["next"], page["results"][0])
print([p["name"] for p in client.get("/api/products/?ordering=-price").json()["results"]])
print([p["name"] for p in client.get("/api/products/?search=phê").json()["results"]])
print(client.get("/api/products/1/").json()["reviews"])
print(client.patch("/api/products/1/", {"price": 28}).json()["price"], client.delete("/api/products/2/").status_code)
print(client.delete("/api/categories/1/").json(), client.put("/api/categories/1/", {}).status_code)
