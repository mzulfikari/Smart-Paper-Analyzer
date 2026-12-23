from apps.ai_engine.providers.base import BaseAIProvider, ProviderNotConfigured


class GapGPTProvider(BaseAIProvider):
    name = "gapgpt"

    @property
    def is_available(self):
        # The API endpoint, authentication contract and response schema have not
        # yet been verified against official GapGPT documentation.
        return False

    def analyze(self, *, text, language, pages, scope, detail_level="balanced"):
        raise ProviderNotConfigured(
            "GapGPT integration is disabled until its official API contract is verified."
        )


def get_provider():
    from django.conf import settings

    provider_name = getattr(settings, "AI_PROVIDER", "gapgpt")
    if provider_name != "gapgpt":
        raise ProviderNotConfigured("The configured AI provider is not supported.")
    return GapGPTProvider()
