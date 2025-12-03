from django.core.management.base import BaseCommand
from products.models import Category, Product


class Command(BaseCommand):
    help = 'Load sample product data'

    def handle(self, *args, **options):
        categories_data = [
            {'name': 'Men', 'description': 'Men\'s Clothing'},
            {'name': 'Women', 'description': 'Women\'s Clothing'},
            {'name': 'Kids', 'description': 'Kids\' Clothing'},
            {'name': 'Accessories', 'description': 'Fashion Accessories'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created category: {category.name}')
                )

        products_data = [
            {
                'name': 'Classic Cotton T-Shirt',
                'description': 'Comfortable and durable 100% cotton t-shirt perfect for everyday wear',
                'category': 'Men',
                'price': 24.99,
                'discount_price': 19.99,
                'size': 'M',
                'color': 'Black',
                'stock': 100
            },
            {
                'name': 'Slim Fit Denim Jeans',
                'description': 'Classic blue denim jeans with a modern slim fit design',
                'category': 'Men',
                'price': 64.99,
                'discount_price': 49.99,
                'size': 'L',
                'color': 'Blue',
                'stock': 75
            },
            {
                'name': 'Casual Polo Shirt',
                'description': 'Breathable polo shirt ideal for casual outings',
                'category': 'Men',
                'price': 39.99,
                'discount_price': None,
                'size': 'M',
                'color': 'White',
                'stock': 50
            },
            {
                'name': 'Summer Dress',
                'description': 'Light and breathable summer dress perfect for warm weather',
                'category': 'Women',
                'price': 49.99,
                'discount_price': 34.99,
                'size': 'M',
                'color': 'Pink',
                'stock': 60
            },
            {
                'name': 'High-Waist Jeans',
                'description': 'Trendy high-waist jeans with a flattering fit',
                'category': 'Women',
                'price': 59.99,
                'discount_price': 44.99,
                'size': 'M',
                'color': 'Blue',
                'stock': 80
            },
            {
                'name': 'Floral Blouse',
                'description': 'Elegant floral pattern blouse for casual or business wear',
                'category': 'Women',
                'price': 44.99,
                'discount_price': None,
                'size': 'S',
                'color': 'White',
                'stock': 45
            },
            {
                'name': 'Kids Graphic T-Shirt',
                'description': 'Fun graphic t-shirt for kids with colorful designs',
                'category': 'Kids',
                'price': 19.99,
                'discount_price': 14.99,
                'size': 'M',
                'color': 'Blue',
                'stock': 120
            },
            {
                'name': 'Kids Shorts',
                'description': 'Comfortable and durable shorts for active kids',
                'category': 'Kids',
                'price': 24.99,
                'discount_price': None,
                'size': 'M',
                'color': 'Gray',
                'stock': 90
            },
            {
                'name': 'Leather Belt',
                'description': 'Premium quality genuine leather belt',
                'category': 'Accessories',
                'price': 34.99,
                'discount_price': 24.99,
                'size': 'L',
                'color': 'Black',
                'stock': 70
            },
            {
                'name': 'Fashion Scarves',
                'description': 'Versatile scarves in multiple colors and patterns',
                'category': 'Accessories',
                'price': 19.99,
                'discount_price': None,
                'size': 'S',
                'color': 'Navy',
                'stock': 150
            },
        ]

        for prod_data in products_data:
            category = Category.objects.get(name=prod_data.pop('category'))
            
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                category=category,
                size=prod_data['size'],
                color=prod_data['color'],
                defaults=prod_data
            )
            
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created product: {product.name}')
                )

        self.stdout.write(
            self.style.SUCCESS('Successfully loaded sample data!')
        )
