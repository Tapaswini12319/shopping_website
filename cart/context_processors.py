def cart_counter(request):
    if request.user.is_authenticated:
        try:
            cart = request.user.cart
            return {'cart_count': cart.items.count()}
        except:
            return {'cart_count': 0}
    return {'cart_count': 0}
