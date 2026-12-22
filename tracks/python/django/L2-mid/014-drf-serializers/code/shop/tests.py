from django.test import TestCase

from shop.models import Category, Product
from shop.serializers import CategoryWithProductsSerializer, ProductSerializer


class SerializerTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.drink = Category.objects.create(name="Đồ uống")
        cls.tea = Product.objects.create(category=cls.drink, name="Trà", price=30, cost=9)

    def test_cost_stays_inside(self):
        self.assertEqual(set(ProductSerializer(self.tea).data),
                         {"id", "name", "category", "price", "sale_price", "final_price", "reviews"})

    def test_sale_price_rule_covers_every_kind_of_update(self):
        cases = [({"sale_price": 29}, True), ({"sale_price": 30}, False), ({"sale_price": None}, True)]
        for data, expected in cases:
            with self.subTest(data):
                self.assertIs(ProductSerializer(self.tea, data=data, partial=True).is_valid(), expected)
        self.tea.sale_price = 25
        self.assertFalse(ProductSerializer(self.tea, data={"price": 25}, partial=True).is_valid())

    def test_duplicate_name(self):
        serializer = ProductSerializer(data={"name": "Trà", "category": "Đồ uống", "price": 1})
        self.assertFalse(serializer.is_valid())
        self.assertEqual(serializer.errors["name"][0].code, "unique")

    def test_nested_create_is_all_or_nothing(self):
        serializer = CategoryWithProductsSerializer(data={"name": "Bánh", "products": [
            {"name": "Bánh mì", "price": 20}, {"name": "Bánh mì", "price": 25}]})
        serializer.is_valid(raise_exception=True)
        with self.assertRaises(Exception):
            serializer.save()
        self.assertFalse(Category.objects.filter(name="Bánh").exists())

    def test_nested_errors_point_at_the_item(self):
        serializer = CategoryWithProductsSerializer(data={"name": "Bánh", "products": [{"name": "A", "price": 1}, {"name": "B"}]})
        self.assertFalse(serializer.is_valid())
        errors = serializer.errors["products"]
        self.assertEqual(list(errors), [1])
        self.assertEqual(errors[1]["price"][0].code, "required")
