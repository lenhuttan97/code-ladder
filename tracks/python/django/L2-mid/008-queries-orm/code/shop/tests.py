from datetime import date

from django.test import TestCase

import sample
from shop.reports import best_categories, on_sale, price_bands, search


class ReportsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        sample.load()

    def test_on_sale_depends_on_the_day(self):
        self.assertEqual(on_sale(date(2025, 12, 31)).count(), 5)
        self.assertEqual(on_sale(date(2026, 1, 1)).count(), 4)

    def test_search_covers_the_category_name(self):
        self.assertEqual([p.name for p in search("bánh")], ["Bánh kem", "Bánh mì"])
        self.assertEqual(search("uống").count(), 3)

    def test_best_categories(self):
        self.assertEqual(best_categories(4_500), [("Đồ uống", 14_200), ("Bánh", 4_500)])
        self.assertEqual(best_categories(4_501), [("Đồ uống", 14_200)])

    def test_price_bands(self):
        self.assertEqual({name: band for name, band in price_bands().items() if "Bánh" in name},
                         {"Bánh mì": "rẻ", "Bánh kem": "cao"})
