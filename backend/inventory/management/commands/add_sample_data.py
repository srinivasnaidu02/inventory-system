from django.core.management.base import BaseCommand
from inventory.models import Category, Product

class Command(BaseCommand):
    help = 'Add sample data'

    def handle(self, *args, **kwargs):

        # DELETE OLD DATA
        Product.objects.all().delete()
        Category.objects.all().delete()

        # CREATE CATEGORIES
        electronics = Category.objects.create(
            name='Electronics',
            description='Electronic devices and gadgets'
        )
        clothing = Category.objects.create(
            name='Clothing',
            description='Clothes and accessories'
        )
        food = Category.objects.create(
            name='Food & Beverages',
            description='Food and drink items'
        )
        furniture = Category.objects.create(
            name='Furniture',
            description='Home and office furniture'
        )
        sports = Category.objects.create(
            name='Sports',
            description='Sports and fitness equipment'
        )

        # CREATE PRODUCTS
        products = [
            # ELECTRONICS
            {'name': 'iPhone 15 Pro', 'category': electronics, 'price': 999.99, 'quantity': 50, 'minimum_stock': 10, 'description': 'Apple iPhone 15 Pro 256GB'},
            {'name': 'Samsung Galaxy S24', 'category': electronics, 'price': 849.99, 'quantity': 35, 'minimum_stock': 10, 'description': 'Samsung Galaxy S24 128GB'},
            {'name': 'MacBook Pro M3', 'category': electronics, 'price': 1299.99, 'quantity': 25, 'minimum_stock': 5, 'description': 'Apple MacBook Pro M3 14 inch'},
            {'name': 'Dell XPS 15', 'category': electronics, 'price': 1199.99, 'quantity': 20, 'minimum_stock': 5, 'description': 'Dell XPS 15 Laptop'},
            {'name': 'Samsung 4K TV 55', 'category': electronics, 'price': 599.99, 'quantity': 8, 'minimum_stock': 10, 'description': 'Samsung 55 inch 4K Smart TV'},
            {'name': 'Sony Headphones', 'category': electronics, 'price': 349.99, 'quantity': 45, 'minimum_stock': 15, 'description': 'Sony WH-1000XM5 Wireless'},
            {'name': 'iPad Air', 'category': electronics, 'price': 749.99, 'quantity': 30, 'minimum_stock': 10, 'description': 'Apple iPad Air 256GB'},
            {'name': 'AirPods Pro', 'category': electronics, 'price': 249.99, 'quantity': 60, 'minimum_stock': 20, 'description': 'Apple AirPods Pro 2nd Gen'},

            # CLOTHING
            {'name': 'Nike Air Max', 'category': clothing, 'price': 129.99, 'quantity': 100, 'minimum_stock': 20, 'description': 'Nike Air Max 270'},
            {'name': 'Adidas Hoodie', 'category': clothing, 'price': 79.99, 'quantity': 75, 'minimum_stock': 20, 'description': 'Adidas Classic Hoodie'},
            {'name': 'Levi Jeans 501', 'category': clothing, 'price': 69.99, 'quantity': 90, 'minimum_stock': 25, 'description': "Levi's 501 Original Jeans"},
            {'name': 'Ralph Lauren Polo', 'category': clothing, 'price': 89.99, 'quantity': 60, 'minimum_stock': 15, 'description': 'Ralph Lauren Classic Polo'},
            {'name': 'Under Armour Shirt', 'category': clothing, 'price': 39.99, 'quantity': 5, 'minimum_stock': 20, 'description': 'Under Armour Training Shirt'},

            # FOOD
            {'name': 'Whey Protein 2kg', 'category': food, 'price': 49.99, 'quantity': 40, 'minimum_stock': 15, 'description': 'Gold Standard Whey Protein'},
            {'name': 'Coca Cola 24 Pack', 'category': food, 'price': 18.99, 'quantity': 7, 'minimum_stock': 50, 'description': 'Coca Cola 330ml 24 Pack'},
            {'name': 'Nescafe Coffee 500g', 'category': food, 'price': 12.99, 'quantity': 55, 'minimum_stock': 20, 'description': 'Nescafe Classic Coffee'},
            {'name': 'Pringles Variety', 'category': food, 'price': 8.99, 'quantity': 80, 'minimum_stock': 30, 'description': 'Pringles 6 Flavor Variety Pack'},
            {'name': 'Red Bull 24 Pack', 'category': food, 'price': 34.99, 'quantity': 4, 'minimum_stock': 30, 'description': 'Red Bull Energy Drink 24 Pack'},

            # FURNITURE
            {'name': 'Office Chair Pro', 'category': furniture, 'price': 299.99, 'quantity': 15, 'minimum_stock': 5, 'description': 'Ergonomic Office Chair'},
            {'name': 'Standing Desk', 'category': furniture, 'price': 499.99, 'quantity': 10, 'minimum_stock': 5, 'description': 'Electric Standing Desk 160cm'},
            {'name': 'Bookshelf 5 Tier', 'category': furniture, 'price': 149.99, 'quantity': 3, 'minimum_stock': 5, 'description': '5 Tier Wooden Bookshelf'},
            {'name': 'Sofa 3 Seater', 'category': furniture, 'price': 899.99, 'quantity': 8, 'minimum_stock': 3, 'description': 'Modern 3 Seater Sofa'},

            # SPORTS
            {'name': 'Yoga Mat Premium', 'category': sports, 'price': 39.99, 'quantity': 50, 'minimum_stock': 15, 'description': 'Non-slip Premium Yoga Mat'},
            {'name': 'Dumbbell Set 20kg', 'category': sports, 'price': 89.99, 'quantity': 25, 'minimum_stock': 10, 'description': 'Adjustable Dumbbell Set'},
            {'name': 'Treadmill Pro', 'category': sports, 'price': 1199.99, 'quantity': 6, 'minimum_stock': 3, 'description': 'Professional Treadmill'},
            {'name': 'Basketball Wilson', 'category': sports, 'price': 29.99, 'quantity': 40, 'minimum_stock': 15, 'description': 'Wilson NBA Basketball'},
            {'name': 'Tennis Racket', 'category': sports, 'price': 79.99, 'quantity': 2, 'minimum_stock': 10, 'description': 'Wilson Tennis Racket Pro'},
        ]

        for item in products:
            Product.objects.create(**item)
            self.stdout.write(f"Added: {item['name']}")

        self.stdout.write('===========================')
        self.stdout.write(f'Total Categories: {Category.objects.count()}')
        self.stdout.write(f'Total Products: {Product.objects.count()}')
        self.stdout.write('Sample data added successfully!')