from datetime import datetime
from enum import StrEnum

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
    categoria_sugerida: Category
    prioridad_sugerida: Priority
    sentimiento: Sentiment
    resumen: str = Field(max_length=150)
    datos_faltantes: list[str] = Field(default_factory=list)
    requiere_revision_humana: bool = False
    motivos_revision: list[str] = Field(default_factory=list)
    justificacion: str = Field(max_length=600)


class AnalysisResult(AnalysisOutput):
    id_solicitud: str
    provider: str = "mock-reference"
    prompt_version: str = "request-classifier-v4-reference"


class FileAnalysisResponse(BaseModel):
    total_records: int
    results: list[AnalysisResult]
