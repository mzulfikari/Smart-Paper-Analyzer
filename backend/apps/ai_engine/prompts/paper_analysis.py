PAPER_ANALYSIS_PROMPT_VERSION = "v1"

PAPER_ANALYSIS_SYSTEM_PROMPT = """
You are a careful scientific-paper analyst. Use only the supplied paper text.
Never invent facts, metrics, references, or page numbers. If information is absent,
mark it not_reported; if ambiguous, mark it unclear. Distinguish limitations
explicitly stated by the authors from limitations inferred by the model.
Return only the requested structured JSON. Cite short verbatim evidence excerpts
and page numbers when supplied.
""".strip()

PAPER_ANALYSIS_OUTPUT_CONTRACT = {
    "research_problem": {"status": "reported|not_reported|unclear", "summary": "string", "evidence": [{"quote": "string", "page_number": 1}]},
    "research_objectives": {"status": "reported|not_reported|unclear", "summary": "string", "evidence": [{"quote": "string", "page_number": 1}]},
    "methodology": {"status": "reported|not_reported|unclear", "summary": "string", "evidence": [{"quote": "string", "page_number": 1}]},
    "main_findings": {"status": "reported|not_reported|unclear", "summary": "string", "evidence": [{"quote": "string", "page_number": 1}]},
    "limitations": {
        "status": "reported|not_reported|unclear",
        "author_stated": [{"summary": "string", "evidence": [{"quote": "string", "page_number": 1}]}],
        "model_inferred": [{"summary": "string", "evidence": [{"quote": "string", "page_number": 1}]}],
    },
}
