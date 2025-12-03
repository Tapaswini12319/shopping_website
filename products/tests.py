from django.test import TestCase
from django.urls import reverse
from .models import Category, Product


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Test Category",
            description="Test Description"
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Test Category")
        self.assertTrue(isinstance(self.category, Category))


class ProductModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Test Category")
        self.product = Product.objects.create(
            name="Test Product",
            description="Test Description",
            category=self.category,
            price=29.99,
            discount_price=19.99,
            size="M",
            color="Black",
            stock=50
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Test Product")
        self.assertEqual(self.product.price, 29.99)

    def test_get_discount_percentage(self):
        discount = self.product.get_discount_percentage()
        self.assertGreater(discount, 0)

    def test_get_effective_price(self):
        effective_price = self.product.get_effective_price()
        self.assertEqual(effective_price, 19.99)


class ProductViewsTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Test Category")
        self.product = Product.objects.create(
            name="Test Product",
            description="Test Description",
            category=self.category,
            price=29.99,
            size="M",
            color="Black",
            stock=50
        )

    def test_home_page_status(self):
        response = self.client.get(reverse('products:home'))
        self.assertEqual(response.status_code, 200)

    def test_product_detail_page(self):
        response = self.client.get(
            reverse('products:product_detail', args=[self.product.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)
