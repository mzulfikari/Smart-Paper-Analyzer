from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient


class AccountAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_registration_creates_user_with_hashed_password(self):
        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "new-researcher",
                "email": "researcher@example.com",
                "password": "Strong-Pass-2026!",
                "first_name": "Research",
                "last_name": "User",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        user = get_user_model().objects.get(username="new-researcher")
        self.assertTrue(user.check_password("Strong-Pass-2026!"))
        self.assertNotIn("password", response.data)

    def test_registration_rejects_duplicate_email_case_insensitively(self):
        get_user_model().objects.create_user(
            username="existing", email="person@example.com", password="Strong-Pass-2026!"
        )
        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "another",
                "email": "PERSON@example.com",
                "password": "Strong-Pass-2026!",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("email", response.data)

    def test_current_user_endpoint_requires_authentication(self):
        response = self.client.get("/api/auth/me/")
        self.assertEqual(response.status_code, 401)
