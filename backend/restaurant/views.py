from django.shortcuts import render
from .models import Category, MenuItem


def home(request):
    categories = Category.objects.all()
    featured_meals = MenuItem.objects.filter(available=True)[:8]

    context = {
        "categories": categories,
        "featured_meals": featured_meals,
    }

    return render(request, "restaurant/home.html", context)
