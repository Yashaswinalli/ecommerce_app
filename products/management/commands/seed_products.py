from django.core.management.base import BaseCommand
from products.models import Category, Product
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Seeds the database with initial products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        categories = ['Electronics', 'Clothing', 'Books', 'Home']
        for cat_name in categories:
            Category.objects.get_or_create(name=cat_name, slug=slugify(cat_name))

        category_objs = {c.name: c for c in Category.objects.all()}

        products = [
            {'name': 'Smartphone X', 'category': 'Electronics', 'price': 699.99, 'stock': 50, 'description': 'Latest smartphone with amazing features.'},
            {'name': 'Laptop Pro', 'category': 'Electronics', 'price': 1299.99, 'stock': 20, 'description': 'The best laptop for professionals.'},
            {'name': 'T-Shirt', 'category': 'Clothing', 'price': 19.99, 'stock': 100, 'description': 'Cotton t-shirt.'},
            {'name': 'Jeans', 'category': 'Clothing', 'price': 49.99, 'stock': 80, 'description': 'Comfortable jeans.'},
            {'name': 'Python for Begginers', 'category': 'Books', 'price': 29.99, 'stock': 30, 'description': 'Learn Python programming.'},
            {'name': 'Coffee Maker', 'category': 'Home', 'price': 89.99, 'stock': 15, 'description': 'Brew the best coffee.'},
        ]

        for p_data in products:
            category = category_objs[p_data['category']]
            Product.objects.get_or_create(
                name=p_data['name'],
                category=category,
                defaults={
                    'price': p_data['price'],
                    'stock': p_data['stock'],
                    'description': p_data['description'],
                    'slug': slugify(p_data['name'])
                }
            )

        self.stdout.write(self.style.SUCCESS('Successfully seeded products'))
