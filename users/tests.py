from django.contrib.auth import get_user_model
from django.test import TestCase


User = get_user_model()


class CustomUserTests(TestCase):
    def test_default_role_is_user(self):
        user = User.objects.create_user(username="roleuser", password="StrongPass@123")
        self.assertEqual(user.role, User.ROLE_USER)

    def test_admin_role_property(self):
        user = User.objects.create_user(username="adminrole", password="StrongPass@123", role=User.ROLE_ADMIN)
        self.assertTrue(user.is_admin_role)
