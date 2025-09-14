from django.conf import settings
from django.db import models


class Product(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    descriptions = models.TextField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="products"
    )

    class Meta:
        db_table = "product"

    def __str__(self):
        return self.title
