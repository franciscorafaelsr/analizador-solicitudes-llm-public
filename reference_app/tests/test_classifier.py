from collections.abc import Callable

import pytest

from app.classifier import RequestClassifier
from app.models import Category, RequestInput
from app.providers.mock_provider import MockClassificationProvider


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("description", "expected"),
    [
        ("Quiero cancelar y dar de baja la cuenta", Category.CANCELLATION),
        ("Necesito copia de la factura", Category.BILLING),
        ("Hay un error y no puedo acceder", Category.TECHNICAL_SUPPORT),
    ],
)
async def test_mock_provider_classifies_representative_categories(
    make_request: Callable[..., RequestInput],
    description: str,
    expected: Category,
) -> None:
    classifier = RequestClassifier(MockClassificationProvider())

    result = await classifier.analyze(make_request(descripcion=description))

    assert result.categoria_sugerida is expected
    assert result.provider == "mock-reference"
