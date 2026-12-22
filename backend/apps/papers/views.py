from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.papers.models import Paper
from apps.papers.serializers import (
    PaperCreateSerializer,
    PaperDetailSerializer,
    PaperListSerializer,
)
from apps.papers.tasks import process_pdf_paper


class PaperPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = "page_size"
    max_page_size = 100


class PaperListCreateView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated,)
    pagination_class = PaperPagination
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def get_queryset(self):
        return Paper.objects.filter(user=self.request.user).order_by("-created_at")

    def get_serializer_class(self):
        if self.request.method == "POST":
            return PaperCreateSerializer
        return PaperListSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        paper = serializer.save(user=request.user)

        if paper.source_type == Paper.SourceType.PDF:
            transaction.on_commit(
                lambda: process_pdf_paper.delay(str(paper.pk))
            )
            response_status = status.HTTP_202_ACCEPTED
        else:
            response_status = status.HTTP_201_CREATED

        return Response(
            PaperDetailSerializer(paper).data,
            status=response_status,
        )


class PaperDetailView(generics.RetrieveDestroyAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = PaperDetailSerializer
    lookup_field = "pk"

    def get_queryset(self):
        return Paper.objects.filter(user=self.request.user)

    def perform_destroy(self, instance):
        stored_file = instance.file
        storage = stored_file.storage if stored_file else None
        stored_name = stored_file.name if stored_file else None
        instance.delete()
        if storage and stored_name:
            storage.delete(stored_name)


class PaperContentView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request, pk):
        paper = get_object_or_404(Paper, pk=pk, user=request.user)
        if paper.status != Paper.Status.COMPLETED:
            return Response(
                {
                    "detail": "Paper content is not ready yet.",
                    "status": paper.status,
                },
                status=status.HTTP_409_CONFLICT,
            )

        return Response(
            {
                "paper_id": str(paper.pk),
                "extracted_text": paper.extracted_text,
                "pages": paper.extracted_pages,
            }
        )
