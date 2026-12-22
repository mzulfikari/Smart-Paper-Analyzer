from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from django.utils.translation import gettext_lazy as _

from apps.accounts.views import EmailOrUsernameTokenView
from rest_framework_simplejwt.views import TokenRefreshView

admin.site.site_header = _("مرکز مدیریت Smart Paper Analyzer")
admin.site.site_title = _("مدیریت سامانه")
admin.site.index_title = _("مدیریت سامانه")


def health_check(_request):
    return JsonResponse({"status": "ok", "service": "smart-paper-analyzer-api"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="health-check"),
    path("api/auth/", include("apps.accounts.urls")),
    path("api/auth/token/", EmailOrUsernameTokenView.as_view(), name="token-obtain-pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("api/papers/", include("apps.papers.urls")),
    path("api/", include("apps.analysis.urls")),
]
