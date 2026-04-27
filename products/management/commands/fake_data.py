from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Category, Product
import random


class Command(BaseCommand):
    help = 'Generates fake car and motorcycle product data'

    def handle(self, *args, **options):
        faker = Faker('en_US')

        categories = []
        vehicle_categories = ['Car Parts', 'Motorcycle Parts', 'Riding Gear', 'Car Accessories', 'Tools & Maintenance']
        for cat_name in vehicle_categories:
            slug = faker.slug()
            category, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'slug': slug}
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Category created: {cat_name}')

        product_names = [
            'Brembo High-Performance Brake Kit',
            'Akrapovic Exhaust System - Universal',
            'Alpinestars Full Leather Racing Suit',
            'Michelin Pilot Sport 5 Tires (Set of 4)',
            'Shoei X-Spirit III Racing Helmet',
            'K&N Performance Air Filter',
            'Oxford Heated Motorcycle Gloves',
            'Bosch Spark Plug Set (8-Pack)',
            'Castrol Edge 5W-40 Engine Oil (5L)',
            'Pirelli Angel GT II Rear Tire',
        ]
        for i, name in enumerate(product_names):
            product, created = Product.objects.get_or_create(
                name=name,
                defaults={
                    'description': faker.text(max_nb_chars=450),
                    'price': round(random.uniform(80, 4500), 2),
                    'stock': random.randint(0, 50),
                    'category': random.choice(categories),
                }
            )
            if created:
                self.stdout.write(f'Product {i+1} created: {name}')
