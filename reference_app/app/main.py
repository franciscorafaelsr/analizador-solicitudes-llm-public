from typing import Annotated

from fastapi import FastAPI, File, HTTPException, UploadFile, status

from app.classifier import AnalysisSession, RequestClassifier
from app.csv_reader import MAX_FILE_BYTES, CSVValidationError, read_csv
from app.models import (
    AnalysisResult,
    FileAnalysisResponse,
    FileEfficiencySummary,
    RequestInput,
)
from app.providers.mock_provider import MockClassificationProvider

app = FastAPI(
    title="Analizador de Solicitudes — Reference API",
    description=(
        "Implementación mínima y determinista para evaluación técnica. "
        "No utiliza proveedores LLM reales."
    ),
    version="2.0.0-reference",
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

    session = AnalysisSession()
    results = [await classifier.analyze(request, session) for request in requests]
    baseline_total = sum(
        result.efficiency.baseline_tokens_estimated for result in results
    )
    actual_input = sum(
        result.efficiency.optimized_tokens_estimated
        for result in results
        if not result.efficiency.cache_hit
    )
    tokens_saved = max(0, baseline_total - actual_input)
    savings_percentage = (
        round(tokens_saved * 100 / baseline_total, 1) if baseline_total else 0.0
    )
    summary = FileEfficiencySummary(
        total_records=len(results),
        classifications_executed=session.classifications_executed,
        calls_avoided=sum(result.efficiency.calls_avoided for result in results),
        exact_duplicates=sum(
            result.duplicate_kind == "duplicate_exact_content" for result in results
        ),
        near_duplicates=sum(
            result.duplicate_kind == "possible_near_duplicate" for result in results
        ),
        estimated_input_tokens=actual_input,
        estimated_tokens_saved=tokens_saved,
        estimated_savings_percentage=savings_percentage,
    )
    return FileAnalysisResponse(
        total_records=len(results), efficiency=summary, results=results
    )
