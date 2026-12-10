from django.db import models


class Category(models.TextChoices):
    DIAGNOSTIC = "Diagnostic"
    SURVEILLANCE = "Surveillance"
    SOINS = "Soins"


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(
        max_length=30,
        choices=Category.choices
    )
    price = models.DecimalField(
        max_digits=7,
        decimal_places=2
    )
    stock = models.PositiveIntegerField(default=0)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
from django.db import models

# Create your models here.
