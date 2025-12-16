from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    carbon_footprint = models.PositiveIntegerField()
    water_usage = models.PositiveIntegerField()
    recyclability = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)


    @property
    def sustainability_score(self):
        return (
            (100 - self.carbon_footprint)
            + (100 - self.water_usage)
            + self.recyclability
        ) / 3

    def __str__(self):
        return self.name
