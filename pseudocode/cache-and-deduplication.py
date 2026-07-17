"""Pseudocódigo documental de caché y deduplicación segura."""


def cache_identity(request):
    return stable_hash(
        normalize(request.cliente),
        normalize(request.producto),
        normalize_preserving_negations(request.descripcion),
        normalize_preserving_negations(request.comentarios_adicionales),
        request.prioridad_manual,
        PROMPT_VERSION,
        SCHEMA_VERSION,
        POLICY_VERSION,
    )


def duplicate_relation(current, previous):
    if current.id_solicitud == previous.id_solicitud:
        return "duplicate_id"
    if exact_business_content(current) == exact_business_content(previous):
        return "duplicate_exact_content"
    if similarity(current, previous) >= REVIEW_THRESHOLD:
        return "possible_near_duplicate"
    return None


def may_reuse(relation, request, result):
    if relation == "possible_near_duplicate":
        return False
    if request.has_injection_signal or request.was_truncated:
        return False
    if not result.schema_valid or not result.policy_applied:
        return False
    return relation in {"duplicate_id", "duplicate_exact_content"}
