from django.test import TestCase
from django.contrib.auth.models import User
from .models import Cart, CartItem
from products.models import Category, Product


class CartModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.cart = Cart.objects.create(user=self.user)
        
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

    def test_cart_creation(self):
        self.assertEqual(self.cart.user, self.user)

    def test_add_item_to_cart(self):
        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )
        self.assertEqual(self.cart.items.count(), 1)

    def test_get_total_items(self):
        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )
        self.assertEqual(self.cart.get_total_items(), 1)

    def test_get_total_price(self):
        CartItem.objects.create(
            cart=self.cart,
            product=self.product,
            quantity=2
        )
        total = self.cart.get_total_price()
        self.assertEqual(total, 59.98)
