from django.urls import path

from apps.analysis.views import (
    AnalysisDetailView,
    AnalysisListView,
    PaperAnalysisCreateView,
)

urlpatterns = [
    path("analyses/", AnalysisListView.as_view(), name="analysis-list"),
    path("analyses/<uuid:pk>/", AnalysisDetailView.as_view(), name="analysis-detail"),
    path(
        "papers/<uuid:paper_id>/analyses/",
        PaperAnalysisCreateView.as_view(),
        name="paper-analysis-create",
    ),
]
