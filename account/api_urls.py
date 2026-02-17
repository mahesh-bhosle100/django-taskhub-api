from django.urls import path

from .api_views import (
    EmailVerificationConfirmAPIView,
    EmailVerificationRequestAPIView,
    PasswordForgotAPIView,
    PasswordResetConfirmAPIView,
    RegisterAPIView,
)

urlpatterns = [
    path("register/", RegisterAPIView.as_view(), name="api_register"),
    path("email/verify/request/", EmailVerificationRequestAPIView.as_view(), name="api_email_verify_request"),
    path("email/verify/confirm/", EmailVerificationConfirmAPIView.as_view(), name="api_email_verify_confirm"),
    path("password/forgot/", PasswordForgotAPIView.as_view(), name="api_password_forgot"),
    path("password/reset/confirm/", PasswordResetConfirmAPIView.as_view(), name="api_password_reset_confirm"),
]
