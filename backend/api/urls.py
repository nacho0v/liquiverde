from django.urls import path
from .views import health, products_list, products_create, optimize_list, product_substitutions

urlpatterns = [
    path('health/', health, name="health"),
    path('products/', products_list, name="products_list"),
    path('products/create/', products_create, name="products_create"),
    path('optimize/', optimize_list, name="optimize_list"),
    path('substitutions/<int:product_id>/', product_substitutions, name="product_substitutions"
    ),
]

