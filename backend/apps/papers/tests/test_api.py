from io import BytesIO
from unittest.mock import patch

import fitz
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from rest_framework.test import APIClient

from apps.papers.models import Paper


def make_pdf():
    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 72), "A scientific paper with selectable text.")
    payload = document.tobytes()
    document.close()
    return SimpleUploadedFile(
        "research-paper.pdf",
        BytesIO(payload).getvalue(),
        content_type="application/pdf",
    )


class PaperAPITests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.owner = user_model.objects.create_user(
            username="paper-owner",
            password="test-password-123",
        )
        self.other_user = user_model.objects.create_user(
            username="other-owner",
            password="test-password-123",
        )
        self.client = APIClient()
        self.client.force_authenticate(self.owner)

    def test_create_text_paper_returns_completed_resource(self):
        response = self.client.post(
            "/api/papers/",
            {
                "title": "A scientific paper",
                "language": "en",
                "text": "This is a sufficiently long scientific paper text. " * 3,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["source_type"], Paper.SourceType.TEXT)
        self.assertEqual(response.data["status"], Paper.Status.COMPLETED)
        self.assertTrue(
            Paper.objects.filter(user=self.owner, extracted_text__startswith="This is").exists()
        )

    def test_create_pdf_paper_queues_extraction(self):
        with (
            patch("apps.papers.views.process_pdf_paper.delay") as mocked_delay,
            self.captureOnCommitCallbacks(execute=True),
        ):
            response = self.client.post(
                    "/api/papers/",
                    {"file": make_pdf(), "language": "en"},
                    format="multipart",
                )

        self.assertEqual(response.status_code, 202)
        self.assertEqual(response.data["source_type"], Paper.SourceType.PDF)
        self.assertEqual(response.data["status"], Paper.Status.PENDING)
        mocked_delay.assert_called_once_with(response.data["id"])

    def test_rejects_text_shorter_than_minimum(self):
        response = self.client.post(
            "/api/papers/",
            {"text": "Too short"},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("text", response.data)

    def test_rejects_file_without_pdf_signature(self):
        invalid_file = SimpleUploadedFile(
            "not-a-pdf.pdf",
            b"not a PDF document",
            content_type="application/pdf",
        )
        response = self.client.post(
            "/api/papers/",
            {"file": invalid_file},
            format="multipart",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("file", response.data)

    def test_list_only_returns_current_users_papers(self):
        Paper.objects.create(
            user=self.owner,
            source_type=Paper.SourceType.TEXT,
            original_text="Owner paper text " * 10,
            extracted_text="Owner paper text " * 10,
            status=Paper.Status.COMPLETED,
        )
        Paper.objects.create(
            user=self.other_user,
            source_type=Paper.SourceType.TEXT,
            original_text="Private paper text " * 10,
            extracted_text="Private paper text " * 10,
            status=Paper.Status.COMPLETED,
        )

        response = self.client.get("/api/papers/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

    def test_other_user_cannot_retrieve_paper(self):
        paper = Paper.objects.create(
            user=self.other_user,
            source_type=Paper.SourceType.TEXT,
            original_text="Private paper text " * 10,
            extracted_text="Private paper text " * 10,
            status=Paper.Status.COMPLETED,
        )

        response = self.client.get(f"/api/papers/{paper.pk}/")

        self.assertEqual(response.status_code, 404)

    def test_content_endpoint_returns_page_data(self):
        paper = Paper.objects.create(
            user=self.owner,
            source_type=Paper.SourceType.TEXT,
            original_text="Scientific content " * 10,
            extracted_text="Scientific content " * 10,
            status=Paper.Status.COMPLETED,
        )

        response = self.client.get(f"/api/papers/{paper.pk}/content/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["paper_id"], str(paper.pk))
        self.assertEqual(response.data["pages"], [])

    def test_content_endpoint_returns_conflict_while_pending(self):
        paper = Paper.objects.create(
            user=self.owner,
            source_type=Paper.SourceType.PDF,
            file=make_pdf(),
            status=Paper.Status.PENDING,
        )

        response = self.client.get(f"/api/papers/{paper.pk}/content/")

        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.data["status"], Paper.Status.PENDING)

    def test_api_requires_authentication(self):
        self.client.force_authenticate(user=None)

        response = self.client.get("/api/papers/")

        self.assertEqual(response.status_code, 401)
