# Enrutamiento multi-proveedor

## Cadena lógica

```text
NVIDIA NIM → Groq → OpenRouter
```

Solo participan los proveedores configurados. El modelo mostrado por el live
demo es una instantánea del proveedor que atendió la sesión y puede cambiar.

## Contrato común

Todos los adaptadores reciben el mismo prompt y deben devolver el mismo esquema
normalizado. Los detalles específicos del SDK no atraviesan la capa de dominio.

## Política de fallback

Son candidatos de fallback los timeouts, rate limits y fallos temporales del
servidor. Entradas inválidas, errores de esquema persistentes y fallos de
seguridad no deben reintentarse indiscriminadamente.

## Circuit breaker

Cada proveedor acumula fallos recuperables. Al alcanzar el umbral, se omite
temporalmente hasta completar una ventana de recuperación. Existe además un
presupuesto global de intentos por registro.

## Structured output

Se prefiere JSON guiado cuando está disponible. Si el proveedor no lo soporta,
se utiliza JSON instruido y la validación local sigue siendo obligatoria.

## Variabilidad

La disponibilidad, cuotas, modelos y límites externos cambian. Por eso este
documento describe capacidades, no promete modelos o precios permanentes.
