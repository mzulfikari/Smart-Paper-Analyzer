import logging

from celery import shared_task
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from apps.ai_engine.providers.base import ProviderNotConfigured
from apps.analysis.models import Analysis
from apps.analysis.services.orchestrator import AnalysisUnavailable, run_paper_analysis

logger = logging.getLogger(__name__)


@shared_task(bind=True, name="analysis.run_paper_analysis", max_retries=2)
def run_analysis_task(self, analysis_id):
    try:
        analysis = Analysis.objects.select_related("paper").get(pk=analysis_id)
    except Analysis.DoesNotExist:
        logger.warning("Analysis %s no longer exists.", analysis_id)
        return

    if analysis.status == Analysis.Status.COMPLETED:
        return

    analysis.status = Analysis.Status.PROCESSING
    analysis.started_at = timezone.now()
    analysis.error_code = ""
    analysis.save(update_fields=("status", "started_at", "error_code", "updated_at"))

    try:
        result = run_paper_analysis(analysis)
    except (ProviderNotConfigured, AnalysisUnavailable):
        analysis.mark_failed("provider_not_configured")
        return
    except ValidationError:
        logger.exception("Provider returned an invalid result for analysis %s.", analysis_id)
        analysis.mark_failed("invalid_provider_response")
        return
    except Exception as exc:
        if self.request.retries < self.max_retries:
            raise self.retry(exc=exc, countdown=30 * (self.request.retries + 1))
        logger.exception("Analysis %s failed.", analysis_id)
        analysis.mark_failed("analysis_failed")
        return

    analysis.result = result
    analysis.status = Analysis.Status.COMPLETED
    analysis.error_code = ""
    analysis.completed_at = timezone.now()
    analysis.save(
        update_fields=("result", "status", "error_code", "completed_at", "updated_at")
    )
