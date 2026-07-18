#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT / "reference_app"))

from app.models import RequestInput  # noqa: E402
from app.prompt_builder import build_prompt  # noqa: E402
from app.token_budget import baseline_prompt, estimate_tokens  # noqa: E402


def sample_request() -> RequestInput:
    return RequestInput.model_validate(
        {
            "id_solicitud": "SYNTHETIC-001",
            "cliente": "Cliente completamente sintético",
            "canal": "email",
            "fecha": "2026-07-18T10:00:00Z",
            "descripcion": (
                "No puedo acceder al portal desde esta mañana y necesito "
                "recuperar el servicio para continuar una operación de prueba."
            ),
            "producto": "Portal de ejemplo",
            "ciudad": "Mérida",
            "prioridad_manual": "Alta",
            "comentarios_adicionales": "Caso sintético para comparación reproducible.",
        }
    )


def measurements() -> dict[str, object]:
    request = sample_request()
    optimized = build_prompt(request)
    optimized_text = "\n".join(
        (
            optimized.system_message,
            optimized.user_message,
            json.dumps(optimized.output_schema, ensure_ascii=False),
        )
    )
    baseline_text = baseline_prompt(request, optimized.output_schema)
    baseline_tokens = estimate_tokens(baseline_text)
    optimized_tokens = optimized.estimated_input_tokens
    saved = max(0, baseline_tokens - optimized_tokens)
    return {
        "baseline_characters": len(baseline_text),
        "optimized_characters": len(optimized_text),
        "baseline_tokens_estimated": baseline_tokens,
        "optimized_tokens_estimated": optimized_tokens,
        "tokens_saved_estimated": saved,
        "savings_percentage": round(saved * 100 / baseline_tokens, 1),
        "excluded_fields": list(optimized.excluded_fields),
        "estimator": "UTF-8 bytes / 4, rounded up per prompt component",
    }


def markdown_report(data: dict[str, object]) -> str:
    return f"""# Reporte reproducible de optimización de tokens

Este reporte se genera con `python scripts/compare_prompt_versions.py` sobre una
solicitud completamente sintética. El estimador es aproximado y agnóstico del
proveedor; **no representa el conteo oficial de ningún modelo**.

| Versión | Caracteres | Tokens aproximados | Campos de identidad |
|---|---:|---:|---|
| Prompt v1 baseline | {data['baseline_characters']} | {data['baseline_tokens_estimated']} | Incluidos |
| Prompt v4 referencia | {data['optimized_characters']} | {data['optimized_tokens_estimated']} | Excluidos |

| Evidencia | Resultado generado |
|---|---:|
| Tokens aproximados ahorrados por prompt | {data['tokens_saved_estimated']} |
| Ahorro aproximado | {data['savings_percentage']} % |
| Campos excluidos | {', '.join(data['excluded_fields'])} |

La evitación de llamadas se mide durante `/analyze-file`: un duplicado exacto
elegible reduce dos solicitudes a una clasificación; un near duplicate, una
inyección o una clave con prioridad/comentarios distintos no evita la llamada.

## Reproducir

```bash
python scripts/compare_prompt_versions.py --format json
python scripts/compare_prompt_versions.py --write-doc docs/token-optimization-report.md
```

La salida depende del prompt, esquema y muestra versionados; por eso el reporte
se regenera en vez de mantener cifras manuales.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--write-doc", type=Path)
    args = parser.parse_args()
    data = measurements()
    output = (
        json.dumps(data, ensure_ascii=False, indent=2)
        if args.format == "json"
        else markdown_report(data)
    )
    if args.write_doc:
        args.write_doc.write_text(markdown_report(data), encoding="utf-8")
    else:
        print(output)


if __name__ == "__main__":
    main()
