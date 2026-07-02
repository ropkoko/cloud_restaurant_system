from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    image = models.ImageField(
        upload_to="categories/",
        blank=True,
        null=True
    )

    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="menu_items"
    )

    name = models.CharField(max_length=200)

    description = models.TextField()

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    image = models.ImageField(upload_to="menu/")

    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
 


class Chef(models.Model):
    full_name = models.CharField(max_length=150)

    position = models.CharField(
        max_length=100,
        help_text="Example: Head Chef"
    )

    photo = models.ImageField(
        upload_to="chefs/"
    )

    biography = models.TextField()

    experience = models.PositiveIntegerField(
        help_text="Years of experience"
    )

    facebook = models.URLField(blank=True)

    instagram = models.URLField(blank=True)

    twitter = models.URLField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name


