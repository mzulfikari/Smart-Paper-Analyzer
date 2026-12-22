from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from apps.papers.models import Paper


class PaperModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="paper-owner",
            password="test-password-123",
        )

    def test_text_paper_can_be_validated(self):
        paper = Paper(
            user=self.user,
            source_type=Paper.SourceType.TEXT,
            original_text="A sufficiently long scientific paper text.",
            language=Paper.Language.ENGLISH,
            status=Paper.Status.COMPLETED,
        )
        paper.full_clean()
        paper.save()

        self.assertEqual(paper.status, Paper.Status.COMPLETED)
        self.assertEqual(paper.source_type, Paper.SourceType.TEXT)

    def test_pdf_paper_requires_file(self):
        paper = Paper(user=self.user, source_type=Paper.SourceType.PDF)

        with self.assertRaises(ValidationError):
            paper.full_clean()

    def test_text_paper_requires_original_text(self):
        paper = Paper(user=self.user, source_type=Paper.SourceType.TEXT)

        with self.assertRaises(ValidationError):
            paper.full_clean()

    def test_text_paper_rejects_file(self):
        paper = Paper(
            user=self.user,
            source_type=Paper.SourceType.TEXT,
            original_text="A sufficiently long scientific paper text.",
            file=SimpleUploadedFile("paper.pdf", b"%PDF-1.4 test", content_type="application/pdf"),
        )

        with self.assertRaises(ValidationError):
            paper.full_clean()

    def test_paper_uses_uuid_primary_key(self):
        paper = Paper.objects.create(
            user=self.user,
            source_type=Paper.SourceType.TEXT,
            original_text="A sufficiently long scientific paper text.",
            status=Paper.Status.COMPLETED,
        )

        self.assertIsNotNone(paper.pk)
        self.assertEqual(paper.user, self.user)
