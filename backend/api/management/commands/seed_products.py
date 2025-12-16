from django.core.management.base import BaseCommand
from api.models import Product


class Command(BaseCommand):
    help = "Carga productos de prueba para Liquiverde (20+ productos)"

    def handle(self, *args, **kwargs):
        Product.objects.all().delete()

        products = [
            # ------------------
            # BEBIDAS
            # ------------------
            {
                "name": "Botella Plástica",
                "category": "Bebidas",
                "price": "1000.00",
                "carbon_footprint": 70,
                "water_usage": 50,
                "recyclability": 30,
            },
            {
                "name": "Botella Vidrio",
                "category": "Bebidas",
                "price": "1500.00",
                "carbon_footprint": 30,
                "water_usage": 40,
                "recyclability": 90,
            },
            {
                "name": "Botella Aluminio",
                "category": "Bebidas",
                "price": "3500.00",
                "carbon_footprint": 25,
                "water_usage": 30,
                "recyclability": 95,
            },
            {
                "name": "Botella Tetra Pak",
                "category": "Bebidas",
                "price": "1200.00",
                "carbon_footprint": 50,
                "water_usage": 45,
                "recyclability": 60,
            },
            {
                "name": "Botella Retornable",
                "category": "Bebidas",
                "price": "1800.00",
                "carbon_footprint": 20,
                "water_usage": 25,
                "recyclability": 85,
            },

            # ------------------
            # HIGIENE
            # ------------------
            {
                "name": "Shampoo Convencional",
                "category": "Higiene",
                "price": "1800.00",
                "carbon_footprint": 65,
                "water_usage": 60,
                "recyclability": 40,
            },
            {
                "name": "Shampoo Eco",
                "category": "Higiene",
                "price": "2000.00",
                "carbon_footprint": 20,
                "water_usage": 30,
                "recyclability": 80,
            },
            {
                "name": "Shampoo Sólido",
                "category": "Higiene",
                "price": "2500.00",
                "carbon_footprint": 15,
                "water_usage": 20,
                "recyclability": 95,
            },
            {
                "name": "Jabón Industrial",
                "category": "Higiene",
                "price": "900.00",
                "carbon_footprint": 60,
                "water_usage": 55,
                "recyclability": 35,
            },
            {
                "name": "Jabón Artesanal",
                "category": "Higiene",
                "price": "1300.00",
                "carbon_footprint": 25,
                "water_usage": 30,
                "recyclability": 85,
            },

            # ------------------
            # LIMPIEZA
            # ------------------
            {
                "name": "Detergente Tradicional",
                "category": "Limpieza",
                "price": "4500.00",
                "carbon_footprint": 60,
                "water_usage": 50,
                "recyclability": 40,
            },
            {
                "name": "Detergente Verde",
                "category": "Limpieza",
                "price": "5000.00",
                "carbon_footprint": 40,
                "water_usage": 30,
                "recyclability": 70,
            },
            {
                "name": "Detergente Concentrado",
                "category": "Limpieza",
                "price": "5500.00",
                "carbon_footprint": 30,
                "water_usage": 25,
                "recyclability": 80,
            },
            {
                "name": "Limpiador Multiuso Químico",
                "category": "Limpieza",
                "price": "3200.00",
                "carbon_footprint": 65,
                "water_usage": 60,
                "recyclability": 30,
            },
            {
                "name": "Limpiador Ecológico",
                "category": "Limpieza",
                "price": "3800.00",
                "carbon_footprint": 20,
                "water_usage": 25,
                "recyclability": 90,
            },

            # ------------------
            # ALIMENTOS
            # ------------------
            {
                "name": "Snack Industrial",
                "category": "Alimentos",
                "price": "1200.00",
                "carbon_footprint": 70,
                "water_usage": 65,
                "recyclability": 20,
            },
            {
                "name": "Snack Orgánico",
                "category": "Alimentos",
                "price": "2000.00",
                "carbon_footprint": 35,
                "water_usage": 40,
                "recyclability": 70,
            },
            {
                "name": "Alimento Congelado",
                "category": "Alimentos",
                "price": "3000.00",
                "carbon_footprint": 55,
                "water_usage": 50,
                "recyclability": 45,
            },
            {
                "name": "Alimento Fresco Local",
                "category": "Alimentos",
                "price": "2800.00",
                "carbon_footprint": 15,
                "water_usage": 20,
                "recyclability": 85,
            },
            {
                "name": "Producto a Granel",
                "category": "Alimentos",
                "price": "2500.00",
                "carbon_footprint": 10,
                "water_usage": 15,
                "recyclability": 95,
            },
        ]

        Product.objects.bulk_create(
            [Product(**p) for p in products]
        )

        self.stdout.write(
            self.style.SUCCESS(f"✔ {len(products)} productos cargados correctamente")
        )
