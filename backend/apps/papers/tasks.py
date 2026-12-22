import logging

from celery import shared_task

from apps.papers.models import Paper
from apps.papers.services.pdf_extractor import PDFExtractionError, extract_pdf

logger = logging.getLogger(__name__)


@shared_task(bind=True, name="papers.process_pdf_paper")
def process_pdf_paper(self, paper_id):
    try:
        paper = Paper.objects.get(pk=paper_id)
    except Paper.DoesNotExist:
        logger.warning("Paper %s no longer exists; skipping PDF extraction.", paper_id)
        return

    if paper.source_type != Paper.SourceType.PDF or not paper.file:
        logger.warning("Paper %s is not a PDF upload; skipping extraction.", paper_id)
        return

    paper.status = Paper.Status.PROCESSING
    paper.error_code = ""
    paper.save(update_fields=("status", "error_code", "updated_at"))

    try:
        with paper.file.open("rb") as uploaded_file:
            result = extract_pdf(uploaded_file)
    except PDFExtractionError as exc:
        paper.status = Paper.Status.FAILED
        paper.error_code = exc.code
        paper.save(update_fields=("status", "error_code", "updated_at"))
        return
    except Exception:
        logger.exception("Unexpected PDF extraction failure for paper %s.", paper_id)
        paper.status = Paper.Status.FAILED
        paper.error_code = "processing_error"
        paper.save(update_fields=("status", "error_code", "updated_at"))
        return

    paper.extracted_text = result.text
    paper.extracted_pages = result.pages
    paper.page_count = result.page_count
    paper.status = Paper.Status.COMPLETED
    paper.error_code = ""
    paper.save(
        update_fields=(
            "extracted_text",
            "extracted_pages",
            "page_count",
            "status",
            "error_code",
            "updated_at",
        )
    )
