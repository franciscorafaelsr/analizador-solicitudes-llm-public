# Arquitectura de referencia

## Live demo

https://solicitudes-llm.cirusdev.com/

Esta documentación está alineada con el commit privado
`53dc4ff7b8156d848118eac4fd27b6c592467628`. No incluye direcciones internas,
credenciales, archivos de despliegue ni detalles suficientes para reconstruir
el servicio privado.

`reference_app/` implementa una porción vertical del flujo con FastAPI, Pydantic,
CSV, prompt builder, policy enforcer y un proveedor mock. No incluye la
orquestación, persistencia, autenticación ni proveedores del live demo.

## Flujo lógico

1. La capa web recibe un dataset de demostración o un CSV limitado.
2. La validación rechaza formato, columnas o tamaño inválidos antes de consumir
   cuota de clasificación.
3. La normalización estabiliza campos conservando negaciones con valor
   semántico.
4. Los controles previos detectan inyección y señales de duplicidad.
5. Una consulta de caché segura puede evitar una llamada cuando coinciden
   contenido, contexto y versiones de reglas.
6. El router selecciona un proveedor disponible y aplica fallback solo para
   errores considerados recuperables.
7. La salida se valida contra un contrato estructurado.
8. Las políticas deterministas agregan revisión humana o invalidan resultados
   inseguros antes de persistirlos.
9. El job expone progreso, resumen y resultados JSON/CSV, incluidos resultados
   parciales cuando corresponde.

## Separación de responsabilidades

| Componente lógico | Responsabilidad |
|---|---|
| API del demo | Sesión, cuotas, CSRF, carga y consulta |
| Aplicación | Orquestación del job y estados terminales |
| Dominio | Contratos de entrada, salida y enumeraciones |
| Procesamiento | CSV, normalización, seguridad y deduplicación |
| Proveedores | Adaptación uniforme a APIs de modelos |
| Política | Reglas que no deben delegarse al LLM |
| Persistencia | Jobs, resultados, sesiones, cuotas y caché |

## Datos y confianza

Los campos del usuario son datos no confiables. El prompt de sistema, el
esquema y las políticas pertenecen al plano de control. El modelo nunca decide
si su propia respuesta es válida o segura para caché.

## Estado y fallos

Los estados terminales diferencian éxito total, finalización con errores,
fallo y job detenido. Un timeout debe fijar `finished_at`, conservar resultados
ya obtenidos y exponer total esperado, procesado y pendiente.

## Del prototipo a producción

La topología actual favorece una demostración reproducible y de bajo costo. Un
sistema productivo necesitaría persistencia administrada, colas distribuidas,
alta disponibilidad, observabilidad central y controles formales de secretos.

## Mapeo hacia el código de referencia

| Evidencia | Archivo |
|---|---|
| Contratos | `reference_app/app/models.py` |
| CSV | `reference_app/app/csv_reader.py` |
| Separación prompt/datos | `reference_app/app/prompt_builder.py` |
| Policy enforcer | `reference_app/app/policy.py` |
| Abstracción de proveedor | `reference_app/app/providers/base.py` |
| Mock determinista | `reference_app/app/providers/mock_provider.py` |
| API/OpenAPI | `reference_app/app/main.py` |
