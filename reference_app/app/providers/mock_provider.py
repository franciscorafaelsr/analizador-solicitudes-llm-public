from app.models import AnalysisOutput, Category, Priority, RequestInput, Sentiment


class MockClassificationProvider:
    """Deterministic provider for architecture tests, not an LLM quality proxy."""

    name = "mock-reference"

    async def classify(self, request: RequestInput) -> AnalysisOutput:
        text = f"{request.descripcion} {request.comentarios_adicionales}".lower()

        category = self._category(text)
        priority = self._priority(text)
        sentiment = self._sentiment(text)
        return AnalysisOutput(
            categoria_sugerida=category,
            prioridad_sugerida=priority,
            sentimiento=sentiment,
            resumen=request.descripcion[:150],
            datos_faltantes=[],
            requiere_revision_humana=False,
            motivos_revision=[],
            justificacion=(
                "Clasificación determinista del proveedor de referencia; "
                "no representa una inferencia LLM."
            ),
        )

    @staticmethod
    def _category(text: str) -> Category:
        if any(term in text for term in ("cancelar", "dar de baja", "cerrar cuenta")):
            return Category.CANCELLATION
        if any(term in text for term in ("factura", "cobro", "reembolso")):
            return Category.BILLING
        if any(term in text for term in ("error", "no puedo acceder", "caída")):
            return Category.TECHNICAL_SUPPORT
        if any(term in text for term in ("queja", "reclamo", "mal servicio")):
            return Category.COMPLAINT
        if any(term in text for term in ("cotización", "comprar", "ventas")):
            return Category.SALES
        if any(term in text for term in ("actualizar", "cambiar domicilio")):
            return Category.DATA_UPDATE
        return Category.OTHER

    @staticmethod
    def _priority(text: str) -> Priority:
        if any(term in text for term in ("urgente", "bloqueado", "no puedo acceder")):
            return Priority.HIGH
        if any(term in text for term in ("información", "copia", "actualizar")):
            return Priority.LOW
        return Priority.MEDIUM

    @staticmethod
    def _sentiment(text: str) -> Sentiment:
        if any(term in text for term in ("frustrado", "enojado", "pésimo")):
            return Sentiment.NEGATIVE
        if any(term in text for term in ("gracias", "excelente", "satisfecho")):
            return Sentiment.POSITIVE
        return Sentiment.NEUTRAL
