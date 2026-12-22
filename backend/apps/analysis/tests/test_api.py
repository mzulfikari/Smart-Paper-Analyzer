from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from apps.analysis.models import Analysis
from apps.papers.models import Paper


class AnalysisAPITests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.owner = user_model.objects.create_user(username="analysis-owner", password="safe-pass-123")
        self.other = user_model.objects.create_user(username="analysis-other", password="safe-pass-123")
        self.paper = Paper.objects.create(
            user=self.owner,
            source_type=Paper.SourceType.TEXT,
            original_text="A long scientific abstract with enough content. " * 4,
            extracted_text="A long scientific abstract with enough content. " * 4,
            status=Paper.Status.COMPLETED,
        )
        self.client = APIClient()
        self.client.force_authenticate(self.owner)

    def test_analysis_is_not_faked_when_provider_is_unconfigured(self):
        response = self.client.post(f"/api/papers/{self.paper.pk}/analyses/", {}, format="json")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.data["code"], "analysis_provider_unavailable")
        self.assertEqual(Analysis.objects.count(), 0)

    def test_analysis_history_is_scoped_to_current_user(self):
        Analysis.objects.create(
            paper=self.paper,
            requested_by=self.owner,
            scope=Analysis.Scope.ABSTRACT_ONLY,
        )
        other_paper = Paper.objects.create(
            user=self.other,
            source_type=Paper.SourceType.TEXT,
            original_text="Private abstract content " * 5,
            extracted_text="Private abstract content " * 5,
            status=Paper.Status.COMPLETED,
        )
        Analysis.objects.create(paper=other_paper, requested_by=self.other)

        response = self.client.get("/api/analyses/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

    def test_analysis_detail_is_private_to_requesting_user(self):
        analysis = Analysis.objects.create(
            paper=self.paper,
            requested_by=self.owner,
            scope=Analysis.Scope.ABSTRACT_ONLY,
        )
        self.client.force_authenticate(self.other)
        response = self.client.get(f"/api/analyses/{analysis.pk}/")
        self.assertEqual(response.status_code, 404)

    def test_analysis_requires_authentication(self):
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/analyses/")
        self.assertEqual(response.status_code, 401)
