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

Se aplica Unicode NFKC, normalización de espacios y eliminación controlada de
caracteres de control. Se mantiene el texto original validado y una versión
normalizada para el prompt. Una representación canónica adicional se usa solo
para comparación: no reemplaza el texto enviado al clasificador.

No se eliminan stopwords. Palabras como “no”, “nunca”, “sin” y “tampoco” se
conservan porque cambian el sentido y, por tanto, el fingerprint.

### 3. Seguridad y duplicidad

Se detectan patrones de inyección y se clasifica la relación con registros
anteriores como ID duplicado, contenido exacto o posible near duplicate. La
evidencia incluye tipo, similitud y solicitud relacionada cuando aplica.

### 4. Caché

La clave ejecutable incluye cliente, producto, descripción, comentarios,
prioridad manual y versiones de prompt, esquema y política. No incluye job,
archivo ni identificadores incidentales. Solo se guardan resultados validados,
post-política y considerados seguros.

### 5. Clasificación

La referencia llama al proveedor mock determinista mediante `PromptPackage`.
El routing real permanece documentado como diseño: un error de datos no debe
multiplicar llamadas inútiles.

### 6. Validación y política

La respuesta se convierte a un modelo tipado, se comprueba contra enumeraciones
y límites, y pasa por reglas deterministas. Inyección, truncamiento o respuesta
inválida impiden cachear.

### 7. Persistencia y métricas

La respuesta conserva proveedor, versiones, estimaciones de tokens, evidencia
de duplicidad, revisión humana y ahorro por caché. Esta implementación usa
estado en memoria limitado a una ejecución; no publica persistencia productiva.
