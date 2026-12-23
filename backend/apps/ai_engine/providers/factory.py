from apps.ai_engine.providers.base import ProviderNotConfigured


def get_provider():
    from django.conf import settings

    provider_name = getattr(settings, "AI_PROVIDER", "gemini").strip().lower()
    if provider_name == "gemini":
        from apps.ai_engine.providers.gemini import GeminiProvider

        return GeminiProvider()
    if provider_name == "gapgpt":
        from apps.ai_engine.providers.gapgpt import GapGPTProvider

        return GapGPTProvider()
    raise ProviderNotConfigured("The configured AI provider is not supported.")
