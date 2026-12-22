from django.db import models
from django.db.models import F


class OutOfStock(Exception):
    pass


class Product(models.Model):
    name = models.CharField(max_length=80)
    price = models.PositiveIntegerField()
    stock = models.PositiveIntegerField()


class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    email = models.EmailField()
    total = models.PositiveIntegerField()


def take_stock(product: Product, quantity: int) -> None:
    updated = Product.objects.filter(pk=product.pk, stock__gte=quantity).update(stock=F("stock") - quantity)
    if not updated:
        raise OutOfStock(product.name)
