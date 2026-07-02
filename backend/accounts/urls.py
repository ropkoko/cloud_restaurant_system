from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    # Authentication
    path(
        "register/",
        views.register,
        name="register",
    ),

    path(
        "login/",
        views.login_view,
        name="login",
    ),

    path(
        "logout/",
        views.logout_view,
        name="logout",
    ),

    # Forgot Password
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="accounts/password_reset.html"
        ),
        name="password_reset",
    ),

    # Email Sent
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="accounts/password_reset_done.html"
        ),
        name="password_reset_done",
    ),

    # Reset Link
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="accounts/password_reset_confirm.html"
        ),
        name="password_reset_confirm",
    ),

    # Password Changed
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="accounts/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),
    #change password

    path(
            "change-password/",
            auth_views.PasswordChangeView.as_view(
                template_name="accounts/change_password.html"
                ),
            name="password_change",
            ),
    path(
            "change-password/done/",
            auth_views.PasswordChangeDoneView.as_view(
                template_name="accounts/change_password_done.html"
                ),
            name="password_change_done",
            ),
    path(
            "profile/",
            views.profile,
            name="profile",
            ),
    path(
    "profile/edit/",
    views.edit_profile,
    name="edit_profile",
    ),
]
