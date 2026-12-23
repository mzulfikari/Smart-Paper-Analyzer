import json
from unittest.mock import Mock, patch

from django.test import SimpleTestCase, override_settings

from apps.ai_engine.providers.base import ProviderError, ProviderNotConfigured
from apps.ai_engine.providers.gemini import GeminiProvider


class GeminiProviderTests(SimpleTestCase):
    @override_settings(GEMINI_API_KEY="")
    def test_provider_is_unavailable_without_api_key(self):
        self.assertFalse(GeminiProvider().is_available)

    @override_settings(GEMINI_API_KEY="test-key")
    def test_provider_is_available_with_api_key(self):
        self.assertTrue(GeminiProvider().is_available)

    @override_settings(GEMINI_API_KEY="")
    def test_analyze_rejects_missing_api_key(self):
        with self.assertRaises(ProviderNotConfigured):
            GeminiProvider().analyze(
                text="paper", language="en", pages=[], scope="abstract_only"
            )

    @override_settings(GEMINI_API_KEY="test-key", GEMINI_MODEL="gemini-test")
    @patch("google.genai.Client")
    def test_analyze_parses_structured_json(self, client_class):
        payload = {
            "research_problem": {"status": "reported", "summary": "Problem", "evidence": []},
            "research_objectives": {"status": "reported", "summary": "Objective", "evidence": []},
            "methodology": {"status": "reported", "summary": "Method", "evidence": []},
            "main_findings": {"status": "reported", "summary": "Finding", "evidence": []},
            "limitations": {"status": "unclear", "author_stated": [], "model_inferred": []},
        }
        client = Mock()
        client.interactions.create.return_value.output_text = json.dumps(payload)
        client_class.return_value = client

        result = GeminiProvider().analyze(
            text="paper body",
            language="en",
            pages=[{"page_number": 1, "text": "page one"}],
            scope="full_paper",
            detail_level="detailed",
        )

        self.assertEqual(result, payload)
        client.interactions.create.assert_called_once()
        kwargs = client.interactions.create.call_args.kwargs
        self.assertEqual(kwargs["model"], "gemini-test")
        self.assertEqual(kwargs["response_format"]["mime_type"], "application/json")
        self.assertIn("[Page 1]", kwargs["input"])
        self.assertIn("comprehensive summaries", kwargs["input"])

    @override_settings(GEMINI_API_KEY="test-key")
    @patch("google.genai.Client")
    def test_analyze_rejects_malformed_json(self, client_class):
        client = Mock()
        client.interactions.create.return_value.output_text = "not-json"
        client_class.return_value = client
        with self.assertRaises(ProviderError):
            GeminiProvider().analyze(
                text="paper", language="en", pages=[], scope="abstract_only"
            )
