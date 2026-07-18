from typing import Protocol

from app.models import AnalysisOutput, RequestInput


class ClassificationProvider(Protocol):
    name: str

    async def classify(self, request: RequestInput) -> AnalysisOutput: ...
