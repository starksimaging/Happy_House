from decimal import Decimal

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import MenuItem


def _get_cart(request):
    """Return the session cart, creating an empty one when needed."""
    return request.session.setdefault('cart', {})


def _build_cart_items(cart):
    """Convert session cart data into display-ready cart rows."""
    cart_items = []
    cart_total = Decimal('0.00')

    menu_items = MenuItem.objects.filter(id__in=cart.keys())

    for item in menu_items:
        quantity = int(cart[str(item.id)])
        line_total = item.price * quantity
        cart_total += line_total
        cart_items.append({
            'item': item,
            'quantity': quantity,
            'line_total': line_total,
        })

    return cart_items, cart_total


def home(request):
    """Show the Happy House landing page."""
    return render(request, 'restaurant/home.html')


def menu(request):
    """Show available menu items as Bootstrap cards."""
    menu_items = MenuItem.objects.filter(available=True)
    return render(request, 'restaurant/menu.html', {'menu_items': menu_items})


def cart(request):
    """Show the visitor's current session cart."""
    cart_items, cart_total = _build_cart_items(_get_cart(request))
    return render(request, 'restaurant/cart.html', {
        'cart_items': cart_items,
        'cart_total': cart_total,
    })


@require_POST
def add_to_cart(request, item_id):
    """Add one menu item to the session cart."""
    menu_item = get_object_or_404(MenuItem, id=item_id, available=True)
    cart = _get_cart(request)
    item_key = str(menu_item.id)
    cart[item_key] = int(cart.get(item_key, 0)) + 1
    request.session.modified = True
    messages.success(request, f'{menu_item.name} was added to your cart.')
    return redirect('restaurant:menu')


@require_POST
def update_cart(request, item_id):
    """Increase or decrease a cart item quantity."""
    menu_item = get_object_or_404(MenuItem, id=item_id)
    action = request.POST.get('action')
    cart = _get_cart(request)
    item_key = str(menu_item.id)

    if item_key not in cart:
        messages.info(request, f'{menu_item.name} is not in your cart.')
        return redirect('restaurant:cart')

    if action == 'increase':
        cart[item_key] = int(cart[item_key]) + 1
        messages.success(request, f'Added one more {menu_item.name}.')
    elif action == 'decrease':
        new_quantity = int(cart[item_key]) - 1
        if new_quantity > 0:
            cart[item_key] = new_quantity
            messages.success(request, f'Removed one {menu_item.name}.')
        else:
            del cart[item_key]
            messages.success(request, f'{menu_item.name} was removed from your cart.')
    else:
        messages.warning(request, 'Please choose a valid cart action.')

    request.session.modified = True
    return redirect('restaurant:cart')


@require_POST
def remove_from_cart(request, item_id):
    """Remove one item completely from the cart."""
    menu_item = get_object_or_404(MenuItem, id=item_id)
    cart = _get_cart(request)
    cart.pop(str(menu_item.id), None)
    request.session.modified = True
    messages.success(request, f'{menu_item.name} was removed from your cart.')
    return redirect('restaurant:cart')


@require_POST
def clear_cart(request):
    """Empty the visitor's session cart."""
    request.session['cart'] = {}
    messages.success(request, 'Your cart has been cleared.')
    return redirect('restaurant:cart')
