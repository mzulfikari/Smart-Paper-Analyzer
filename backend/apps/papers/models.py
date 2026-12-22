import uuid
from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


def paper_upload_path(instance, filename):
    """Store uploads under an opaque per-user and per-paper path."""
    suffix = Path(filename).suffix.lower()
    return f"papers/{instance.user_id}/{instance.pk}{suffix}"


class Paper(models.Model):
    class SourceType(models.TextChoices):
        PDF = "pdf", "فایل PDF"
        TEXT = "text", "متن"

    class Language(models.TextChoices):
        AUTO = "auto", "خودکار"
        PERSIAN = "fa", "فارسی"
        ENGLISH = "en", "انگلیسی"

    class Status(models.TextChoices):
        PENDING = "pending", "در انتظار پردازش"
        PROCESSING = "processing", "در حال پردازش"
        COMPLETED = "completed", "تکمیل‌شده"
        FAILED = "failed", "ناموفق"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="papers",
    )
    title = models.CharField(max_length=250, blank=True)
    source_type = models.CharField(max_length=10, choices=SourceType.choices)
    file = models.FileField(upload_to=paper_upload_path, blank=True)
    original_text = models.TextField(blank=True)
    extracted_text = models.TextField(blank=True)
    extracted_pages = models.JSONField(default=list, blank=True)
    language = models.CharField(
        max_length=5,
        choices=Language.choices,
        default=Language.AUTO,
    )
    status = models.CharField(
        max_length=12,
        choices=Status.choices,
        default=Status.PENDING,
    )
    page_count = models.PositiveIntegerField(null=True, blank=True)
    error_code = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at",)
        indexes = [  # noqa: RUF012
            models.Index(fields=("user", "-created_at"), name="paper_user_created_idx"),
            models.Index(fields=("status",), name="paper_status_idx"),
        ]

    def clean(self):
        super().clean()
        if self.source_type == self.SourceType.PDF:
            if not self.file:
                raise ValidationError({"file": "A PDF file is required."})
            if self.original_text:
                raise ValidationError(
                    {"original_text": "PDF papers cannot contain direct input text."}
                )
        elif self.source_type == self.SourceType.TEXT:
            if not self.original_text.strip():
                raise ValidationError(
                    {"original_text": "Text content is required for text papers."}
                )
            if self.file:
                raise ValidationError(
                    {"file": "Text papers cannot contain an uploaded file."}
                )

    def __str__(self):
        return self.title or f"Paper {self.pk}"
