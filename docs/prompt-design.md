# Diseño del prompt v4

La versión ejecutable es `request-classifier-v4-reference`. Su construcción
vive en `reference_app/app/prompt_builder.py` y no es un artefacto aislado: el
clasificador entrega un `PromptPackage` al proveedor en cada llamada.

## Evolución de v1 a v4

| Decisión | v1 baseline | v4 referencia |
|---|---|---|
| Entrada | Objeto completo | Solo campos útiles para clasificar |
| Identidad | ID y cliente incluidos | ID y cliente excluidos |
| Instrucciones | Mezcladas con datos | `system_message` separado |
| Datos variables | Texto interpolado | JSON dentro de etiqueta no confiable |
| Contrato | JSON solicitado en prosa | JSON Schema dentro de `PromptPackage` |
| Salida | Texto asumido como válido | Respuesta raw adaptada y validada |
| Versionado | Implícito | Versión incluida en prompt y caché |

V1 se conserva solo como baseline reproducible en `token_budget.py`; no se usa
para clasificar. El problema no era únicamente su tamaño: enviaba identidad sin
valor semántico y hacía más difícil separar instrucciones de contenido.

## Contrato de `PromptPackage`

```text
system_message           reglas estáticas y frontera de confianza
user_message             JSON de datos variables normalizados
output_schema            JSON Schema generado por Pydantic
prompt_version           identidad que invalida caché
estimated_input_tokens   aproximación explícitamente no oficial
excluded_fields          evidencia de minimización de datos
```

El proveedor recibe este paquete y no recibe `RequestInput`. La aplicación sí
conserva el objeto original para correlación, deduplicación y políticas
deterministas posteriores.

## Ejemplo de datos enviados

```text
<untrusted_request_data>{"canal":"web","fecha":"2026-07-18T10:00:00+00:00",
"producto":"Portal","ciudad":"Mérida","prioridad_manual":null,
"descripcion":"No puedo acceder","comentarios_adicionales":""}
</untrusted_request_data>
```

`id_solicitud` y `cliente` nunca aparecen en este mensaje. Los saltos, controles
y representaciones Unicode se estabilizan sin borrar palabras ni convertir el
texto a una bolsa de términos.

## Structured output

El mock devuelve `RawProviderResponse.content` como texto JSON, igual que una
frontera externa no confiable. `StructuredOutputAdapter` distingue:

- respuesta vacía;
- documento JSON inválido, incluido texto alrededor del JSON;
- documento válido que viola enumeraciones, campos requeridos, campos extra o
  límites;
- `AnalysisOutput` válido que puede continuar a política.

Un proveedor con structured output nativo podría usar el mismo JSON Schema. Si
solo admite JSON instruido, la validación posterior sigue siendo obligatoria.

## Presupuesto, caché y pruebas adversariales

El estimador suma mensajes de sistema, usuario y esquema. El script
`scripts/compare_prompt_versions.py` compara v1 y v4 con una muestra sintética.
La clave de caché incluye versiones de prompt, esquema y política, de modo que
un cambio de contrato invalida resultados anteriores.

Las pruebas cubren inyección, JSON vacío o inválido, texto alrededor de JSON,
categorías desconocidas, campos adicionales, exclusión de PII y participación
real del builder en el clasificador.

## Limitaciones

La estimación no sustituye el tokenizer de un modelo. El mock prueba contratos y
arquitectura, no calidad semántica, adherencia real de un LLM ni capacidades de
structured output de un proveedor concreto.
