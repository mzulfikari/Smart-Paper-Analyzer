from django.urls import path

from apps.papers.views import PaperContentView, PaperDetailView, PaperListCreateView

urlpatterns = [
    path("", PaperListCreateView.as_view(), name="paper-list-create"),
    path("<uuid:pk>/content/", PaperContentView.as_view(), name="paper-content"),
    path("<uuid:pk>/", PaperDetailView.as_view(), name="paper-detail"),
]
