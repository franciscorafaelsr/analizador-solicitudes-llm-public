import pytest

from app.models import RawProviderResponse
from app.structured_output import (
    EmptyProviderResponseError,
    InvalidProviderJSONError,
    ProviderContractError,
    StructuredOutputAdapter,
)


def response(content: str) -> RawProviderResponse:
    return RawProviderResponse(content=content, input_tokens=10, output_tokens=5)


@pytest.mark.parametrize(
    ("content", "error_type"),
    [
        ("", EmptyProviderResponseError),
        ("not-json", InvalidProviderJSONError),
        ('texto {"categoria_sugerida":"Otro"}', InvalidProviderJSONError),
        ('{"categoria_sugerida":"Desconocida"}', ProviderContractError),
    ],
)
def test_untrusted_provider_output_is_rejected(
    content: str, error_type: type[ValueError]
) -> None:
    with pytest.raises(error_type):
        StructuredOutputAdapter().parse(response(content))


def test_extra_output_field_is_rejected() -> None:
    content = (
        '{"categoria_sugerida":"Otro","prioridad_sugerida":"Media",'
        '"sentimiento":"Neutral","resumen":"R","justificacion":"J",'
        '"extra":"forbidden"}'
    )

    with pytest.raises(ProviderContractError):
        StructuredOutputAdapter().parse(response(content))
