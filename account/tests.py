from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, override_settings
from django.urls import reverse
from rest_framework.test import APITestCase

from .forms import RegisterForm


User = get_user_model()


class AccountViewTests(SimpleTestCase):
    def test_register_page_loads(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)

    def test_login_page_loads(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)


class RegisterFormTests(SimpleTestCase):
    def test_register_form_uses_custom_user_model(self):
        self.assertIs(RegisterForm._meta.model, get_user_model())


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class AccountAPITests(APITestCase):
    def test_register_api_creates_user_and_returns_tokens(self):
        payload = {
            "username": "apiuser",
            "email": "api@example.com",
            "phone": "1234567890",
            "password": "StrongPass@123",
            "password2": "StrongPass@123",
        }
        response = self.client.post(reverse("api_register"), payload, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
        self.assertTrue(User.objects.filter(username="apiuser").exists())

    def test_password_forgot_returns_generic_success(self):
        User.objects.create_user(username="u1", email="u1@example.com", password="StrongPass@123")
        response = self.client.post(reverse("api_password_forgot"), {"email": "u1@example.com"}, format="json")
        self.assertEqual(response.status_code, 200)

    def test_email_verify_request_requires_auth(self):
        response = self.client.post(reverse("api_email_verify_request"), {}, format="json")
        self.assertEqual(response.status_code, 401)
