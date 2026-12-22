from dataclasses import dataclass

import fitz


@dataclass(frozen=True)
class PDFExtractionResult:
    text: str
    pages: list[dict[str, int | str]]
    page_count: int


class PDFExtractionError(Exception):
    def __init__(self, code: str, message: str):
        super().__init__(message)
        self.code = code


def extract_pdf(file_obj) -> PDFExtractionResult:
    """Extract normalized text page-by-page from a readable PDF file object."""
    try:
        file_obj.seek(0)
        payload = file_obj.read()
        file_obj.seek(0)
    except (AttributeError, OSError) as exc:
        raise PDFExtractionError("invalid_file", "The uploaded file could not be read.") from exc

    if not payload or not payload.startswith(b"%PDF-"):
        raise PDFExtractionError("invalid_pdf", "The uploaded file is not a valid PDF.")

    try:
        document = fitz.open(stream=payload, filetype="pdf")
    except (fitz.FileDataError, RuntimeError, ValueError) as exc:
        raise PDFExtractionError("invalid_pdf", "The PDF file is damaged or invalid.") from exc

    try:
        if document.needs_pass:
            raise PDFExtractionError("encrypted_pdf", "Password-protected PDFs are not supported.")
        if document.page_count == 0:
            raise PDFExtractionError("empty_pdf", "The PDF contains no pages.")

        pages = []
        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text("text").strip()
            pages.append({"page_number": page_number, "text": page_text})

        full_text = "\n\n".join(
            f"[Page {page['page_number']}]\n{page['text']}"
            for page in pages
            if page["text"]
        ).strip()

        if not full_text:
            raise PDFExtractionError(
                "no_extractable_text",
                "No selectable text was found in the PDF. Scanned PDFs require OCR.",
            )

        return PDFExtractionResult(
            text=full_text,
            pages=pages,
            page_count=document.page_count,
        )
    finally:
        document.close()
