from apps.ai_engine.providers.factory import get_provider
from apps.analysis.models import Analysis
from apps.analysis.services.schema import validate_analysis_result


class AnalysisUnavailable(Exception):
    pass


def ensure_analysis_available():
    provider = get_provider()
    if not provider.is_available:
        raise AnalysisUnavailable(
            "سرویس تحلیل هوش مصنوعی پیکربندی نشده است؛ تنظیمات Provider و کلید API را بررسی کنید."
        )
    return provider


def run_paper_analysis(analysis: Analysis):
    provider = ensure_analysis_available()
    paper = analysis.paper
    source_text = paper.extracted_text.strip()
    if not source_text:
        raise ValueError("paper_text_empty")

    result = provider.analyze(
        text=source_text,
        language=paper.language,
        pages=paper.extracted_pages,
        scope=analysis.scope,
        detail_level=analysis.detail_level,
    )
    return validate_analysis_result(result)
