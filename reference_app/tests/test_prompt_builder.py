import json
from collections.abc import Callable

from app.models import RequestInput
from app.normalization import normalize_text
from app.prompt_builder import build_prompt, build_user_message


def test_prompt_excludes_identity_fields(
    make_request: Callable[..., RequestInput],
) -> None:
    request = make_request(
        id_solicitud="SECRET-ID",
        cliente="Nombre que no debe viajar al modelo",
    )

    message = build_user_message(request)

    assert "SECRET-ID" not in message
    assert "Nombre que no debe viajar al modelo" not in message


def test_prompt_serializes_untrusted_data_as_json(
    make_request: Callable[..., RequestInput],
) -> None:
    request = make_request(descripcion='Texto con "comillas" y salto\nde línea')

    message = build_user_message(request)
    serialized = message.removeprefix("<untrusted_request_data>").removesuffix(
        "</untrusted_request_data>"
    )

    assert json.loads(serialized)["descripcion"] == normalize_text(request.descripcion)


def test_prompt_package_exposes_contract_and_estimate(
    make_request: Callable[..., RequestInput],
) -> None:
    package = build_prompt(make_request())

    assert package.prompt_version == "request-classifier-v4-reference"
    assert package.estimated_input_tokens > 0
    assert package.excluded_fields == ("id_solicitud", "cliente")
    assert "properties" in package.output_schema
