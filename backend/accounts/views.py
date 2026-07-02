from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import ProfileUpdateForm
from .forms import UserRegistrationForm, UserLoginForm


def register(request):
    """
    Register a new user.
    """

    if request.user.is_authenticated:
        return redirect("profile")

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your account has been created successfully! Please log in."
            )

            return redirect("login")

        messages.error(
            request,
            "Please correct the errors below."
        )

    else:
        form = UserRegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form,
        },
    )


def login_view(request):
    """
    Log a user in.
    """

    if request.user.is_authenticated:
        return redirect("profile")

    if request.method == "POST":

        form = UserLoginForm(request, data=request.POST)

        if form.is_valid():

            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")

            user = authenticate(
                request,
                username=username,
                password=password,
            )

            if user is not None:
                login(request, user)

                messages.success(
                    request,
                    f"Welcome back, {user.first_name}!"
                )

                return redirect("profile")

        messages.error(
            request,
            "Invalid username or password."
        )

    else:
        form = UserLoginForm()

    return render(
        request,
        "accounts/login.html",
        {
            "form": form,
        },
    )


def logout_view(request):
    """
    Log a user out.
    """

    logout(request)

    messages.success(
        request,
        "You have logged out successfully."
    )

    return redirect("login")


@login_required
def profile(request):
    """
    Display the logged-in user's profile.
    """

    return render(
        request,
        "accounts/profile.html",
    )
    
@login_required
def edit_profile(request):

    if request.method == "POST":

        form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=request.user,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Your profile has been updated successfully."
            )

            return redirect("profile")

    else:

        form = ProfileUpdateForm(instance=request.user)

    return render(
        request,
        "accounts/edit_profile.html",
        {
            "form": form,
        },
    )
