# Deduplicación y caché

La implementación usa una caché en memoria nueva para cada `/analyze-file`. No
persiste datos ni pretende sustituir Redis, SQLite o una estrategia distribuida.

## Representaciones y fingerprints

La canonicalización aplica NFKC, espacios estables y `casefold`; no elimina
palabras. El fingerprint de contenido exacto exige igualdad de:

- cliente;
- producto;
- descripción.

La clave de reutilización es más estricta: añade comentarios, prioridad manual
y versiones de prompt, esquema y política. Dos filas pueden ser duplicados de
contenido y aun así requerir dos llamadas porque su contexto cambió.

## Decisiones

| Señal | Evidencia | ¿Reutiliza? | Acción |
|---|---|---:|---|
| `duplicate_id` | ID visto previamente | Solo si coincide la clave completa | Marcar |
| `duplicate_exact_content` | Fingerprint exacto | Sí, si el resultado es seguro | Exponer cache hit |
| `possible_near_duplicate` | Misma entidad/producto y similitud ≥ 0.88 | Nunca | Clasificar y revisar |

Ejemplo: “Quiero cancelar” y “No quiero cancelar” producen fingerprints
distintos. Borrar “no” sería un falso positivo peligroso.

## Casos excluidos de caché

- señales de prompt injection;
- near duplicates;
- salida vacía, JSON inválido o contrato inválido;
- entrada truncada (la referencia rechaza por límites en lugar de truncar);
- resultado que requiere revisión humana.

La caché solo se escribe después de Pydantic y de la política determinista. Un
hit reutiliza el resultado seguro, pero conserva el nuevo `id_solicitud` y
genera métricas propias.

## Riesgos y trade-offs

Una similitud textual no prueba equivalencia semántica; por eso nunca evita una
llamada. Una clave exacta conservadora reduce el hit rate, pero evita mezclar
clientes o ignorar cambios en comentarios y prioridad. Modificar taxonomía,
prompt o política invalida la identidad de caché mediante versionado.
