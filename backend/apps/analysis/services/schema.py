from rest_framework.exceptions import ValidationError

SECTION_KEYS = (
    "research_problem",
    "research_objectives",
    "methodology",
    "main_findings",
    "limitations",
)
SECTION_STATUSES = {"reported", "not_reported", "unclear"}


def _validate_evidence(items, field_name):
    if not isinstance(items, list):
        raise ValidationError({field_name: "Evidence must be a list."})
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("quote"), str):
            raise ValidationError({field_name: "Each evidence item must contain a quote."})
        if not item["quote"].strip():
            raise ValidationError({field_name: "Evidence quotes cannot be empty."})
        page = item.get("page_number")
        if page is not None and (not isinstance(page, int) or page < 1):
            raise ValidationError({field_name: "Page numbers must be positive integers or null."})


def validate_analysis_result(result):
    if not isinstance(result, dict):
        raise ValidationError("The analysis result must be a JSON object.")
    missing = set(SECTION_KEYS) - set(result)
    if missing:
        raise ValidationError({"missing_sections": sorted(missing)})

    for key in SECTION_KEYS[:-1]:
        section = result[key]
        if not isinstance(section, dict):
            raise ValidationError({key: "Section must be an object."})
        if section.get("status") not in SECTION_STATUSES:
            raise ValidationError({key: "Invalid section status."})
        if not isinstance(section.get("summary"), str):
            raise ValidationError({key: "Summary must be a string."})
        _validate_evidence(section.get("evidence", []), f"{key}.evidence")

    limitations = result["limitations"]
    if not isinstance(limitations, dict) or limitations.get("status") not in SECTION_STATUSES:
        raise ValidationError({"limitations": "Invalid limitations section."})
    for source in ("author_stated", "model_inferred"):
        entries = limitations.get(source, [])
        if not isinstance(entries, list):
            raise ValidationError({f"limitations.{source}": "Expected a list."})
        for entry in entries:
            if not isinstance(entry, dict) or not isinstance(entry.get("summary"), str):
                raise ValidationError({f"limitations.{source}": "Each item needs a summary."})
            _validate_evidence(entry.get("evidence", []), f"limitations.{source}.evidence")
    return result
