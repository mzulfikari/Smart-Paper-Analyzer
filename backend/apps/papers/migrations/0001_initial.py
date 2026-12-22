import uuid

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

import apps.papers.models


class Migration(migrations.Migration):
    initial = True

    dependencies = [  # noqa: RUF012
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [  # noqa: RUF012
        migrations.CreateModel(
            name="Paper",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("title", models.CharField(blank=True, max_length=250)),
                ("source_type", models.CharField(choices=[("pdf", "PDF"), ("text", "Text")], max_length=10)),
                ("file", models.FileField(blank=True, upload_to=apps.papers.models.paper_upload_path)),
                ("original_text", models.TextField(blank=True)),
                ("extracted_text", models.TextField(blank=True)),
                ("extracted_pages", models.JSONField(blank=True, default=list)),
                ("language", models.CharField(choices=[("auto", "Automatic"), ("fa", "Persian"), ("en", "English")], default="auto", max_length=5)),
                ("status", models.CharField(choices=[("pending", "Pending"), ("processing", "Processing"), ("completed", "Completed"), ("failed", "Failed")], default="pending", max_length=12)),
                ("page_count", models.PositiveIntegerField(blank=True, null=True)),
                ("error_code", models.CharField(blank=True, max_length=64)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="papers", to=settings.AUTH_USER_MODEL)),
            ],
            options={
                "ordering": ("-created_at",),
                "indexes": [
                    models.Index(fields=["user", "-created_at"], name="paper_user_created_idx"),
                    models.Index(fields=["status"], name="paper_status_idx"),
                ],
            },
        ),
    ]
