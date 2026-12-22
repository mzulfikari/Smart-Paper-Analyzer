import re

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

User = get_user_model()


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class AccountAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        mail.outbox.clear()

    def register(self, username="new-researcher", email="researcher@example.com"):
        return self.client.post(
            "/api/auth/register/",
            {
                "username": username,
                "email": email,
                "password": "Strong-Pass-2026!",
                "first_name": "Research",
                "last_name": "User",
            },
            format="json",
        )

    def get_code(self):
        self.assertEqual(len(mail.outbox), 1)
        match = re.search(r"(?<!\d)(\d{6})(?!\d)", mail.outbox[-1].body)
        self.assertIsNotNone(match)
        return match.group(1)

    def test_registration_creates_inactive_user_and_sends_otp(self):
        response = self.register()
        self.assertEqual(response.status_code, 201)
        user = User.objects.get(username="new-researcher")
        self.assertTrue(user.check_password("Strong-Pass-2026!"))
        self.assertFalse(user.is_active)
        self.assertNotIn("password", response.data)
        self.assertTrue(response.data["verification_required"])
        self.assertEqual(len(mail.outbox), 1)
        self.assertNotEqual(user.email_verification_codes.first().code_hash, self.get_code())

    def test_email_verification_activates_user_and_allows_login_with_email(self):
        self.register()
        code = self.get_code()
        response = self.client.post(
            "/api/auth/verify-email/",
            {"email": "researcher@example.com", "code": code},
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        user = User.objects.get(username="new-researcher")
        self.assertTrue(user.is_active)

        login = self.client.post(
            "/api/auth/token/",
            {"username": "researcher@example.com", "password": "Strong-Pass-2026!"},
            format="json",
        )
        self.assertEqual(login.status_code, 200)
        self.assertIn("access", login.data)
        self.assertIn("refresh", login.data)

    def test_unverified_user_cannot_obtain_jwt(self):
        self.register()
        response = self.client.post(
            "/api/auth/token/",
            {"username": "new-researcher", "password": "Strong-Pass-2026!"},
            format="json",
        )
        self.assertEqual(response.status_code, 401)

    def test_invalid_otp_is_rejected(self):
        self.register()
        actual_code = self.get_code()
        wrong_code = "000000" if actual_code != "000000" else "000001"
        response = self.client.post(
            "/api/auth/verify-email/",
            {"email": "researcher@example.com", "code": wrong_code},
            format="json",
        )
        self.assertEqual(response.status_code, 400)

    def test_registration_rejects_duplicate_email_case_insensitively(self):
        User.objects.create_user(
            username="existing", email="person@example.com", password="Strong-Pass-2026!"
        )
        response = self.register(username="another", email="PERSON@example.com")
        self.assertEqual(response.status_code, 400)
        self.assertIn("email", response.data)

    def test_current_user_endpoint_requires_authentication(self):
        response = self.client.get("/api/auth/me/")
        self.assertEqual(response.status_code, 401)

    def test_logout_blacklists_refresh_token(self):
        self.register()
        self.client.post(
            "/api/auth/verify-email/",
            {"email": "researcher@example.com", "code": self.get_code()},
            format="json",
        )
        tokens = self.client.post(
            "/api/auth/token/",
            {"username": "new-researcher", "password": "Strong-Pass-2026!"},
            format="json",
        ).data
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {tokens['access']}")
        logout = self.client.post(
            "/api/auth/logout/", {"refresh": tokens["refresh"]}, format="json"
        )
        self.assertEqual(logout.status_code, 205)
        refresh = self.client.post(
            "/api/auth/token/refresh/", {"refresh": tokens["refresh"]}, format="json"
        )
        self.assertEqual(refresh.status_code, 401)
