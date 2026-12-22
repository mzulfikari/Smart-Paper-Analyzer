from django.contrib import admin\nfrom django.utils.translation import gettext_lazy as _
from django.http import JsonResponse
from django.urls import include, path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


admin.site.site_header = _("مرکز مدیریت Smart Paper Analyzer")\nadmin.site.site_title = _("مدیریت سامانه")\nadmin.site.index_title = _("داشبورد مدیریت")\n\n\ndef health_check(_request):
    return JsonResponse({"status": "ok", "service": "smart-paper-analyzer-api"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="health-check"),
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token-obtain-pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("api/papers/", include("apps.papers.urls")),
]
