# Gestión de tokens

## Reducción de entrada

- Se omiten identidad, nombre de archivo y metadatos sin valor semántico.
- Las reglas estáticas se mantienen estables para favorecer el prompt caching
  cuando el proveedor lo soporte.
- Se aplican límites de longitud antes de construir el prompt.

## Reducción de salida

El esquema pide un resumen de máximo 150 caracteres, listas acotadas y una
justificación breve. No se solicita cadena de pensamiento.

## Evitación de llamadas

- Archivos inválidos se rechazan antes de clasificación.
- Duplicados exactos elegibles pueden reutilizar un resultado seguro.
- Caché válida evita llamadas repetidas bajo las mismas versiones.
- Circuit breakers evitan insistir en un proveedor degradado.

## Contabilidad

Por registro se conservan tokens de entrada, salida y total, latencia y
proveedor. El resumen agrega llamadas evitadas, tokens evitados y cache hits.
Los costos son estimaciones configurables, no facturas oficiales.
