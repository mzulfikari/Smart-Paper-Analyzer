from rest_framework import serializers

from apps.analysis.models import Analysis


class AnalysisCreateSerializer(serializers.Serializer):
    scope = serializers.ChoiceField(choices=Analysis.Scope.choices, required=False)
    detail_level = serializers.ChoiceField(
        choices=Analysis.DetailLevel.choices, required=False,
        default=Analysis.DetailLevel.BALANCED,
    )

    def validate(self, attrs):
        paper = self.context["paper"]
        attrs.setdefault(
            "scope",
            Analysis.Scope.FULL_PAPER
            if paper.source_type == "pdf"
            else Analysis.Scope.ABSTRACT_ONLY,
        )
        return attrs


class AnalysisSerializer(serializers.ModelSerializer):
    paper_id = serializers.UUIDField(read_only=True)
    paper_title = serializers.CharField(source="paper.title", read_only=True)

    class Meta:
        model = Analysis
        fields = (
            "id", "paper_id", "paper_title", "status", "scope", "detail_level", "result", "provider",
            "prompt_version", "input_characters", "error_code",
            "created_at", "updated_at", "started_at", "completed_at",
        )
        read_only_fields = fields
