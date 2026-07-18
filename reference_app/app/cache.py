from dataclasses import dataclass

from app.models import AnalysisOutput


@dataclass(frozen=True)
class CachedResult:
    output: AnalysisOutput
    provider: str


class InMemoryResultCache:
    """Execution-scoped cache; intentionally not durable or distributed."""

    def __init__(self) -> None:
        self._items: dict[str, CachedResult] = {}

    def get(self, key: str) -> CachedResult | None:
        return self._items.get(key)

    def set(self, key: str, value: CachedResult) -> None:
        self._items[key] = value
