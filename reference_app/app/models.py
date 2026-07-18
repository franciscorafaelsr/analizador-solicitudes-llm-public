from datetime import datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Category(StrEnum):
    TECHNICAL_SUPPORT = "Soporte técnico"
    BILLING = "Facturación"
    CANCELLATION = "Cancelación"
    COMPLAINT = "Queja"
    SALES = "Solicitud comercial"
    DATA_UPDATE = "Actualización de datos"
    OTHER = "Otro"


class Priority(StrEnum):
    HIGH = "Alta"
    MEDIUM = "Media"
    LOW = "Baja"


class Sentiment(StrEnum):
    POSITIVE = "Positivo"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negativo"
    MIXED = "Mixto"


class RequestInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    id_solicitud: str = Field(min_length=1, max_length=100)
    cliente: str = Field(min_length=1, max_length=200)
    canal: str = Field(min_length=1, max_length=50)
    fecha: datetime
    descripcion: str = Field(min_length=1, max_length=8_000)
    producto: str = Field(min_length=1, max_length=200)
    ciudad: str = Field(min_length=1, max_length=100)
    prioridad_manual: Priority | None = None
    comentarios_adicionales: str = Field(default="", max_length=4_000)


class AnalysisOutput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    categoria_sugerida: Category
    prioridad_sugerida: Priority
    sentimiento: Sentiment
    resumen: str = Field(max_length=150)
    datos_faltantes: list[str] = Field(default_factory=list, max_length=20)
    requiere_revision_humana: bool = False
    motivos_revision: list[str] = Field(default_factory=list, max_length=20)
    justificacion: str = Field(max_length=600)


class PromptPackage(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    system_message: str
    user_message: str
    output_schema: dict[str, object]
    prompt_version: str
    estimated_input_tokens: int = Field(ge=1)
    excluded_fields: tuple[str, ...]


class RawProviderResponse(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    content: str
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)


class EfficiencyMetrics(BaseModel):
    prompt_version: str
    baseline_tokens_estimated: int = Field(ge=0)
    optimized_tokens_estimated: int = Field(ge=0)
    tokens_saved_by_prompt: int = Field(ge=0)
    cache_hit: bool = False
    duplicate_result_reused: bool = False
    calls_avoided: int = Field(default=0, ge=0)
    tokens_avoided: int = Field(default=0, ge=0)


class AnalysisResult(AnalysisOutput):
    id_solicitud: str
    provider: str = "mock-reference"
    prompt_version: str = "request-classifier-v4-reference"
    duplicate_kind: Literal[
        "unique",
        "duplicate_id",
        "duplicate_exact_content",
        "possible_near_duplicate",
    ] = "unique"
    duplicate_similarity: float | None = Field(default=None, ge=0, le=1)
    efficiency: EfficiencyMetrics


class FileEfficiencySummary(BaseModel):
    total_records: int = Field(ge=0)
    classifications_executed: int = Field(ge=0)
    calls_avoided: int = Field(ge=0)
    exact_duplicates: int = Field(ge=0)
    near_duplicates: int = Field(ge=0)
    estimated_input_tokens: int = Field(ge=0)
    estimated_tokens_saved: int = Field(ge=0)
    estimated_savings_percentage: float = Field(ge=0, le=100)


class FileAnalysisResponse(BaseModel):
    total_records: int
    efficiency: FileEfficiencySummary
    results: list[AnalysisResult]
