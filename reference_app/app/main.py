from typing import Annotated

from fastapi import FastAPI, File, HTTPException, UploadFile, status

from app.classifier import RequestClassifier
from app.csv_reader import MAX_FILE_BYTES, CSVValidationError, read_csv
from app.models import AnalysisResult, FileAnalysisResponse, RequestInput
from app.providers.mock_provider import MockClassificationProvider

app = FastAPI(
    title="Analizador de Solicitudes — Reference API",
    description=(
        "Implementación mínima y determinista para evaluación técnica. "
        "No utiliza proveedores LLM reales."
    ),
    version="1.0.0-reference",
)
classifier = RequestClassifier(MockClassificationProvider())


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "ok", "provider": "mock-reference"}


@app.post("/analyze", response_model=AnalysisResult, tags=["analysis"])
async def analyze(request: RequestInput) -> AnalysisResult:
    return await classifier.analyze(request)


@app.post("/analyze-file", response_model=FileAnalysisResponse, tags=["analysis"])
async def analyze_file(
    file: Annotated[
        UploadFile,
        File(description="CSV UTF-8 de hasta 1 MB y 10 registros"),
    ],
) -> FileAnalysisResponse:
    content = await file.read(MAX_FILE_BYTES + 1)
    try:
        requests = read_csv(content)
    except CSVValidationError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    results = [await classifier.analyze(request) for request in requests]
    return FileAnalysisResponse(total_records=len(results), results=results)
