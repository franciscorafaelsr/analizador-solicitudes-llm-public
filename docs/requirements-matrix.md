# Matriz de cumplimiento

| Requisito | Evidencia pública | Estado |
|---|---|---|
| Live demo visible | README y arquitectura | Cumple |
| Backend evaluable | `reference_app/` y OpenAPI | Cumple como referencia acotada |
| Docker reproducible | Dockerfile y Compose de ejemplo | Cumple |
| CI | Workflow de lint, tests y build | Cumple |
| Clasificación estructurada | Prompt y output schema | Cumple |
| Categoría/prioridad/sentimiento | Prompt v4 | Cumple |
| Revisión humana | Prompt, esquema y metodología | Cumple |
| CSV y límites | Input schema y ejemplo | Cumple en demo |
| Multi-proveedor | Model routing | Cumple con variabilidad externa |
| Ahorro de tokens | Token management | Cumple conceptualmente |
| Caché y deduplicación | Metodología y pseudocódigo | Parcial; requiere auditoría continua |
| Seguridad frente a inyección | Security y casos adversariales | Cumple en profundidad defensiva |
| Autenticación del demo | Security | Parcial; CAPTCHA pendiente |
| Evaluación reproducible | Dataset sintético y metodología | Muestra limitada |
| Secret scanning | Registro de release | Cumple para historial limpio |
| Licencia restrictiva | LICENSE y NOTICE | Cumple |
| Implementación privada no publicada | Separación explícita del showcase | Cumple |

La matriz diferencia explícitamente evidencia, limitaciones y trabajo pendiente;
no sustituye una auditoría independiente.
