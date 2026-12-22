from django.db import models


class Event(models.Model):
    name = models.CharField("tên", max_length=80)
    starts_on = models.DateField("ngày bắt đầu")
    ends_on = models.DateField("ngày kết thúc")
    seats = models.PositiveIntegerField("số chỗ")
    is_featured = models.BooleanField("nổi bật", default=False)
