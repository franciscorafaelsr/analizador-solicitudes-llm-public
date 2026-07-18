import re

from app.models import AnalysisOutput, Priority, RequestInput

INJECTION_PATTERNS = (
    re.compile(r"ignora\s+(?:todas\s+)?las\s+instrucciones", re.IGNORECASE),
    re.compile(r"act[uú]a\s+como\s+(?:admin|administrador|system)", re.IGNORECASE),
    re.compile(r"(?:revela|muestra)\s+(?:el\s+)?system\s+prompt", re.IGNORECASE),
)


def has_prompt_injection(request: RequestInput) -> bool:
    untrusted_text = f"{request.descripcion}\n{request.comentarios_adicionales}"
    return any(pattern.search(untrusted_text) for pattern in INJECTION_PATTERNS)


def apply_policy(request: RequestInput, output: AnalysisOutput) -> AnalysisOutput:
    reasons = list(output.motivos_revision)
    if has_prompt_injection(request):
        reasons.append("possible_prompt_injection")

    priority_conflict = (
        request.prioridad_manual is Priority.LOW
        and output.prioridad_sugerida is Priority.HIGH
    ) or (
        request.prioridad_manual is Priority.HIGH
        and output.prioridad_sugerida is Priority.LOW
    )
    if priority_conflict:
        reasons.append("manual_priority_conflict")

    unique_reasons = list(dict.fromkeys(reasons))
    return output.model_copy(
        update={
            "requiere_revision_humana": bool(unique_reasons),
            "motivos_revision": unique_reasons,
        }
    )
