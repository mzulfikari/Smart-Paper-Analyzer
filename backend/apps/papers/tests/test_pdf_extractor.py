from io import BytesIO

import fitz
from django.test import SimpleTestCase

from apps.papers.services.pdf_extractor import PDFExtractionError, extract_pdf


def make_pdf(page_texts):
    document = fitz.open()
    for text in page_texts:
        page = document.new_page()
        if text:
            page.insert_text((72, 72), text)
    payload = document.tobytes()
    document.close()
    return BytesIO(payload)


class PDFExtractorTests(SimpleTestCase):
    def test_extracts_text_and_preserves_page_numbers(self):
        result = extract_pdf(make_pdf(["First page content", "Second page content"]))

        self.assertEqual(result.page_count, 2)
        self.assertEqual(
            result.pages,
            [
                {"page_number": 1, "text": "First page content"},
                {"page_number": 2, "text": "Second page content"},
            ],
        )
        self.assertIn("[Page 1]", result.text)
        self.assertIn("Second page content", result.text)

    def test_rejects_non_pdf_payload(self):
        with self.assertRaises(PDFExtractionError) as context:
            extract_pdf(BytesIO(b"not a pdf"))

        self.assertEqual(context.exception.code, "invalid_pdf")

    def test_rejects_damaged_pdf(self):
        with self.assertRaises(PDFExtractionError) as context:
            extract_pdf(BytesIO(b"%PDF-1.4\nthis is not a valid document"))

        self.assertEqual(context.exception.code, "invalid_pdf")

    def test_rejects_pdf_without_extractable_text(self):
        with self.assertRaises(PDFExtractionError) as context:
            extract_pdf(make_pdf(["", ""]))

        self.assertEqual(context.exception.code, "no_extractable_text")

    def test_rewinds_file_after_reading(self):
        pdf_file = make_pdf(["Content"])
        extract_pdf(pdf_file)

        self.assertEqual(pdf_file.tell(), 0)
