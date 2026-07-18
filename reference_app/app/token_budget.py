import json
import math

from app.models import RequestInput

BASELINE_SYSTEM_PROMPT = """Analiza integralmente la solicitud siguiente. Considera
todos sus metadatos, explica internamente cada decisión, clasifica categoría,
prioridad y sentimiento, enumera datos faltantes y produce una justificación
detallada. Devuelve todos los campos del contrato JSON sin texto adicional.
Repite la información relevante de la solicitud en el resumen para mantener
trazabilidad y utiliza exclusivamente los valores permitidos por el esquema."""


def estimate_tokens(text: str) -> int:
    """Provider-agnostic approximation; this is not an official token count."""
    return max(1, math.ceil(len(text.encode("utf-8")) / 4))


def estimate_prompt_tokens(*parts: str) -> int:
    return sum(estimate_tokens(part) for part in parts)


def baseline_prompt(request: RequestInput, output_schema: dict[str, object]) -> str:
    payload = request.model_dump(mode="json")
    return "\n".join(
        (
            BASELINE_SYSTEM_PROMPT,
            json.dumps(payload, ensure_ascii=False),
            json.dumps(output_schema, ensure_ascii=False),
        )
    )
