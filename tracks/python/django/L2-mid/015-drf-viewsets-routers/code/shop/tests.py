from django.urls import reverse
from rest_framework.test import APITestCase

from shop.models import Category, Product


class ProductApiTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.drink = Category.objects.create(name="Đồ uống")
        cls.products = [Product.objects.create(category=cls.drink, name=f"P{n}", price=10 * n) for n in range(1, 6)]
        for product in cls.products:
            for stars in (3, 5):
                product.reviews.create(stars=stars)

    def test_list_uses_two_queries(self):
        with self.assertNumQueries(2):
            data = self.client.get(reverse("product-list")).json()
        self.assertEqual((data["count"], len(data["results"])), (5, 2))
        self.assertEqual(data["results"][0]["average_stars"], 4)
        self.assertNotIn("reviews", data["results"][0])

    def test_detail_uses_two_queries(self):
        with self.assertNumQueries(2):
            data = self.client.get(reverse("product-detail", args=[self.products[0].pk])).json()
        self.assertEqual(len(data["reviews"]), 2)

    def test_unknown_ordering_is_ignored(self):
        names = [item["name"] for item in self.client.get("/api/products/?ordering=cost").json()["results"]]
        self.assertEqual(names, ["P1", "P2"])

    def test_review(self):
        url = reverse("product-review", args=[self.products[0].pk])
        self.assertEqual(self.client.post(url, {"stars": 6}).status_code, 400)
        self.assertEqual(self.client.post(url, {"stars": 1}).status_code, 201)
        self.assertEqual(self.client.post("/api/products/999/review/", {"stars": 1}).status_code, 404)
        self.assertEqual(self.products[0].reviews.count(), 3)

    def test_category_with_products_cannot_be_deleted(self):
        url = reverse("category-detail", args=[self.drink.pk])
        self.assertEqual(self.client.delete(url).status_code, 409)
        Product.objects.all().delete()
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_cheapest(self):
        self.assertEqual([p["name"] for p in self.client.get(reverse("product-cheapest")).json()], ["P1", "P2", "P3"])
