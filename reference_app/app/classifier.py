from app.models import AnalysisResult, RequestInput
from app.policy import apply_policy
from app.providers.base import ClassificationProvider


class RequestClassifier:
    def __init__(self, provider: ClassificationProvider) -> None:
        self.provider = provider

    async def analyze(self, request: RequestInput) -> AnalysisResult:
        raw_output = await self.provider.classify(request)
        safe_output = apply_policy(request, raw_output)
        return AnalysisResult(
            id_solicitud=request.id_solicitud,
            provider=self.provider.name,
            **safe_output.model_dump(),
        )
