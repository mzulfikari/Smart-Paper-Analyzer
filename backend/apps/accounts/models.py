from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class EmailVerificationCode(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="email_verification_codes",
        verbose_name=_("کاربر"),
    )
    code_hash = models.CharField(max_length=128, verbose_name=_("هش کد"))
    expires_at = models.DateTimeField(verbose_name=_("زمان انقضا"))
    attempts = models.PositiveSmallIntegerField(default=0, verbose_name=_("تعداد تلاش"))
    consumed_at = models.DateTimeField(null=True, blank=True, verbose_name=_("زمان مصرف"))
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("زمان ایجاد"))

    class Meta:
        verbose_name = _("کد تأیید ایمیل")
        verbose_name_plural = _("کدهای تأیید ایمیل")
        ordering = ("-created_at",)
        indexes = [  # noqa: RUF012
            models.Index(fields=("user", "-created_at"), name="email_otp_user_created_idx"),
        ]

    @property
    def is_usable(self):
        return (
            self.consumed_at is None
            and self.expires_at > timezone.now()
            and self.attempts < settings.EMAIL_OTP_MAX_ATTEMPTS
        )

    def __str__(self):
        return f"{self.user.email} — {self.created_at:%Y-%m-%d %H:%M}"
