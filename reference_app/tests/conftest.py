from collections.abc import Callable

import pytest

from app.models import RequestInput


@pytest.fixture
def make_request() -> Callable[..., RequestInput]:
    def factory(**overrides: object) -> RequestInput:
        data: dict[str, object] = {
            "id_solicitud": "REF-001",
            "cliente": "Cliente Sintético",
            "canal": "email",
            "fecha": "2026-07-18T10:00:00Z",
            "descripcion": "Necesito información del servicio",
            "producto": "Portal",
            "ciudad": "Mérida",
            "prioridad_manual": None,
            "comentarios_adicionales": "",
        }
        data.update(overrides)
        return RequestInput.model_validate(data)

    return factory
