import json

from django.conf import settings

from apps.ai_engine.prompts.paper_analysis import PAPER_ANALYSIS_SYSTEM_PROMPT
from apps.ai_engine.providers.base import BaseAIProvider, ProviderNotConfigured, ProviderError


EVIDENCE_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "quote": {"type": "STRING"},
        "page_number": {"type": "INTEGER", "nullable": True},
    },
    "required": ["quote", "page_number"],
}
SECTION_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "status": {"type": "STRING", "enum": ["reported", "not_reported", "unclear"]},
        "summary": {"type": "STRING"},
        "evidence": {"type": "ARRAY", "items": EVIDENCE_SCHEMA},
    },
    "required": ["status", "summary", "evidence"],
}
LIMITATION_ITEM_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "summary": {"type": "STRING"},
        "evidence": {"type": "ARRAY", "items": EVIDENCE_SCHEMA},
    },
    "required": ["summary", "evidence"],
}
ANALYSIS_RESPONSE_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "research_problem": SECTION_SCHEMA,
        "research_objectives": SECTION_SCHEMA,
        "methodology": SECTION_SCHEMA,
        "main_findings": SECTION_SCHEMA,
        "limitations": {
            "type": "OBJECT",
            "properties": {
                "status": {"type": "STRING", "enum": ["reported", "not_reported", "unclear"]},
                "author_stated": {"type": "ARRAY", "items": LIMITATION_ITEM_SCHEMA},
                "model_inferred": {"type": "ARRAY", "items": LIMITATION_ITEM_SCHEMA},
            },
            "required": ["status", "author_stated", "model_inferred"],
        },
    },
    "required": [
        "research_problem",
        "research_objectives",
        "methodology",
        "main_findings",
        "limitations",
    ],
}


class GeminiProvider(BaseAIProvider):
    name = "gemini"

    @property
    def is_available(self):
        return bool(getattr(settings, "GEMINI_API_KEY", "").strip())

    def analyze(self, *, text, language, pages, scope):
        api_key = getattr(settings, "GEMINI_API_KEY", "").strip()
        model = getattr(settings, "GEMINI_MODEL", "gemini-3.8-flash").strip()
        timeout_ms = getattr(settings, "GEMINI_TIMEOUT_MS", 120000)
        if not api_key:
            raise ProviderNotConfigured("Gemini API key is not configured.")
        if not model:
            raise ProviderNotConfigured("Gemini model is not configured.")

        try:
            from google import genai

            client = genai.Client(
                api_key=api_key,
                http_options={"timeout": timeout_ms},
            )
            source = self._format_source(text=text, pages=pages)
            prompt = self._build_user_prompt(
                source=source,
                language=language,
                scope=scope,
            )
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config={
                    "system_instruction": PAPER_ANALYSIS_SYSTEM_PROMPT,
                    "temperature": 0.1,
                    "response_mime_type": "application/json",
                    "response_schema": ANALYSIS_RESPONSE_SCHEMA,
                },
            )
            response_text = response.text
            if not response_text:
                raise ProviderError("Gemini returned an empty response.")
            return json.loads(response_text)
        except ProviderError:
            raise
        except json.JSONDecodeError as exc:
            raise ProviderError("Gemini returned malformed JSON.") from exc
        except Exception as exc:
            # Do not expose provider request details, prompts, or credentials to API clients.
            raise ProviderError("Gemini request failed.") from exc

    @staticmethod
    def _format_source(*, text, pages):
        if pages:
            page_blocks = [
                f"[Page {page.get('page_number')} ]\n{page.get('text', '').strip()}"
                for page in pages
                if isinstance(page, dict) and page.get("text", "").strip()
            ]
            if page_blocks:
                return "\n\n".join(page_blocks)
        return text.strip()

    @staticmethod
    def _build_user_prompt(*, source, language, scope):
        language_instruction = {
            "fa": "Write the complete analysis in Persian.",
            "en": "Write the complete analysis in English.",
            "auto": "Write the complete analysis in the same language as the supplied paper.",
        }.get(language, "Write the complete analysis in the same language as the supplied paper.")
        scope_instruction = (
            "Only an abstract or partial text was supplied. Analyze only this supplied content. "
            "Do not imply that you reviewed the full paper."
            if scope == "abstract_only"
            else "Analyze the supplied full-paper text."
        )
        return (
            f"{language_instruction}\n{scope_instruction}\n"
            "Return all five required sections. Use not_reported or unclear when appropriate. "
            "Do not invent page numbers. Evidence page_number must be null when the page is unknown. "
            "Keep evidence quotations verbatim and concise.\n\n"
            "PAPER TEXT START\n"
            f"{source}\n"
            "PAPER TEXT END"
        )
