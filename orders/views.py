from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import datetime
from .models import Order, OrderItem
from cart.models import Cart

@login_required
def checkout(request):
    try:
        cart = request.user.cart
    except:
        return redirect('products:home')
    
    if not cart.items.exists():
        return redirect('cart:view_cart')
    
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        postal_code = request.POST.get('postal_code')
        country = request.POST.get('country')
        
        order_number = f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}-{request.user.id}"
        
        order = Order.objects.create(
            user=request.user,
            order_number=order_number,
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            postal_code=postal_code,
            country=country,
            total_price=cart.get_total_price(),
        )
        
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.get_effective_price(),
            )
        
        cart.items.all().delete()
        
        return redirect('orders:order_confirmation', order_id=order.id)
    
    context = {
        'cart': cart,
        'total': cart.get_total_price(),
        'user': request.user,
    }
    
    return render(request, 'orders/checkout.html', context)


@login_required
def order_confirmation(request, order_id):
    order = Order.objects.get(pk=order_id, user=request.user)
    context = {
        'order': order,
    }
    return render(request, 'orders/order_confirmation.html', context)


@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    context = {
        'orders': orders,
    }
    return render(request, 'orders/order_history.html', context)


@login_required
def order_detail(request, order_id):
    order = Order.objects.get(pk=order_id, user=request.user)
    context = {
        'order': order,
    }
    return render(request, 'orders/order_detail.html', context)
