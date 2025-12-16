from django.contrib import admin

from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "price",
        "carbon_footprint",
        "water_usage",
        "recyclability",
    )

