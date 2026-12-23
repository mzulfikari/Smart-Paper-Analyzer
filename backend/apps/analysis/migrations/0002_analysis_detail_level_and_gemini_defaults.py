from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [  # noqa: RUF012
        ("analysis", "0001_initial"),
    ]

    operations = [  # noqa: RUF012
        migrations.AddField(
            model_name="analysis",
            name="detail_level",
            field=models.CharField(
                choices=[
                    ("concise", "خلاصه"),
                    ("balanced", "متعادل"),
                    ("detailed", "با جزئیات"),
                ],
                default="balanced",
                max_length=10,
                verbose_name="سطح جزئیات",
            ),
        ),
        migrations.AlterField(
            model_name="analysis",
            name="provider",
            field=models.CharField(default="gemini", max_length=40, verbose_name="ارائه‌دهنده"),
        ),
        migrations.AlterField(
            model_name="analysis",
            name="prompt_version",
            field=models.CharField(default="v2", max_length=32, verbose_name="نسخه پرامپت"),
        ),
    ]
