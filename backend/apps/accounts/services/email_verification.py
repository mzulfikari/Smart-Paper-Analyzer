import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.hashers import check_password, make_password
from django.core.mail import send_mail
from django.utils import timezone

from apps.accounts.models import EmailVerificationCode


class VerificationRateLimited(Exception):
    pass


def issue_email_verification_code(user):
    now = timezone.now()
    previous = EmailVerificationCode.objects.filter(
        user=user, consumed_at__isnull=True
    ).order_by("-created_at").first()
    if previous and now - previous.created_at < timedelta(
        seconds=settings.EMAIL_OTP_RESEND_SECONDS
    ):
        raise VerificationRateLimited

    EmailVerificationCode.objects.filter(
        user=user, consumed_at__isnull=True
    ).update(consumed_at=now)

    code = f"{secrets.randbelow(1_000_000):06d}"
    EmailVerificationCode.objects.create(
        user=user,
        code_hash=make_password(code),
        expires_at=now + timedelta(minutes=settings.EMAIL_OTP_TTL_MINUTES),
    )
    send_mail(
        subject="کد تأیید حساب Smart Paper Analyzer",
        message=(
            f"کد تأیید ایمیل شما: {code}\n\n"
            f"این کد تا {settings.EMAIL_OTP_TTL_MINUTES} دقیقه معتبر است. "
            "اگر شما درخواست نداده‌اید، این پیام را نادیده بگیرید."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )


def verify_email_code(user, code):
    verification = EmailVerificationCode.objects.filter(
        user=user, consumed_at__isnull=True
    ).order_by("-created_at").first()
    if verification is None or not verification.is_usable:
        return False

    if not check_password(code, verification.code_hash):
        verification.attempts += 1
        verification.save(update_fields=("attempts",))
        return False

    verification.consumed_at = timezone.now()
    verification.save(update_fields=("consumed_at",))
    user.is_active = True
    user.save(update_fields=("is_active",))
    return True
