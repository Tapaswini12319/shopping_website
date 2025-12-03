# ClothStore - Django E-Commerce Application

A modern, full-featured clothing store e-commerce application built with Django, Bootstrap, and SQLite.

## Features

- **Product Catalog**: Browse clothing items with categories, sizes, and colors
- **Shopping Cart**: Add/remove items and manage quantities
- **User Authentication**: Register and login system
- **Checkout**: Complete order placement with shipping information
- **Order Management**: Track order history and view order details
- **Admin Panel**: Manage products, categories, and orders
- **Responsive Design**: Mobile-friendly Bootstrap interface

## Tech Stack

- **Backend**: Django 4.2
- **Database**: SQLite3
- **Frontend**: HTML, CSS, Bootstrap 5
- **JavaScript**: Vanilla JS with AJAX
- **Images**: Pillow (PIL)

## Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Database Migration

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 4. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

### 5. Access Admin Panel

- Admin: `http://localhost:8000/admin/`
- Login with the superuser credentials you created

## Project Structure

```
clothstore/
├── clothstore/          # Main project settings
│   ├── settings.py      # Django settings
│   ├── urls.py          # URL configuration
│   └── wsgi.py          # WSGI application
│
├── products/            # Products app
│   ├── models.py        # Product and Category models
│   ├── views.py         # Product views
│   ├── urls.py          # Product URLs
│   └── admin.py         # Product admin configuration
│
├── cart/                # Shopping cart app
│   ├── models.py        # Cart and CartItem models
│   ├── views.py         # Cart views
│   ├── urls.py          # Cart URLs
│   └── context_processors.py  # Cart counter
│
├── orders/              # Orders app
│   ├── models.py        # Order and OrderItem models
│   ├── views.py         # Order views (checkout, confirmation)
│   ├── urls.py          # Order URLs
│   └── admin.py         # Order admin configuration
│
├── users/               # User authentication app
│   ├── views.py         # Login, register, profile views
│   ├── urls.py          # User URLs
│   └── admin.py         # User admin configuration
│
├── templates/           # HTML templates
│   ├── base.html        # Base template with navbar & footer
│   ├── products/        # Product templates
│   ├── cart/            # Cart templates
│   ├── orders/          # Order templates
│   └── users/           # User templates
│
├── static/              # Static files (CSS, JS, images)
├── media/               # User-uploaded files
├── manage.py            # Django management script
└── requirements.txt     # Python dependencies
```

## API Endpoints

### Products
- `GET /` - Home page with products list
- `GET /product/<id>/` - Product detail page

### Cart
- `GET /cart/` - View shopping cart
- `POST /cart/add/<product_id>/` - Add item to cart
- `POST /cart/update/<item_id>/` - Update cart item quantity
- `POST /cart/remove/<item_id>/` - Remove item from cart
- `POST /cart/clear/` - Clear entire cart

### Orders
- `GET /orders/checkout/` - Checkout page (requires login)
- `POST /orders/checkout/` - Place order (requires login)
- `GET /orders/confirmation/<order_id>/` - Order confirmation page
- `GET /orders/history/` - View order history (requires login)
- `GET /orders/detail/<order_id>/` - View order details (requires login)

### Users
- `GET /user/register/` - Registration page
- `POST /user/register/` - Create new account
- `GET /user/login/` - Login page
- `POST /user/login/` - User login
- `GET /user/logout/` - User logout (requires login)
- `GET /user/profile/` - User profile (requires login)

## Adding Sample Products

### Method 1: Using Admin Panel

1. Go to `http://localhost:8000/admin/`
2. Login with superuser credentials
3. Click on "Categories" to create categories first
4. Click on "Products" to add products

### Method 2: Using Django Shell

```bash
python manage.py shell
```

```python
from products.models import Category, Product

# Create categories
men = Category.objects.create(name="Men", description="Men's clothing")
women = Category.objects.create(name="Women", description="Women's clothing")

# Create products
Product.objects.create(
    name="Classic T-Shirt",
    description="Comfortable cotton t-shirt",
    category=men,
    price=19.99,
    size="M",
    color="Black",
    stock=50
)

Product.objects.create(
    name="Denim Jeans",
    description="Classic blue denim jeans",
    category=men,
    price=49.99,
    size="L",
    color="Blue",
    stock=30
)
```

## Admin Operations

### Manage Products
- Add, edit, or delete products
- Set prices and discounts
- Manage inventory
- Upload product images

### Manage Orders
- View all orders
- Update order status (Pending, Processing, Shipped, Delivered, Cancelled)
- View order details and customer information

### Manage Users
- View registered users
- Manage user accounts

## Demo Credentials

Username: `demo`
Password: `demo123456`

## Customization

### Change Store Name
Edit `templates/base.html`:
```html
<a class="navbar-brand" href="{% url 'products:home' %}">
    <i class="fas fa-shopping-bag"></i>ClothStore
</a>
```

### Modify Colors
Edit `templates/base.html` CSS variables:
```css
:root {
    --primary: #e74c3c;      /* Primary color (red) */
    --secondary: #2c3e50;    /* Secondary color (dark blue) */
    --light: #ecf0f1;        /* Light color (light gray) */
}
```

### Add Categories
Add more clothing categories through the admin panel or Django shell.

## Security Notes

⚠️ **Important**: Before deploying to production:

1. Change `SECRET_KEY` in `clothstore/settings.py`
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS` with your domain
4. Use environment variables for sensitive data
5. Set up HTTPS/SSL
6. Use a production database (PostgreSQL)
7. Configure proper file storage (AWS S3)

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Errors
```bash
python manage.py migrate --run-syncdb
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please create an issue in the project repository.
