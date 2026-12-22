from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.contrib.auth.models import Group
from django.utils.translation import gettext_lazy as _

User = get_user_model()
User._meta.verbose_name = _("کاربر")
User._meta.verbose_name_plural = _("کاربران")
Group._meta.verbose_name = _("گروه دسترسی")
Group._meta.verbose_name_plural = _("گروه‌های دسترسی")
admin.site._registry[Group].verbose_name = _("گروه دسترسی")
admin.site._registry[Group].verbose_name_plural = _("گروه‌های دسترسی")
admin.site._registry[User].verbose_name = _("کاربر")
admin.site._registry[User].verbose_name_plural = _("کاربران")


class UserAdmin(DjangoUserAdmin):
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "is_active",
        "is_staff",
        "date_joined",
    )
    list_display_links = ("username",)
    list_filter = ("is_active", "is_staff", "is_superuser", "groups", "date_joined")
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("-date_joined",)
    list_per_page = 25
    date_hierarchy = "date_joined"
    fieldsets = (
        (_("اطلاعات ورود"), {"fields": ("username", "password")}),
        (_("اطلاعات شخصی"), {"fields": ("first_name", "last_name", "email")}),
        (_("دسترسی‌ها"), {
            "fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions"),
        }),
        (_("فعالیت و زمان‌بندی"), {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (_("ایجاد کاربر جدید"), {
            "classes": ("wide",),
            "fields": ("username", "email", "password1", "password2", "is_active", "is_staff"),
        }),
    )


admin.site.unregister(User)
admin.site.register(User, UserAdmin)
