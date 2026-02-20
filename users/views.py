from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from .models import UserProfile
from store.models import Product, Category
from django.db.models import Q
from django.contrib.auth import logout
from django.shortcuts import redirect

def home(request):

    category_id = request.GET.get("category")
    query = request.GET.get("q")

    categories = Category.objects.all()

    products = Product.objects.all()

    # Category filter
    if category_id:
        products = products.filter(category_id=category_id)

    # Search filter
    if query:
        products = products.filter(
            Q(name__icontains=query)
        )

    return render(request, "home.html", {
        "categories": categories,
        "products": products,
        "selected_category": category_id,
        "query": query
    })
def popup_login(request):

    if request.method == "POST":

        email = request.POST.get("email")
        phone = request.POST.get("phone")

        if not email or not phone:
            return redirect("/")

        # Use email as username
        username = email.split("@")[0]

        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": email}
        )

        if created:

            user.set_password(phone)
            user.save()

            UserProfile.objects.create(
                user=user,
                phone=phone
            )

        login(request, user)

        return redirect("/")

    return redirect("/")


def user_logout(request):
    logout(request)
    return redirect("/")
