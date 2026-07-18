import csv
import io

from pydantic import ValidationError

from app.models import RequestInput

MAX_FILE_BYTES = 1 * 1024 * 1024
MAX_RECORDS = 10
REQUIRED_COLUMNS = {
    "id_solicitud",
    "cliente",
    "canal",
    "fecha",
    "descripcion",
    "producto",
    "ciudad",
}
OPTIONAL_COLUMNS = {"prioridad_manual", "comentarios_adicionales"}


class CSVValidationError(ValueError):
    pass


def read_csv(content: bytes) -> list[RequestInput]:
    if len(content) > MAX_FILE_BYTES:
        raise CSVValidationError("El archivo excede el límite de 1 MB.")

    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise CSVValidationError("El archivo debe usar codificación UTF-8.") from error

    reader = csv.DictReader(io.StringIO(text))
    columns = set(reader.fieldnames or [])
    missing = REQUIRED_COLUMNS - columns
    unknown = columns - REQUIRED_COLUMNS - OPTIONAL_COLUMNS
    if missing:
        raise CSVValidationError(
            f"Faltan columnas requeridas: {', '.join(sorted(missing))}."
        )
    if unknown:
        raise CSVValidationError(
            f"Columnas no reconocidas: {', '.join(sorted(unknown))}."
        )

    requests: list[RequestInput] = []
    for row_number, row in enumerate(reader, start=2):
        if len(requests) >= MAX_RECORDS:
            raise CSVValidationError("El archivo excede el límite de 10 registros.")
        cleaned = {key: value or "" for key, value in row.items()}
        if not cleaned.get("prioridad_manual"):
            cleaned["prioridad_manual"] = None
        try:
            requests.append(RequestInput.model_validate(cleaned))
        except ValidationError as error:
            raise CSVValidationError(
                f"El registro de la fila {row_number} no cumple el contrato."
            ) from error

    if not requests:
        raise CSVValidationError("El archivo no contiene registros.")
    return requests
