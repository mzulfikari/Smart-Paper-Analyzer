from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.papers.admin import PaperAdmin
from apps.papers.models import Paper


class AdminPanelTests(TestCase):
    def setUp(self):
        self.superuser = get_user_model().objects.create_superuser(
            username="admin-test",
            email="admin@example.com",
            password="secure-test-password",
        )
        self.client.force_login(self.superuser)

    def test_paper_model_is_registered(self):
        self.assertIn(Paper, admin.site._registry)
        self.assertIsInstance(admin.site._registry[Paper], PaperAdmin)

    def test_dashboard_renders_persian_branding_and_statistics(self):
        response = self.client.get(reverse("admin:index"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "داشبورد مدیریت")
        self.assertContains(response, "کل کاربران")
        self.assertContains(response, "Smart Paper Analyzer")

    def test_paper_changelist_is_accessible(self):
        response = self.client.get(reverse("admin:papers_paper_changelist"))

        self.assertEqual(response.status_code, 200)

    def test_user_changelist_is_accessible(self):
        response = self.client.get(reverse("admin:auth_user_changelist"))

        self.assertEqual(response.status_code, 200)
