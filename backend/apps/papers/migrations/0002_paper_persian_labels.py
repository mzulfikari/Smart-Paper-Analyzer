import django.db.models.deletion

from django.conf import settings
from django.db import migrations, models

import apps.papers.models


class Migration(migrations.Migration):
    dependencies = [  # noqa: RUF012
        ("papers", "0001_initial"),
    ]

    operations = [  # noqa: RUF012
        migrations.AlterModelOptions(
            name="paper",
            options={
                "verbose_name": "مقاله",
                "verbose_name_plural": "مقالات",
                "ordering": ("-created_at",),
                "indexes": [
                    models.Index(fields=["user", "-created_at"], name="paper_user_created_idx"),
                    models.Index(fields=["status"], name="paper_status_idx"),
                ],
            },
        ),
        migrations.AlterField(
            model_name="paper", name="user",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="papers", to=settings.AUTH_USER_MODEL,
                verbose_name="کاربر",
            ),
        ),
        migrations.AlterField(
            model_name="paper", name="title",
            field=models.CharField(blank=True, max_length=250, verbose_name="عنوان"),
        ),
        migrations.AlterField(
            model_name="paper", name="source_type",
            field=models.CharField(
                choices=[("pdf", "فایل PDF"), ("text", "متن")],
                max_length=10, verbose_name="نوع ورودی",
            ),
        ),
        migrations.AlterField(
            model_name="paper", name="file",
            field=models.FileField(
                blank=True, upload_to=apps.papers.models.paper_upload_path,
                verbose_name="فایل",
            ),
        ),
        migrations.AlterField(
            model_name="paper", name="original_text",
            field=models.TextField(blank=True, verbose_name="متن ورودی"),
        ),
        migrations.AlterField(
            model_name="paper", name="extracted_text",
            field=models.TextField(blank=True, verbose_name="متن استخراج‌شده"),
        ),
        migrations.AlterField(
            model_name="paper", name="extracted_pages",
            field=models.JSONField(blank=True, default=list, verbose_name="متن صفحات"),
        ),
        migrations.AlterField(
            model_name="paper", name="language",
            field=models.CharField(
                choices=[("auto", "خودکار"), ("fa", "فارسی"), ("en", "انگلیسی")],
                default="auto", max_length=5, verbose_name="زبان مقاله",
            ),
        ),
        migrations.AlterField(
            model_name="paper", name="status",
            field=models.CharField(
                choices=[
                    ("pending", "در انتظار پردازش"),
                    ("processing", "در حال پردازش"),
                    ("completed", "تکمیل‌شده"),
                    ("failed", "ناموفق"),
                ],
                default="pending", max_length=12, verbose_name="وضعیت پردازش",
            ),
        ),
        migrations.AlterField(
            model_name="paper", name="page_count",
            field=models.PositiveIntegerField(blank=True, null=True, verbose_name="تعداد صفحات"),
        ),
        migrations.AlterField(
            model_name="paper", name="error_code",
            field=models.CharField(blank=True, max_length=64, verbose_name="کد خطا"),
        ),
        migrations.AlterField(
            model_name="paper", name="created_at",
            field=models.DateTimeField(auto_now_add=True, verbose_name="زمان ثبت"),
        ),
        migrations.AlterField(
            model_name="paper", name="updated_at",
            field=models.DateTimeField(auto_now=True, verbose_name="آخرین تغییر"),
        ),
    ]
