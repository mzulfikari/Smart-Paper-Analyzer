from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

User = get_user_model()


class UserAdmin(DjangoUserAdmin):
    list_display = (
        "username", "email", "first_name", "last_name",
        "is_active", "is_staff", "date_joined",
    )
    list_display_links = ("username",)
    list_filter = ("is_active", "is_staff", "is_superuser", "groups", "date_joined")
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("-date_joined",)
    list_per_page = 25
    date_hierarchy = "date_joined"


admin.site.unregister(User)
admin.site.register(User, UserAdmin)
