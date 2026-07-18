# Gestión de tokens

La referencia separa dos fuentes de ahorro y evita sumarlas de forma ambigua:

1. **Optimización del prompt:** diferencia estimada entre baseline y v4.
2. **Evitación de llamada:** tokens optimizados que no se envían por una
   reutilización segura.

## Estimador

`token_budget.py` aproxima un token por cada cuatro bytes UTF-8 y redondea cada
componente. Es deliberadamente simple, proveedor-agnóstico y se etiqueta como
estimación; no es un conteo oficial ni una factura.

Por registro se exponen:

- `baseline_tokens_estimated`;
- `optimized_tokens_estimated`;
- `tokens_saved_by_prompt`;
- `cache_hit` y `duplicate_result_reused`;
- `calls_avoided` y `tokens_avoided`.

Por archivo se agregan clasificaciones ejecutadas, llamadas evitadas,
duplicados exactos, near duplicates, entrada estimada realmente enviada y
porcentaje aproximado ahorrado frente al baseline de todos los registros.

## Reducción de entrada y salida

- Se excluyen identidad y metadatos sin valor para clasificar.
- Las reglas estáticas se separan de los datos variables.
- El esquema limita resumen a 150 y justificación a 600 caracteres.
- No se solicita cadena de pensamiento.
- Archivos inválidos se rechazan antes de construir prompts.

## Cuándo se evita una llamada

Solo una clave exacta ya validada puede reutilizarse. Cambios en cliente,
producto, descripción, comentarios, prioridad manual o versiones producen otra
clave. Inyecciones, near duplicates, resultados inválidos y resultados sujetos
a revisión no ingresan a la caché.

Las cifras vigentes y su comando de reproducción están en
[token-optimization-report.md](token-optimization-report.md).
