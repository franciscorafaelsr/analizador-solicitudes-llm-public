import json
from collections.abc import Callable

from app.models import RequestInput
from app.prompt_builder import build_user_message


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

    assert json.loads(serialized)["descripcion"] == request.descripcion
