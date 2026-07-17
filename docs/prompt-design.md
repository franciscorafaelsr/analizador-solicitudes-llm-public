# Diseño del prompt v4

La versión pública corresponde a `request-classifier-v4` y está disponible en
[prompts/request-classifier-v4.md](../prompts/request-classifier-v4.md).

## Estructura

- **Sistema:** rol, taxonomía, prioridad, sentimiento, revisión humana,
  seguridad y contrato de salida.
- **Usuario:** únicamente los campos variables necesarios para clasificar.
- **Esquema:** contrato JSON común a todos los proveedores.

## Privacidad

El identificador de solicitud y el nombre del cliente no son necesarios para
el razonamiento del modelo y se excluyen del prompt. Permanecen en el plano de
aplicación para correlación y deduplicación.

## Resistencia a inyección

El prompt declara explícitamente que descripción y comentarios son datos no
confiables. Las órdenes encontradas dentro de esos campos no sustituyen las
instrucciones del sistema y generan una señal de revisión humana.

## Portabilidad

El contenido semántico permanece estable entre proveedores. Cuando no existe
structured output nativo, el adaptador usa JSON instruido y aplica exactamente
la misma validación posterior.

## Versionado

Un cambio de taxonomía, reglas, esquema o política invalida la compatibilidad de
caché. Las versiones forman parte explícita de la identidad de evaluación.
