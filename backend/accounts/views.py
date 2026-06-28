from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserRegistrationForm


def register(request):
    """
    Handles user registration.
    """

    if request.method == "POST":

        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your account has been created successfully! Please log in."
            )

            return redirect("login")

        else:
            messages.error(
                request,
                "Please correct the errors below."
            )

    else:
        form = UserRegistrationForm()

    context = {
        "form": form
    }

    return render(
        request,
        "accounts/register.html",
        context
    )
