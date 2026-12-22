from django.contrib.auth import get_user_model
from django.db.models import Count

from apps.papers.models import Paper


def admin_dashboard(request):
    if request.path != "/admin/" or not request.user.is_authenticated or not request.user.is_staff:
        return {}

    user_model = get_user_model()
    return {
        "spa_dashboard": {
            "users_total": user_model.objects.count(),
            "users_active": user_model.objects.filter(is_active=True).count(),
            "papers_total": Paper.objects.count(),
            "papers_pending": Paper.objects.filter(status=Paper.Status.PENDING).count(),
            "papers_processing": Paper.objects.filter(status=Paper.Status.PROCESSING).count(),
            "papers_completed": Paper.objects.filter(status=Paper.Status.COMPLETED).count(),
            "papers_failed": Paper.objects.filter(status=Paper.Status.FAILED).count(),
            "papers_by_source": list(
                Paper.objects.values("source_type").annotate(total=Count("id"))
            ),
            "recent_papers": Paper.objects.select_related("user").order_by("-created_at")[:6],
            "recent_users": user_model.objects.order_by("-date_joined")[:6],
        }
    }
