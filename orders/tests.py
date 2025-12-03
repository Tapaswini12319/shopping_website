from django.test import TestCase
from django.contrib.auth.models import User
from .models import Order, OrderItem
from products.models import Category, Product


class OrderModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.category = Category.objects.create(name="Test Category")
        self.product = Product.objects.create(
            name="Test Product",
            description="Test",
            category=self.category,
            price=29.99,
            size="M",
            color="Black",
            stock=50
        )
        self.order = Order.objects.create(
            user=self.user,
            order_number="ORD-001",
            full_name="Test User",
            email="test@example.com",
            phone="+1234567890",
            address="123 Main St",
            city="Test City",
            postal_code="12345",
            country="USA",
            total_price=29.99
        )

    def test_order_creation(self):
        self.assertEqual(self.order.order_number, "ORD-001")
        self.assertEqual(self.order.user, self.user)

    def test_order_status(self):
        self.assertEqual(self.order.status, 'pending')

    def test_add_order_item(self):
        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=1,
            price=29.99
        )
        self.assertEqual(self.order.items.count(), 1)
