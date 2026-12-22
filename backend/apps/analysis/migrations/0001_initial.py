import uuid

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [  # noqa: RUF012
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("papers", "0001_initial"),
    ]

    operations = [  # noqa: RUF012
        migrations.CreateModel(
            name="Analysis",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("status", models.CharField(choices=[("pending", "در انتظار"), ("processing", "در حال پردازش"), ("completed", "تکمیل‌شده"), ("failed", "ناموفق")], default="pending", max_length=12, verbose_name="وضعیت")),
                ("scope", models.CharField(choices=[("full_paper", "متن کامل مقاله"), ("abstract_only", "فقط چکیده")], default="full_paper", max_length=16, verbose_name="دامنه تحلیل")),
                ("result", models.JSONField(blank=True, null=True, verbose_name="نتیجه ساختاریافته")),
                ("provider", models.CharField(default="gapgpt", max_length=40, verbose_name="ارائه‌دهنده")),
                ("prompt_version", models.CharField(default="v1", max_length=32, verbose_name="نسخه پرامپت")),
                ("input_characters", models.PositiveIntegerField(default=0, verbose_name="تعداد نویسه ورودی")),
                ("error_code", models.CharField(blank=True, max_length=64, verbose_name="کد خطا")),
                ("started_at", models.DateTimeField(blank=True, null=True, verbose_name="زمان شروع")),
                ("completed_at", models.DateTimeField(blank=True, null=True, verbose_name="زمان پایان")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="زمان ثبت")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="آخرین تغییر")),
                ("paper", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="analyses", to="papers.paper", verbose_name="مقاله")),
                ("requested_by", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="paper_analyses", to=settings.AUTH_USER_MODEL, verbose_name="درخواست‌کننده")),
            ],
            options={
                "verbose_name": "تحلیل مقاله",
                "verbose_name_plural": "تحلیل‌های مقالات",
                "ordering": ("-created_at",),
            },
        ),
        migrations.AddIndex(
            model_name="analysis",
            index=models.Index(fields=["requested_by", "-created_at"], name="analysis_user_created_idx"),
        ),
        migrations.AddIndex(
            model_name="analysis",
            index=models.Index(fields=["status"], name="analysis_status_idx"),
        ),
    ]
