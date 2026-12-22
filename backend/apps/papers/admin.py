from django.contrib import admin
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _

from .models import Paper


@admin.register(Paper)
class PaperAdmin(admin.ModelAdmin):
    list_display = (
        "title_display",
        "owner_display",
        "source_type_display",
        "status_display",
        "language_display",
        "page_count_display",
        "created_at",
    )
    list_display_links = ("title_display",)
    list_filter = ("status", "source_type", "language", "created_at")
    search_fields = ("title", "user__username", "user__email", "error_code")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    list_per_page = 25
    list_select_related = ("user",)
    raw_id_fields = ("user",)
    readonly_fields = (
        "id",
        "status",
        "page_count",
        "error_code",
        "extracted_text",
        "extracted_pages",
        "created_at",
        "updated_at",
    )
    fieldsets = (
        (_("اطلاعات مقاله"), {
            "fields": ("id", "title", "user", "source_type", "language", "status"),
        }),
        (_("فایل و محتوای ورودی"), {
            "fields": ("file", "original_text"),
        }),
        (_("نتیجه استخراج"), {
            "fields": ("page_count", "extracted_text", "extracted_pages", "error_code"),
            "classes": ("collapse",),
        }),
        (_("زمان‌بندی"), {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )

    @admin.display(description=_("عنوان مقاله"), ordering="title")
    def title_display(self, obj):
        return obj.title or _("بدون عنوان")

    @admin.display(description=_("مالک"), ordering="user__username")
    def owner_display(self, obj):
        return obj.user.get_username()

    @admin.display(description=_("نوع ورودی"), ordering="source_type")
    def source_type_display(self, obj):
        labels = {Paper.SourceType.PDF: _("فایل PDF"), Paper.SourceType.TEXT: _("متن")}
        return labels.get(obj.source_type, obj.source_type)

    @admin.display(description=_("وضعیت پردازش"), ordering="status")
    def status_display(self, obj):
        styles = {
            Paper.Status.PENDING: ("در انتظار", "#a16207", "#fef3c7"),
            Paper.Status.PROCESSING: ("در حال پردازش", "#1d4ed8", "#dbeafe"),
            Paper.Status.COMPLETED: ("تکمیل‌شده", "#047857", "#d1fae5"),
            Paper.Status.FAILED: ("ناموفق", "#b91c1c", "#fee2e2"),
        }
        label, foreground, background = styles.get(
            obj.status, (obj.get_status_display(), "#475569", "#e2e8f0")
        )
        return format_html(
            '<span class="spa-status" style="color:{};background:{}">{}</span>',
            foreground,
            background,
            label,
        )

    @admin.display(description=_("زبان"), ordering="language")
    def language_display(self, obj):
        labels = {
            Paper.Language.AUTO: _("خودکار"),
            Paper.Language.PERSIAN: _("فارسی"),
            Paper.Language.ENGLISH: _("انگلیسی"),
        }
        return labels.get(obj.language, obj.language)

    @admin.display(description=_("تعداد صفحات"), ordering="page_count")
    def page_count_display(self, obj):
        return obj.page_count if obj.page_count is not None else "—"
