from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, CartItem

def product_list(request):
    # Fetch all products and items currently in the cart from the MySQL database
    products = Product.objects.all()
    cart_items = CartItem.objects.all()
    
    # Calculate the total price based on price * quantity
    cart_total = sum(item.product.price * item.quantity for item in cart_items)
    # Calculate total number of items
    cart_count = sum(item.quantity for item in cart_items)
    
    # Pack up all the data to send to the HTML template
    context = {
        'products': products,
        'cart_items': cart_items,
        'cart_total': cart_total,
        'cart_count': cart_count,
    }
    return render(request, 'products/product_list.html', context)

def add_to_cart(request, product_id):
    # Find the product or return an error if it doesn't exist
    product = get_object_or_404(Product, id=product_id)
    
    # Try to find this product in the cart. If it doesn't exist, create it (quantity defaults to 1)
    cart_item, created = CartItem.objects.get_or_create(product=product)
    
    # If it was already in the cart, just increase the quantity
    if not created:
        cart_item.quantity += 1
        cart_item.save()
        
    # Redirect back to the main page!
    return redirect('product_list')

def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    
    # Either reduce the quantity or delete it entirely if it falls to 0
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
        
    return redirect('product_list')

def cart_detail(request):
    cart_items = CartItem.objects.all()
    cart_total = sum(item.product.price * item.quantity for item in cart_items)
    cart_count = sum(item.quantity for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'cart_total': cart_total,
        'cart_count': cart_count,
    }
    return render(request, 'products/cart_detail.html', context)
