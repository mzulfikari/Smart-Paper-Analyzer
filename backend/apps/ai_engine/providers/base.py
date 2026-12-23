class ProviderError(Exception):
    """Base exception for AI provider failures."""


class ProviderNotConfigured(ProviderError):
    """Raised when a provider cannot safely be called."""


class BaseAIProvider:
    name = "base"

    @property
    def is_available(self):
        return False

    def analyze(self, *, text, language, pages, scope, detail_level="balanced"):
        raise NotImplementedError
