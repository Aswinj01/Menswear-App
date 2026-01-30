from django.shortcuts import render, redirect, get_object_or_404
from Products.models import Product, ProductVariation
from .models import Cart, CartItem


def _cart_id(request):
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart


def add_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Get or create cart (session-based)
    cart_id = _cart_id(request)
    cart, _ = Cart.objects.get_or_create(cart_id=cart_id)

    try:
        cart_item = CartItem.objects.get(
            product=product,
            cart=cart
        )
        cart_item.quantity += 1
        cart_item.save()

    except CartItem.DoesNotExist:
        CartItem.objects.create(
            product=product,
            cart=cart,
            quantity=1
        )

    return redirect('cart')

def cart(request):
    cart_items = []
    total = 0
    quantity = 0

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, is_active=True)

        for item in cart_items:
            total += item.product.offer_price * item.quantity
            quantity += item.quantity

    except Cart.DoesNotExist:
        pass

    tax = round((2 * total) / 100, 2)
    grand_total = total + tax

    context = {
        'cart_items': cart_items,
        'total': total,
        'tax': tax,
        'grand_total': grand_total,
    }

    return render(request, 'products/cart.html', context)


def remove_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    cart_item.delete()
    return redirect('cart')


def decrease_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect('cart')
