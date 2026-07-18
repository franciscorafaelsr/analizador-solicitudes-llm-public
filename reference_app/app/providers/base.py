from typing import Protocol

from app.models import PromptPackage, RawProviderResponse


class ClassificationProvider(Protocol):
    name: str

    async def classify(self, prompt: PromptPackage) -> RawProviderResponse: ...
