from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
VALID_REQUEST = {
    "id_solicitud": "API-001",
    "cliente": "Cliente Sintético",
    "canal": "web",
    "fecha": "2026-07-18T10:00:00Z",
    "descripcion": "No puedo acceder al portal",
    "producto": "Portal",
    "ciudad": "Mérida",
}


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "provider": "mock-reference"}


def test_analyze_returns_structured_json() -> None:
    response = client.post("/analyze", json=VALID_REQUEST)

    assert response.status_code == 200
    payload = response.json()
    assert payload["id_solicitud"] == "API-001"
    assert payload["categoria_sugerida"] == "Soporte técnico"
    assert payload["prioridad_sugerida"] == "Alta"


def test_analyze_file_returns_results() -> None:
    content = (
        "id_solicitud,cliente,canal,fecha,descripcion,producto,ciudad\n"
        "CSV-1,Cliente A,email,2026-07-18T10:00:00Z,"
        "Necesito una factura,Facturación,Mérida\n"
    ).encode()

    response = client.post(
        "/analyze-file",
        files={"file": ("requests.csv", content, "text/csv")},
    )

    assert response.status_code == 200
    assert response.json()["total_records"] == 1
    assert response.json()["results"][0]["categoria_sugerida"] == "Facturación"
    assert response.json()["efficiency"]["classifications_executed"] == 1


def test_file_summary_reports_calls_avoided() -> None:
    content = (
        "id_solicitud,cliente,canal,fecha,descripcion,producto,ciudad\n"
        "CSV-1,Cliente A,email,2026-07-18T10:00:00Z,"
        "Necesito una factura,Facturación,Mérida\n"
        "CSV-2,Cliente A,email,2026-07-18T10:00:00Z,"
        "Necesito una factura,Facturación,Mérida\n"
    ).encode()

    response = client.post(
        "/analyze-file",
        files={"file": ("requests.csv", content, "text/csv")},
    )

    assert response.status_code == 200
    summary = response.json()["efficiency"]
    assert summary["classifications_executed"] == 1
    assert summary["calls_avoided"] == 1
    assert summary["exact_duplicates"] == 1
    assert summary["estimated_tokens_saved"] > 0
