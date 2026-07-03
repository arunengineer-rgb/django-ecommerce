from django.db import models


class Banner(models.Model):
    image = models.ImageField(upload_to="banner/")
    title = models.CharField(max_length=100)
    active = models.BooleanField(default=True)
