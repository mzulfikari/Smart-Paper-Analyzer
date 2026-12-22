from django.contrib import admin
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.analysis.admin import AnalysisAdmin
from apps.analysis.models import Analysis


class AnalysisAdminTests(TestCase):
    def setUp(self):
        self.superuser = get_user_model().objects.create_superuser(
            username="admin-analysis",
            email="admin@example.com",
            password="secure-test-password",
        )
        self.client.force_login(self.superuser)

    def test_analysis_is_registered(self):
        self.assertIn(Analysis, admin.site._registry)
        self.assertIsInstance(admin.site._registry[Analysis], AnalysisAdmin)

    def test_analysis_changelist_is_accessible(self):
        response = self.client.get(reverse("admin:analysis_analysis_changelist"))
        self.assertEqual(response.status_code, 200)
