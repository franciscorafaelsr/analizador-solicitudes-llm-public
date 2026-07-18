import pytest

from app.csv_reader import CSVValidationError, read_csv


def test_valid_csv_is_accepted() -> None:
    content = (
        "id_solicitud,cliente,canal,fecha,descripcion,producto,ciudad\n"
        "REF-1,Cliente A,email,2026-07-18T10:00:00Z,"
        "No puedo acceder,Portal,Mérida\n"
    ).encode()

    rows = read_csv(content)

    assert len(rows) == 1
    assert rows[0].id_solicitud == "REF-1"


def test_missing_required_column_is_rejected() -> None:
    content = b"id_solicitud,cliente\nREF-1,Cliente A\n"

    with pytest.raises(CSVValidationError, match="Faltan columnas requeridas"):
        read_csv(content)
