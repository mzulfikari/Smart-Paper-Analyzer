from django.test import SimpleTestCase
from rest_framework.exceptions import ValidationError

from apps.analysis.services.schema import validate_analysis_result


def valid_result():
    section = {"status": "reported", "summary": "Reported in the paper.", "evidence": [{"quote": "A short excerpt.", "page_number": 2}]}
    return {
        "research_problem": section,
        "research_objectives": section,
        "methodology": section,
        "main_findings": section,
        "limitations": {
            "status": "unclear",
            "author_stated": [],
            "model_inferred": [],
        },
    }


class AnalysisSchemaTests(SimpleTestCase):
    def test_accepts_five_section_result(self):
        self.assertEqual(validate_analysis_result(valid_result()), valid_result())

    def test_rejects_missing_section(self):
        result = valid_result()
        result.pop("methodology")
        with self.assertRaises(ValidationError):
            validate_analysis_result(result)

    def test_rejects_invalid_page_number(self):
        result = valid_result()
        result["research_problem"]["evidence"][0]["page_number"] = 0
        with self.assertRaises(ValidationError):
            validate_analysis_result(result)
