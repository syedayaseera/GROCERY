from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib import messages
from .models import Product, Category, Banner,Cart
# ================= HOME =================
def home(request):

    category_id = request.GET.get("category")
    query = request.GET.get("q")
    sort = request.GET.get("sort")

    categories = Category.objects.all()
    banners = Banner.objects.filter(active=True)

    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)

    if query:
        products = products.filter(name__icontains=query)

    if sort == "low":
        products = products.order_by("price")

    elif sort == "high":
        products = products.order_by("-price")

    return render(request, "home.html", {
        "categories": categories,
        "banners": banners,
        "products": products,
        "selected_category": category_id,
        "query": query,
        "sort": sort
    })
# ================= ADD TO CART =================

@login_required(login_url="/users/login/")
def add_to_cart(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    # Notification
    messages.success(request, "Item added to cart")

    return redirect("/")


# ================= VIEW CART =================

@login_required(login_url="/users/login/")
def cart(request):

    cart_items = Cart.objects.filter(user=request.user)

    total = 0
    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total": total
    })


# ================= REMOVE FROM CART =================

@login_required(login_url="/users/login/")
def remove_from_cart(request, item_id):

    item = get_object_or_404(Cart, id=item_id, user=request.user)

    item.delete()

    # Notification
    messages.warning(request, "Item removed from cart")

    return redirect("/cart/")
