import json

from pydantic import ValidationError

from app.models import AnalysisOutput, RawProviderResponse


class StructuredOutputError(ValueError):
    """Base error for untrusted provider output."""


class EmptyProviderResponseError(StructuredOutputError):
    pass


class InvalidProviderJSONError(StructuredOutputError):
    pass


class ProviderContractError(StructuredOutputError):
    pass


class StructuredOutputAdapter:
    def parse(self, response: RawProviderResponse) -> AnalysisOutput:
        if not response.content.strip():
            raise EmptyProviderResponseError(
                "El proveedor devolvió una respuesta vacía."
            )
        try:
            return AnalysisOutput.model_validate_json(response.content)
        except json.JSONDecodeError as error:
            raise InvalidProviderJSONError(
                "El proveedor no devolvió un documento JSON válido."
            ) from error
        except ValidationError as error:
            if any(item["type"] == "json_invalid" for item in error.errors()):
                raise InvalidProviderJSONError(
                    "El proveedor no devolvió un documento JSON válido."
                ) from error
            raise ProviderContractError(
                "La respuesta JSON del proveedor no cumple el contrato."
            ) from error
