from django.conf import settings
from django.db import models


class Note(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notes")
    text = models.CharField(max_length=200)
    is_public = models.BooleanField(default=False)

    class Meta:
        permissions = [("publish_note", "Can publish any note")]
