from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase

from apps.analysis.models import Analysis
from apps.analysis.services.orchestrator import AnalysisUnavailable
from apps.analysis.tasks import run_analysis_task
from apps.papers.models import Paper


class AnalysisTaskTests(TestCase):
    def test_unavailable_provider_marks_analysis_failed_without_fake_result(self):
        user = get_user_model().objects.create_user(
            username="task-user", password="safe-pass-123"
        )
        paper = Paper.objects.create(
            user=user,
            source_type=Paper.SourceType.TEXT,
            original_text="Scientific abstract content " * 5,
            extracted_text="Scientific abstract content " * 5,
            status=Paper.Status.COMPLETED,
        )
        analysis = Analysis.objects.create(paper=paper, requested_by=user)

        with patch(
            "apps.analysis.tasks.run_paper_analysis",
            side_effect=AnalysisUnavailable(),
        ):
            run_analysis_task(str(analysis.pk))

        analysis.refresh_from_db()
        self.assertEqual(analysis.status, Analysis.Status.FAILED)
        self.assertEqual(analysis.error_code, "provider_not_configured")
        self.assertIsNone(analysis.result)
