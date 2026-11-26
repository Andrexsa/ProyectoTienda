from decimal import Decimal

from django.core.management.base import BaseCommand

from core.models import Product, Store, User


PRODUCTS = [
    ("Tomate chonto", "Frutas y verduras", "Tomate fresco de cosecha local.", "4500"),
    ("Papa criolla", "Frutas y verduras", "Papa criolla seleccionada, ideal para sopas y guisos.", "5200"),
    ("Aguacate hass", "Frutas y verduras", "Aguacates maduros y cremosos de productores cercanos.", "3800"),
    ("Fresa campesina", "Frutas y verduras", "Fresas frescas de temporada, bandeja de 500 g.", "7500"),
    ("Huevos campesinos x 12", "Lácteos y huevos", "Cubeta de doce huevos frescos de granja.", "12000"),
    ("Queso campesino", "Lácteos y huevos", "Queso fresco artesanal, porción de 500 g.", "14000"),
    ("Arepas de maíz x 5", "Panadería", "Arepas tradicionales listas para asar.", "7000"),
    ("Pan artesanal", "Panadería", "Pan del día horneado en el barrio.", "6000"),
    ("Miel pura", "Despensa", "Miel local sin mezclas, frasco de 250 g.", "16000"),
    ("Café molido local", "Despensa", "Café de origen colombiano, bolsa de 340 g.", "22000"),
    ("Lechuga crespa", "Frutas y verduras", "Lechuga fresca cosechada esta semana.", "3000"),
    ("Mermelada de mora", "Despensa", "Mermelada artesanal preparada con fruta local.", "11000"),
]


class Command(BaseCommand):
    help = "Crea un comercio y productos de ejemplo para presentar MercadoLocal."

    def handle(self, *args, **options):
        merchant, created = User.objects.get_or_create(
            username="comerciante_demo",
            defaults={
                "email": "demo@mercadolocal.local",
                "first_name": "Comerciante",
                "last_name": "Demo",
                "role": User.Role.MERCHANT,
                "interests": "Frutas y verduras, Despensa",
            },
        )
        if created:
            merchant.set_unusable_password()
            merchant.save(update_fields=["password"])
        elif merchant.role != User.Role.MERCHANT:
            merchant.role = User.Role.MERCHANT
            merchant.save(update_fields=["role"])

        store, _ = Store.objects.get_or_create(
            owner=merchant,
            defaults={
                "name": "Mercado de Andrés",
                "description": "Productos frescos y artesanales de comerciantes locales.",
                "neighborhood": "Chapinero",
                "active": True,
            },
        )

        for name, category, description, price in PRODUCTS:
            Product.objects.update_or_create(
                store=store,
                name=name,
                defaults={
                    "category": category,
                    "description": description,
                    "price": Decimal(price),
                    "available": True,
                },
            )

        self.stdout.write(self.style.SUCCESS(
            f"Datos de demostración listos: comercio '{store.name}' y {len(PRODUCTS)} productos."
        ))
