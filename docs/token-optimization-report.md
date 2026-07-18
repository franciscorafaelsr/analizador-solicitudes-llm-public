# Reporte reproducible de optimización de tokens

Este reporte se genera con `python scripts/compare_prompt_versions.py` sobre una
solicitud completamente sintética. El estimador es aproximado y agnóstico del
proveedor; **no representa el conteo oficial de ningún modelo**.

| Versión | Caracteres | Tokens aproximados | Campos de identidad |
|---|---:|---:|---|
| Prompt v1 baseline | 2071 | 522 | Incluidos |
| Prompt v4 referencia | 1919 | 484 | Excluidos |

| Evidencia | Resultado generado |
|---|---:|
| Tokens aproximados ahorrados por prompt | 38 |
| Ahorro aproximado | 7.3 % |
| Campos excluidos | id_solicitud, cliente |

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
