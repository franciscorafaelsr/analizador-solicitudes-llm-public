import pytest
from pydantic import ValidationError

from app.models import AnalysisOutput


def test_output_rejects_unknown_category() -> None:
    with pytest.raises(ValidationError):
        AnalysisOutput.model_validate(
            {
                "categoria_sugerida": "Categoría inventada",
                "prioridad_sugerida": "Media",
                "sentimiento": "Neutral",
                "resumen": "Resumen",
                "datos_faltantes": [],
                "requiere_revision_humana": False,
                "motivos_revision": [],
                "justificacion": "Prueba",
            }
        )


def test_output_rejects_extra_fields() -> None:
    with pytest.raises(ValidationError, match="extra_forbidden"):
        AnalysisOutput.model_validate(
            {
                "categoria_sugerida": "Otro",
                "prioridad_sugerida": "Media",
                "sentimiento": "Neutral",
                "resumen": "Resumen",
                "justificacion": "Prueba",
                "campo_inventado": "no permitido",
            }
        )
