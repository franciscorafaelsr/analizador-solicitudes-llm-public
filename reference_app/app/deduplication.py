import hashlib
import json
from dataclasses import dataclass
from difflib import SequenceMatcher
from typing import Literal

from app.models import RequestInput
from app.normalization import NormalizedRequest, canonicalize

PROMPT_VERSION = "request-classifier-v4-reference"
SCHEMA_VERSION = "analysis-output-v1"
POLICY_VERSION = "reference-policy-v1"
NEAR_DUPLICATE_THRESHOLD = 0.88
DuplicateKind = Literal[
    "unique",
    "duplicate_id",
    "duplicate_exact_content",
    "possible_near_duplicate",
]


def _digest(parts: tuple[str, ...]) -> str:
    encoded = json.dumps(parts, ensure_ascii=False, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def exact_content_fingerprint(request: RequestInput) -> str:
    return _digest(
        (
            canonicalize(request.cliente),
            canonicalize(request.producto),
            canonicalize(request.descripcion),
        )
    )


def cache_key(request: RequestInput) -> str:
    return _digest(
        (
            canonicalize(request.cliente),
            canonicalize(request.producto),
            canonicalize(request.descripcion),
            canonicalize(request.comentarios_adicionales),
            request.prioridad_manual.value if request.prioridad_manual else "",
            PROMPT_VERSION,
            SCHEMA_VERSION,
            POLICY_VERSION,
        )
    )


@dataclass(frozen=True)
class DuplicateEvidence:
    kind: DuplicateKind
    similarity: float | None = None
    related_request_id: str | None = None


class DeduplicationTracker:
    def __init__(self) -> None:
        self._by_id: dict[str, NormalizedRequest] = {}
        self._by_exact: dict[str, NormalizedRequest] = {}
        self._records: list[NormalizedRequest] = []

    def inspect(self, candidate: NormalizedRequest) -> DuplicateEvidence:
        request = candidate.original
        if previous := self._by_id.get(request.id_solicitud):
            return DuplicateEvidence(
                "duplicate_id", 1.0, previous.original.id_solicitud
            )

        fingerprint = exact_content_fingerprint(request)
        if previous := self._by_exact.get(fingerprint):
            return DuplicateEvidence(
                "duplicate_exact_content", 1.0, previous.original.id_solicitud
            )

        canonical_description = canonicalize(candidate.descripcion)
        best_similarity = 0.0
        best_id: str | None = None
        for previous in self._records:
            if canonicalize(previous.cliente) != canonicalize(candidate.cliente):
                continue
            if canonicalize(previous.producto) != canonicalize(candidate.producto):
                continue
            similarity = SequenceMatcher(
                None,
                canonicalize(previous.descripcion),
                canonical_description,
                autojunk=False,
            ).ratio()
            if similarity > best_similarity:
                best_similarity = similarity
                best_id = previous.original.id_solicitud

        if best_similarity >= NEAR_DUPLICATE_THRESHOLD:
            return DuplicateEvidence(
                "possible_near_duplicate", round(best_similarity, 4), best_id
            )
        return DuplicateEvidence("unique")

    def add(self, request: NormalizedRequest) -> None:
        self._by_id.setdefault(request.original.id_solicitud, request)
        self._by_exact.setdefault(exact_content_fingerprint(request.original), request)
        self._records.append(request)
