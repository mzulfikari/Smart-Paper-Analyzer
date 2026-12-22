from django.contrib import admin

from apps.papers.models import Paper


@admin.register(Paper)
class PaperAdmin(admin.ModelAdmin):
    list_display = (
        "title", "user", "source_type", "status", "language",
        "page_count", "created_at",
    )
    list_filter = ("status", "source_type", "language", "created_at")
    search_fields = ("title", "user__username", "user__email", "error_code")
    list_select_related = ("user",)
    raw_id_fields = ("user",)
    readonly_fields = (
        "id", "status", "page_count", "error_code", "extracted_text",
        "extracted_pages", "created_at", "updated_at",
    )
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    list_per_page = 25
    fieldsets = (
        ("مشخصات مقاله", {"fields": ("id", "title", "user", "source_type", "language", "status")}),
        ("محتوای ورودی", {"fields": ("file", "original_text")}),
        ("متن استخراج‌شده", {"fields": ("page_count", "extracted_text", "extracted_pages", "error_code"), "classes": ("collapse",)}),
        ("زمان‌بندی", {"fields": ("created_at", "updated_at"), "classes": ("collapse",)}),
    )
