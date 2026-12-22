from datetime import date

from django.test import SimpleTestCase

from orders.services import discount_percent


class DiscountTest(SimpleTestCase):
    def test_table(self):
        monday, tuesday = date(2026, 3, 2), date(2026, 3, 3)
        for total, day, expected in ((99, tuesday, 0), (100, tuesday, 10), (1, monday, 20), (100, monday, 20)):
            with self.subTest(total=total, day=day):
                self.assertEqual(discount_percent(total, day), expected)
