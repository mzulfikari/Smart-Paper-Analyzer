from django.contrib import admin

from apps.analysis.models import Analysis


@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):
    list_display = ("id", "paper", "requested_by", "status", "provider", "created_at")
    list_filter = ("status", "scope", "provider", "created_at")
    search_fields = ("paper__title", "requested_by__username", "requested_by__email", "error_code")
    readonly_fields = (
        "id", "result", "input_characters", "error_code", "started_at",
        "completed_at", "created_at", "updated_at",
    )
    list_select_related = ("paper", "requested_by")
    raw_id_fields = ("paper", "requested_by")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    list_per_page = 25
