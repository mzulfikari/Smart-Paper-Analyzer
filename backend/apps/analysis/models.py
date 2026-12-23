import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class Analysis(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", _("در انتظار")
        PROCESSING = "processing", _("در حال پردازش")
        COMPLETED = "completed", _("تکمیل‌شده")
        FAILED = "failed", _("ناموفق")

    class Scope(models.TextChoices):
        FULL_PAPER = "full_paper", _("متن کامل مقاله")
        ABSTRACT_ONLY = "abstract_only", _("فقط چکیده")

    class DetailLevel(models.TextChoices):
        CONCISE = "concise", _("خلاصه")
        BALANCED = "balanced", _("متعادل")
        DETAILED = "detailed", _("با جزئیات")

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    paper = models.ForeignKey(
        "papers.Paper",
        on_delete=models.CASCADE,
        related_name="analyses",
        verbose_name=_("مقاله"),
    )
    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="paper_analyses",
        verbose_name=_("درخواست‌کننده"),
    )
    status = models.CharField(
        max_length=12, choices=Status.choices, default=Status.PENDING,
        verbose_name=_("وضعیت"),
    )
    scope = models.CharField(
        max_length=16, choices=Scope.choices, default=Scope.FULL_PAPER,
        verbose_name=_("دامنه تحلیل"),
    )
    detail_level = models.CharField(
        max_length=10, choices=DetailLevel.choices, default=DetailLevel.BALANCED,
        verbose_name=_("سطح جزئیات"),
    )
    result = models.JSONField(null=True, blank=True, verbose_name=_("نتیجه ساختاریافته"))
    provider = models.CharField(max_length=40, default="gemini", verbose_name=_("ارائه‌دهنده"))
    prompt_version = models.CharField(max_length=32, default="v2", verbose_name=_("نسخه پرامپت"))
    input_characters = models.PositiveIntegerField(default=0, verbose_name=_("تعداد نویسه ورودی"))
    error_code = models.CharField(max_length=64, blank=True, verbose_name=_("کد خطا"))
    started_at = models.DateTimeField(null=True, blank=True, verbose_name=_("زمان شروع"))
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name=_("زمان پایان"))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("زمان ثبت"))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_("آخرین تغییر"))

    class Meta:
        verbose_name = _("تحلیل مقاله")
        verbose_name_plural = _("تحلیل‌های مقالات")
        ordering = ("-created_at",)
        indexes = [  # noqa: RUF012
            models.Index(fields=("requested_by", "-created_at"), name="analysis_user_created_idx"),
            models.Index(fields=("status",), name="analysis_status_idx"),
        ]

    def mark_failed(self, error_code):
        self.status = self.Status.FAILED
        self.error_code = error_code
        self.completed_at = timezone.now()
        self.save(update_fields=("status", "error_code", "completed_at", "updated_at"))

    def __str__(self):
        return f"{self.paper} — {self.get_status_display()}"
