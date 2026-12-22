from pathlib import Path

from rest_framework import serializers

from apps.papers.models import Paper

MAX_PDF_SIZE = 20 * 1024 * 1024
MAX_TEXT_LENGTH = 200_000
MIN_TEXT_LENGTH = 80


class PaperCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=250, required=False, allow_blank=True)
    language = serializers.ChoiceField(
        choices=Paper.Language.choices,
        required=False,
        default=Paper.Language.AUTO,
    )
    file = serializers.FileField(required=False, allow_empty_file=False)
    text = serializers.CharField(
        required=False,
        allow_blank=False,
        trim_whitespace=True,
        max_length=MAX_TEXT_LENGTH,
    )

    def validate(self, attrs):
        uploaded_file = attrs.get("file")
        text = attrs.get("text")

        if bool(uploaded_file) == bool(text):
            raise serializers.ValidationError(
                "دقیقاً یکی از فیلدهای «file» یا «text» را ارسال کنید."
            )

        if uploaded_file:
            if uploaded_file.size > MAX_PDF_SIZE:
                raise serializers.ValidationError(
                    {"file": "حجم فایل PDF نباید بیشتر از ۲۰ مگابایت باشد."}
                )
            if Path(uploaded_file.name).suffix.lower() != ".pdf":
                raise serializers.ValidationError(
                    {"file": "فقط فایل با پسوند PDF پشتیبانی می‌شود."}
                )
            header = uploaded_file.read(5)
            uploaded_file.seek(0)
            if header != b"%PDF-":
                raise serializers.ValidationError(
                    {"file": "ساختار فایل ارسالی یک PDF معتبر نیست."}
                )

        if text:
            normalized_text = text.strip()
            if len(normalized_text) < MIN_TEXT_LENGTH:
                raise serializers.ValidationError(
                    {"text": "متن مقاله باید حداقل ۸۰ نویسه داشته باشد."}
                )
            attrs["text"] = normalized_text

        return attrs

    def create(self, validated_data):
        user = validated_data.pop("user")
        title = validated_data.pop("title", "").strip()
        language = validated_data.get("language", Paper.Language.AUTO)
        uploaded_file = validated_data.get("file")
        text = validated_data.get("text")

        if uploaded_file:
            title = title or Path(uploaded_file.name).stem[:250] or "مقاله بدون عنوان"
            return Paper.objects.create(
                user=user,
                title=title,
                source_type=Paper.SourceType.PDF,
                file=uploaded_file,
                language=language,
                status=Paper.Status.PENDING,
            )

        return Paper.objects.create(
            user=user,
            title=title or "مقاله بدون عنوان",
            source_type=Paper.SourceType.TEXT,
            original_text=text,
            extracted_text=text,
            language=language,
            status=Paper.Status.COMPLETED,
        )


class PaperListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paper
        fields = (
            "id", "title", "source_type", "language", "status",
            "page_count", "created_at",
        )
        read_only_fields = fields


class PaperDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paper
        fields = (
            "id", "title", "source_type", "language", "status",
            "page_count", "error_code", "created_at", "updated_at",
        )
        read_only_fields = fields
