from django.conf import settings
from django.db import models
from django.urls import reverse


class Recipe(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="recipes")
    title = models.CharField(max_length=80)
    minutes = models.PositiveIntegerField()

    def get_absolute_url(self) -> str:
        return reverse("recipe-detail", args=[self.pk])
