from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Product
from django.contrib.auth.models import User


class ProductAPITests(APITestCase):

    def setUp(self):
        # Crear superusuario para endpoints protegidos
        self.admin = User.objects.create_superuser(
            username="admin",
            password="admin123",
            email="admin@test.com"
        )
        self.client.login(username="admin", password="admin123")

        self.products_url = reverse("products_list")
        self.create_url = reverse("products_create")

    def test_create_product_success(self):
        """
        Crear un producto válido debe retornar 201
        y calcular correctamente el sustainability_score
        """
        data = {
            "name": "Test Eco Product",
            "category": "Test",
            "price": "2500.00",
            "carbon_footprint": 20,
            "water_usage": 30,
            "recyclability": 80
        }

        response = self.client.post(self.create_url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        product = Product.objects.first()
        self.assertIsNotNone(product)

        # (100-20 + 100-30 + 80) / 3 = 76.66
        self.assertAlmostEqual(product.sustainability_score, 76.66, places=1)

    def test_create_product_invalid_scores(self):
        """
        No debe permitir valores fuera de rango (0–100)
        """
        data = {
            "name": "Bad Product",
            "category": "Test",
            "price": "1000.00",
            "carbon_footprint": 150,  # inválido
            "water_usage": 30,
            "recyclability": 80
        }

        response = self.client.post(self.create_url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("carbon_footprint", str(response.data))

class ProductSubstitutionTests(APITestCase):

    def setUp(self):
        self.good_product = Product.objects.create(
            name="Shampoo Eco",
            category="Higiene",
            price="2000.00",
            carbon_footprint=20,
            water_usage=30,
            recyclability=80
        )

        self.bad_product = Product.objects.create(
            name="Shampoo Convencional",
            category="Higiene",
            price="1800.00",
            carbon_footprint=70,
            water_usage=60,
            recyclability=30
        )

        self.same_category_mid = Product.objects.create(
            name="Jabón Normal",
            category="Higiene",
            price="1500.00",
            carbon_footprint=40,
            water_usage=40,
            recyclability=60
        )

        self.other_category_product = Product.objects.create(
            name="Detergente Verde",
            category="Limpieza",
            price="3000.00",
            carbon_footprint=20,
            water_usage=25,
            recyclability=75
        )

    def test_substitutions_are_more_sustainable(self):
        """
        Las sustituciones deben tener mayor sustainability_score
        que el producto original
        """
        url = reverse("product_substitutions", args=[self.bad_product.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        substitutions = response.data["substitutions"]

        for sub in substitutions:
            self.assertGreater(
                sub["sustainability_score"],
                self.bad_product.sustainability_score
            )

    def test_no_substitutions_when_product_is_best(self):
        """
        Si el producto ya es el mejor, no debe devolver sustituciones
        """
        url = reverse("product_substitutions", args=[self.good_product.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["substitutions"], [])

    def test_substitutions_same_category_only(self):
        """
        Las sustituciones deben ser solo de la misma categoría
        """
        url = reverse("product_substitutions", args=[self.bad_product.id])
        response = self.client.get(url)

        categories = {
            p["category"] for p in response.data["substitutions"]
        }

        self.assertEqual(categories, {"Higiene"})

    def test_original_product_not_in_substitutions(self):
        """
        El producto original nunca debe aparecer como sustitución
        """
        url = reverse("product_substitutions", args=[self.bad_product.id])
        response = self.client.get(url)

        ids = {p["id"] for p in response.data["substitutions"]}
        self.assertNotIn(self.bad_product.id, ids)
