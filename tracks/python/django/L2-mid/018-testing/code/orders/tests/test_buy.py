from datetime import date
from unittest.mock import patch

from django.core import mail
from django.test import TestCase, TransactionTestCase
from django.urls import reverse

from orders.models import Order, Product

FORM = {"quantity": 2, "email": "lan@example.com", "city": "Huế"}


class BuyTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.tea = Product.objects.create(name="Trà", price=60, stock=5)
        cls.url = reverse("buy", args=[cls.tea.pk])

    def setUp(self):
        self.shipping = self.enterContext(patch("orders.services.fetch_shipping_fee", return_value=15))
        self.enterContext(patch("orders.services.timezone.localdate", return_value=date(2026, 3, 3)))

    def test_success(self):
        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(self.url, FORM)
        self.assertEqual((response.status_code, response.json()["total"]), (201, 120 - 12 + 15))
        self.tea.refresh_from_db()
        self.assertEqual(self.tea.stock, 3)
        self.shipping.assert_called_once_with("Huế")
        self.assertEqual([(m.to, m.body) for m in mail.outbox], [(["lan@example.com"], "Tổng: 123")])

    def test_out_of_stock_changes_nothing(self):
        self.assertEqual(self.client.post(self.url, FORM | {"quantity": 6}).status_code, 409)
        self.assertUntouched()

    def test_shipping_failure_returns_the_stock(self):
        self.shipping.side_effect = ConnectionError
        with self.assertRaises(ConnectionError), self.captureOnCommitCallbacks(execute=True):
            self.client.post(self.url, FORM)
        self.assertUntouched()

    def test_bad_input(self):
        for change in ({"quantity": 0}, {"email": "x"}, {"city": ""}):
            with self.subTest(change):
                response = self.client.post(self.url, FORM | change)
                self.assertEqual((response.status_code, list(response.json()["errors"])), (422, list(change)))
        self.assertUntouched()

    def test_other_methods_and_unknown_products(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(self.client.post(reverse("buy", args=[999]), FORM).status_code, 404)

    def assertUntouched(self):
        self.tea.refresh_from_db()
        self.assertEqual((self.tea.stock, Order.objects.count(), mail.outbox), (5, 0, []))


class RealCommitTest(TransactionTestCase):
    @patch("orders.services.fetch_shipping_fee", return_value=0)
    def test_mail_is_sent_after_a_real_commit(self, shipping):
        tea = Product.objects.create(name="Trà", price=1, stock=5)
        self.client.post(reverse("buy", args=[tea.pk]), FORM)
        self.assertEqual(len(mail.outbox), 1)
