import django.conf
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = [  # noqa: RUF012
        migrations.swappable_dependency(django.conf.settings.AUTH_USER_MODEL),
    ]
    operations = [  # noqa: RUF012
        migrations.CreateModel(
            name="EmailVerificationCode",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("code_hash", models.CharField(max_length=128, verbose_name="هش کد")),
                ("expires_at", models.DateTimeField(verbose_name="زمان انقضا")),
                ("attempts", models.PositiveSmallIntegerField(default=0, verbose_name="تعداد تلاش")),
                ("consumed_at", models.DateTimeField(blank=True, null=True, verbose_name="زمان مصرف")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="زمان ایجاد")),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="email_verification_codes", to=django.conf.settings.AUTH_USER_MODEL, verbose_name="کاربر")),
            ],
            options={
                "verbose_name": "کد تأیید ایمیل",
                "verbose_name_plural": "کدهای تأیید ایمیل",
                "ordering": ("-created_at",),
                "indexes": [models.Index(fields=["user", "-created_at"], name="email_otp_user_created_idx")],
            },
        ),
    ]  # noqa: RUF012
