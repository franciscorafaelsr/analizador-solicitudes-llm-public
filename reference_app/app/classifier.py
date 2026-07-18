from app.cache import CachedResult, InMemoryResultCache
from app.deduplication import DeduplicationTracker, cache_key
from app.models import (
    AnalysisResult,
    EfficiencyMetrics,
    PromptPackage,
    RequestInput,
)
from app.normalization import normalize_for_prompt
from app.policy import apply_policy, has_prompt_injection
from app.prompt_builder import build_prompt
from app.providers.base import ClassificationProvider
from app.structured_output import StructuredOutputAdapter
from app.token_budget import baseline_prompt, estimate_tokens


class AnalysisSession:
    def __init__(self) -> None:
        self.cache = InMemoryResultCache()
        self.duplicates = DeduplicationTracker()
        self.classifications_executed = 0


class RequestClassifier:
    def __init__(
        self,
        provider: ClassificationProvider,
        adapter: StructuredOutputAdapter | None = None,
    ) -> None:
        self.provider = provider
        self.adapter = adapter or StructuredOutputAdapter()

    async def analyze(
        self,
        request: RequestInput,
        session: AnalysisSession | None = None,
    ) -> AnalysisResult:
        active_session = session or AnalysisSession()
        normalized = normalize_for_prompt(request)
        duplicate = active_session.duplicates.inspect(normalized)
        prompt = build_prompt(request)
        baseline_tokens = self._baseline_tokens(request, prompt)
        optimized_tokens = prompt.estimated_input_tokens
        key = cache_key(request)
        injection = has_prompt_injection(request)
        cache_allowed = not injection and duplicate.kind != "possible_near_duplicate"
        cached = active_session.cache.get(key) if cache_allowed else None

        if cached is not None:
            output = cached.output
            provider_name = cached.provider
        else:
            raw_response = await self.provider.classify(prompt)
            output = self.adapter.parse(raw_response)
            output = apply_policy(request, output)
            if duplicate.kind == "possible_near_duplicate":
                reasons = [*output.motivos_revision, "possible_near_duplicate"]
                output = output.model_copy(
                    update={
                        "requiere_revision_humana": True,
                        "motivos_revision": list(dict.fromkeys(reasons)),
                    }
                )
            provider_name = self.provider.name
            active_session.classifications_executed += 1
            if cache_allowed and not output.requiere_revision_humana:
                active_session.cache.set(key, CachedResult(output, provider_name))

        active_session.duplicates.add(normalized)
        cache_hit = cached is not None
        return AnalysisResult(
            id_solicitud=request.id_solicitud,
            provider=provider_name,
            prompt_version=prompt.prompt_version,
            duplicate_kind=duplicate.kind,
            duplicate_similarity=duplicate.similarity,
            efficiency=EfficiencyMetrics(
                prompt_version=prompt.prompt_version,
                baseline_tokens_estimated=baseline_tokens,
                optimized_tokens_estimated=optimized_tokens,
                tokens_saved_by_prompt=max(0, baseline_tokens - optimized_tokens),
                cache_hit=cache_hit,
                duplicate_result_reused=cache_hit
                and duplicate.kind in {"duplicate_id", "duplicate_exact_content"},
                calls_avoided=int(cache_hit),
                tokens_avoided=optimized_tokens if cache_hit else 0,
            ),
            **output.model_dump(),
        )

    @staticmethod
    def _baseline_tokens(request: RequestInput, prompt: PromptPackage) -> int:
        return estimate_tokens(baseline_prompt(request, prompt.output_schema))
