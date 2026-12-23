# ruff: noqa: I001
import json

from django.conf import settings

from apps.ai_engine.prompts.paper_analysis import PAPER_ANALYSIS_SYSTEM_PROMPT
from apps.ai_engine.providers.base import (
    BaseAIProvider,
    ProviderError,
    ProviderNotConfigured,
)


EVIDENCE_SCHEMA = {
    "type": "object",
    "properties": {
        "quote": {"type": "string"},
        "page_number": {"type": "integer"},
    },
    "required": ["quote"],
}
SECTION_SCHEMA = {
    "type": "object",
    "properties": {
        "status": {"type": "string", "enum": ["reported", "not_reported", "unclear"]},
        "summary": {"type": "string"},
        "evidence": {"type": "array", "items": EVIDENCE_SCHEMA},
    },
    "required": ["status", "summary", "evidence"],
}
LIMITATION_ITEM_SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "evidence": {"type": "array", "items": EVIDENCE_SCHEMA},
    },
    "required": ["summary", "evidence"],
}
ANALYSIS_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "research_problem": SECTION_SCHEMA,
        "research_objectives": SECTION_SCHEMA,
        "methodology": SECTION_SCHEMA,
        "main_findings": SECTION_SCHEMA,
        "limitations": {
            "type": "object",
            "properties": {
                "status": {"type": "string", "enum": ["reported", "not_reported", "unclear"]},
                "author_stated": {"type": "array", "items": LIMITATION_ITEM_SCHEMA},
                "model_inferred": {"type": "array", "items": LIMITATION_ITEM_SCHEMA},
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

    def analyze(self, *, text, language, pages, scope, detail_level="balanced"):
        api_key = getattr(settings, "GEMINI_API_KEY", "").strip()
        model = getattr(settings, "GEMINI_MODEL", "gemini-helium").strip()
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
                detail_level=detail_level,
            )
            interaction = client.interactions.create(
                model=model,
                input=f"{PAPER_ANALYSIS_SYSTEM_PROMPT}\n\n{prompt}",
                response_format={
                    "type": "text",
                    "mime_type": "application/json",
                    "schema": ANALYSIS_RESPONSE_SCHEMA,
                },
            )
            response_text = interaction.output_text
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
                f"[Page {page.get('page_number')}]\n{page.get('text', '').strip()}"
                for page in pages
                if isinstance(page, dict) and page.get("text", "").strip()
            ]
            if page_blocks:
                return "\n\n".join(page_blocks)
        return text.strip()

    @staticmethod
    def _build_user_prompt(*, source, language, scope, detail_level="balanced"):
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
        detail_instruction = {
            "concise": "Use compact but complete summaries. Prioritize the central point and strongest evidence; avoid repetition.",
            "balanced": "Provide clear, moderately detailed summaries with key reported context, methods, results, and evidence.",
            "detailed": "Provide comprehensive summaries. Include relevant reported methodological details, quantitative findings, comparisons, caveats, and multiple distinct evidence excerpts where available. Do not pad the answer with repetition.",
        }.get(detail_level, "Provide clear, moderately detailed summaries.")
        return (
            f"{language_instruction}\n{scope_instruction}\n{detail_instruction}\n"
            "Return all five required sections. Use not_reported or unclear when appropriate. "
            "Do not invent page numbers. Omit page_number when the page is unknown. "
            "Keep evidence quotations verbatim and concise.\n\n"
            "PAPER TEXT START\n"
            f"{source}\n"
            "PAPER TEXT END"
        )
