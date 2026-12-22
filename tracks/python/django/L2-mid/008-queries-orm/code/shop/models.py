from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self) -> str:
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    name = models.CharField(max_length=80)
    price = models.PositiveIntegerField()
    sold = models.PositiveIntegerField(default=0)
    discontinued_on = models.DateField(null=True, blank=True)

    def __str__(self) -> str:
        return self.name
