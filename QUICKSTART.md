# ClothStore - Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Database Setup

```bash
# Create database tables
python manage.py migrate

# Create admin user
python manage.py createsuperuser
```

## Step 3: Load Sample Data (Optional)

```bash
python manage.py load_sample_data
```

This will create:
- 4 product categories (Men, Women, Kids, Accessories)
- 10 sample products with prices and inventory

## Step 4: Create Demo User

If you want a demo user without using createsuperuser:

```bash
python manage.py shell
```

Then in the Python shell:

```python
from django.contrib.auth.models import User

# Create demo user
User.objects.create_user(
    username='demo',
    email='demo@example.com',
    password='demo123456'
)

print("Demo user created successfully!")
```

## Step 5: Run Server

```bash
python manage.py runserver
```

Access the application at `http://localhost:8000`

## Step 6: Access Admin Panel

- Go to `http://localhost:8000/admin/`
- Login with your superuser credentials
- Manage products, categories, and orders

## Quick Commands Reference

```bash
# Run tests
python manage.py test

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data
python manage.py load_sample_data

# Run development server
python manage.py runserver

# Open Django shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic
```

## Troubleshooting

### Migration Errors

If you get migration errors, try:

```bash
python manage.py makemigrations
python manage.py migrate
```

### Port Already in Use

If port 8000 is already in use:

```bash
python manage.py runserver 8001
```

### Database Locked

If you get database locked errors:

```bash
# Remove and recreate database
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Next Steps

1. **Add Products**: Use the admin panel to add more products and categories
2. **Customize Design**: Edit `templates/base.html` to change colors and styling
3. **Configure Email**: Set up email notifications for orders
4. **Deploy**: Follow production deployment guides for Django

## Default Routes

- **Home**: `http://localhost:8000/`
- **Shop**: `http://localhost:8000/`
- **Cart**: `http://localhost:8000/cart/`
- **Checkout**: `http://localhost:8000/orders/checkout/`
- **Orders**: `http://localhost:8000/orders/history/`
- **Login**: `http://localhost:8000/user/login/`
- **Register**: `http://localhost:8000/user/register/`
- **Admin**: `http://localhost:8000/admin/`

## Support

For detailed information, see README.md
