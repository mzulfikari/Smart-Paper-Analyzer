import uuid
from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _


def paper_upload_path(instance, filename):
    """Store uploads under an opaque per-user and per-paper path."""
    suffix = Path(filename).suffix.lower()
    return f"papers/{instance.user_id}/{instance.pk}{suffix}"


class Paper(models.Model):
    class SourceType(models.TextChoices):
        PDF = "pdf", _("فایل PDF")
        TEXT = "text", _("متن")

    class Language(models.TextChoices):
        AUTO = "auto", _("خودکار")
        PERSIAN = "fa", _("فارسی")
        ENGLISH = "en", _("انگلیسی")

    class Status(models.TextChoices):
        PENDING = "pending", _("در انتظار پردازش")
        PROCESSING = "processing", _("در حال پردازش")
        COMPLETED = "completed", _("تکمیل‌شده")
        FAILED = "failed", _("ناموفق")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="papers",
        verbose_name=_("کاربر"),
    )
    title = models.CharField(max_length=250, blank=True, verbose_name=_("عنوان"))
    source_type = models.CharField(max_length=10, choices=SourceType.choices, verbose_name=_("نوع ورودی"))
    file = models.FileField(upload_to=paper_upload_path, blank=True, verbose_name=_("فایل"))
    original_text = models.TextField(blank=True, verbose_name=_("متن ورودی"))
    extracted_text = models.TextField(blank=True, verbose_name=_("متن استخراج‌شده"))
    extracted_pages = models.JSONField(default=list, blank=True, verbose_name=_("متن صفحات"))
    language = models.CharField(
        max_length=5, choices=Language.choices, default=Language.AUTO,
        verbose_name=_("زبان مقاله"),
    )
    status = models.CharField(
        max_length=12, choices=Status.choices, default=Status.PENDING,
        verbose_name=_("وضعیت پردازش"),
    )
    page_count = models.PositiveIntegerField(null=True, blank=True, verbose_name=_("تعداد صفحات"))
    error_code = models.CharField(max_length=64, blank=True, verbose_name=_("کد خطا"))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("زمان ثبت"))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_("آخرین تغییر"))

    class Meta:
        verbose_name = _("مقاله")
        verbose_name_plural = _("مقالات")
        ordering = ("-created_at",)
        indexes = [  # noqa: RUF012
            models.Index(fields=("user", "-created_at"), name="paper_user_created_idx"),
            models.Index(fields=("status",), name="paper_status_idx"),
        ]

    def clean(self):
        super().clean()
        if self.source_type == self.SourceType.PDF:
            if not self.file:
                raise ValidationError({"file": _("بارگذاری فایل PDF الزامی است.")})
            if self.original_text:
                raise ValidationError(
                    {"original_text": _("مقاله PDF نباید متن ورودی مستقیم داشته باشد.")}
                )
        elif self.source_type == self.SourceType.TEXT:
            if not self.original_text.strip():
                raise ValidationError({"original_text": _("متن مقاله الزامی است.")})
            if self.file:
                raise ValidationError({"file": _("برای مقاله متنی نباید فایل بارگذاری شود.")})

    def __str__(self):
        return self.title or f"Paper {self.pk}"
