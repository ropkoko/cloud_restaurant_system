from django.contrib import admin
from .models import Category, MenuItem, Chef


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "available")
    list_filter = ("category", "available")
    search_fields = ("name", "description")



@admin.register(Chef)
class ChefAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "position",
        "experience",
        "is_active",
    )

    list_filter = (
        "position",
        "is_active",
    )

    search_fields = (
        "full_name",
        "position",
    )
