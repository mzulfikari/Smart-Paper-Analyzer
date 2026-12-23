from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.analysis.models import Analysis
from apps.analysis.serializers import AnalysisCreateSerializer, AnalysisSerializer
from apps.analysis.services.orchestrator import (
    AnalysisUnavailable,
    ensure_analysis_available,
)
from apps.analysis.tasks import run_analysis_task
from apps.papers.models import Paper


class AnalysisPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100


class AnalysisListView(generics.ListAPIView):
    serializer_class = AnalysisSerializer
    permission_classes = (IsAuthenticated,)
    pagination_class = AnalysisPagination

    def get_queryset(self):
        return Analysis.objects.filter(
            requested_by=self.request.user
        ).select_related("paper")


class PaperAnalysisCreateView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request, paper_id):
        paper = get_object_or_404(Paper, pk=paper_id, user=request.user)
        if paper.status != Paper.Status.COMPLETED:
            return Response(
                {"detail": "محتوای مقاله هنوز برای تحلیل آماده نیست.", "code": "paper_not_ready"},
                status=status.HTTP_409_CONFLICT,
            )

        serializer = AnalysisCreateSerializer(
            data=request.data, context={"paper": paper}
        )
        serializer.is_valid(raise_exception=True)
        try:
            provider = ensure_analysis_available()
        except AnalysisUnavailable as exc:
            return Response(
                {"detail": str(exc), "code": "analysis_provider_unavailable"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        analysis = Analysis.objects.create(
            paper=paper,
            requested_by=request.user,
            scope=serializer.validated_data["scope"],
            detail_level=serializer.validated_data["detail_level"],
            provider=provider.name,
            input_characters=len(paper.extracted_text),
        )
        transaction.on_commit(lambda: run_analysis_task.delay(str(analysis.pk)))
        return Response(AnalysisSerializer(analysis).data, status=status.HTTP_202_ACCEPTED)


class AnalysisDetailView(generics.RetrieveAPIView):
    serializer_class = AnalysisSerializer
    permission_classes = (IsAuthenticated,)
    lookup_field = "pk"

    def get_queryset(self):
        return Analysis.objects.filter(requested_by=self.request.user).select_related("paper")
