# Metodología

## Principios

- Validar antes de gastar tokens.
- Mantener instrucciones estáticas separadas de datos variables.
- Considerar toda salida LLM como no confiable hasta validarla.
- Hacer deterministas las reglas de seguridad y negocio críticas.
- Conservar evidencia suficiente para explicar cada resultado.

## Pipeline

### 1. Validación de entrada

Se verifica tipo de archivo, tamaño, columnas, cantidad de registros, fechas y
longitudes. Un archivo inválido termina aquí.

### 2. Normalización

Se estabilizan espacios, mayúsculas y representaciones equivalentes. Palabras
como “no”, “nunca”, “sin” y “tampoco” se conservan porque cambian el sentido.

### 3. Seguridad y duplicidad

Se detectan patrones de inyección y se clasifica la relación con registros
anteriores como ID duplicado, contenido exacto o posible near duplicate.

### 4. Caché

La clave conceptual incluye cliente, producto, descripción, comentarios,
prioridad manual y versiones de prompt, esquema y política. No incluye job,
archivo ni identificadores incidentales. Solo se guardan resultados validados,
post-política y considerados seguros.

### 5. Clasificación

El router llama al primer proveedor saludable. Un error temporal puede activar
fallback; un error de datos no debe multiplicar llamadas inútiles.

### 6. Validación y política

La respuesta se convierte a un modelo tipado, se comprueba contra enumeraciones
y límites, y pasa por reglas deterministas. Inyección, truncamiento o respuesta
inválida impiden cachear.

### 7. Persistencia y métricas

Se guardan resultado, proveedor, modelo, tokens, latencias, evidencia de
duplicidad, revisión humana y ahorro por caché. El resumen diferencia esperados,
procesados, pendientes y motivo de finalización.
