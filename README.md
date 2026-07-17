# Analizador Inteligente de Solicitudes

> [!IMPORTANT]
> **Proyecto exclusivo para evaluación técnica**
>
> Este repositorio se publica únicamente para demostrar el diseño,
> razonamiento y funcionamiento de una solución desarrollada como parte de
> una prueba técnica.
>
> No está autorizado para uso en producción, explotación comercial,
> redistribución, sublicenciamiento, entrenamiento de modelos de IA ni
> incorporación total o parcial en otros productos.
>
> El material se proporciona “tal cual”, sin garantías. Consulta
> [LICENSE_EVALUATION.md](LICENSE_EVALUATION.md).

Repositorio documental y demostrativo. La implementación completa, la
configuración operativa, las credenciales y la infraestructura no se publican.

## Live demo

La demostración técnica está disponible en:

**https://solicitudes-llm.cirusdev.com/**

El acceso es temporal, está sujeto a cuotas y utiliza proveedores externos de
IA con disponibilidad variable. No introduzcas información personal, secretos
ni datos reales de clientes.

![Página actual del live demo](assets/screenshots/live-demo-home.png)

## Propósito

Demostrar un pipeline auditable para clasificar solicitudes recibidas en CSV,
asignar categoría, prioridad y sentimiento, detectar casos que requieren
revisión humana y producir resultados estructurados descargables.

## Problema abordado

La clasificación manual es lenta e inconsistente. Una respuesta puramente
generativa tampoco basta: puede romper el esquema, amplificar instrucciones
maliciosas o variar entre proveedores. La propuesta combina razonamiento LLM
con validaciones deterministas antes y después de cada llamada.

## Capacidades demostradas

- Ingesta y validación temprana de CSV con límites reducidos para el demo.
- Normalización que conserva negaciones relevantes.
- Prompt v4 separado en instrucciones estáticas y datos no confiables.
- Salida JSON estructurada, validación de esquema y política posterior.
- Enrutamiento con fallback entre NVIDIA NIM, Groq y OpenRouter.
- Caché versionada y deduplicación con señales de revisión humana.
- Detección defensiva de prompt injection.
- Estados terminales explícitos y conservación de resultados parciales.
- Métricas de latencia, tokens, proveedor, caché y revisión.

## Arquitectura

```text
CSV / dataset de demo
        │
        ▼
validación → normalización → seguridad/deduplicación
        │
        ▼
caché segura ──miss──► router multi-proveedor
        │                         │
        │                         ▼
        └────────────── validación estructurada
                                  │
                                  ▼
                         políticas deterministas
                                  │
                                  ▼
                      persistencia y exportación
```

La descripción completa está en [docs/architecture.md](docs/architecture.md).

## Diseño del prompt

La versión `request-classifier-v4` mantiene reglas y esquema en el mensaje de
sistema, y encierra los campos variables como datos no confiables. Identidad y
metadatos innecesarios no se envían al modelo. Consulta el
[prompt sanitizado](prompts/request-classifier-v4.md).

## Gestión y ahorro de tokens

- Prompt estático estable para favorecer caché del proveedor.
- Exclusión de campos que no aportan a la clasificación.
- Resúmenes y justificaciones acotados.
- Reutilización condicionada por una clave de caché versionada.
- Métricas de tokens consumidos y evitados.

Más detalles en [docs/token-management.md](docs/token-management.md).

## Structured outputs y validación

La salida esperada se publica como [JSON Schema](schemas/output.schema.json).
Una respuesta solo puede continuar si es JSON válido, cumple el esquema y pasa
las reglas deterministas de política. Los errores y respuestas inseguras no se
consideran candidatos de caché.

## Estrategia multi-proveedor

La cadena conceptual es NVIDIA NIM → Groq → OpenRouter. Cada proveedor tiene
timeout, clasificación de errores y circuit breaker; el fallback no modifica
el contrato de salida. Los modelos concretos pueden cambiar por disponibilidad.
Consulta [docs/model-routing.md](docs/model-routing.md).

## Caché y deduplicación

El diseño separa `duplicate_id`, `duplicate_exact_content` y
`possible_near_duplicate`. Los near duplicates no deben evitar una evaluación
nueva. La estrategia y sus salvaguardas están explicadas en
[docs/methodology.md](docs/methodology.md) y en el
[pseudocódigo](pseudocode/cache-and-deduplication.py).

## Seguridad

Los controles demostrados incluyen validación de archivos, límites de cuota,
separación de instrucciones y datos, detección de inyección, HMAC para
identidades/códigos, cookies seguras, CSRF, TLS y redacción de logs. Este
repositorio no contiene SMTP, OTP productivo, tokens, claves, configuración del
VPS ni código del backend. Consulta [docs/security.md](docs/security.md).

## Evaluación y resultados

La corrida documentada del conjunto golden de 10 registros obtuvo 90% en
categoría, 70% en prioridad y 70% en sentimiento, con latencia media aproximada
de 3.4 s. Es una muestra pequeña, no una certificación estadística. Detalles en
[docs/evaluation.md](docs/evaluation.md).

## Cumplimiento de la prueba técnica

La trazabilidad entre requisito, evidencia pública y limitación está en
[docs/requirements-matrix.md](docs/requirements-matrix.md).

## Limitaciones conocidas

- Demo de un solo nodo con SQLite y cuotas pequeñas: 1 MB y 10 registros.
- Dependencia de proveedores externos y sus límites temporales.
- Evaluación golden reducida y sin garantía de generalización.
- Autenticación passwordless y CAPTCHA requieren endurecimiento adicional.
- La deduplicación y la caché necesitan auditoría continua frente a cambios de
  prompt, esquema y política.

Consulta [docs/limitations.md](docs/limitations.md).

## Evolución hacia producción

Se requerirían revisión independiente de seguridad, observabilidad
centralizada, gestión formal de secretos, persistencia y colas distribuidas,
evaluación continua de modelos, protección CAPTCHA completa y procedimientos
operativos probados. Consulta [docs/roadmap.md](docs/roadmap.md).

## Alcance y descargo de responsabilidad

Este proyecto es un prototipo de evaluación técnica y no constituye un
producto comercial ni una solución certificada para producción.

El live demo utiliza límites reducidos, SQLite, procesamiento en un solo nodo y
proveedores externos de IA sujetos a disponibilidad, cuotas y variabilidad en
sus respuestas.

Antes de utilizar un diseño equivalente en producción serían necesarias, entre
otras medidas, una revisión de seguridad independiente, observabilidad
centralizada, gestión formal de secretos, persistencia y colas distribuidas,
evaluación continua de modelos y controles operativos adicionales.

## Contenido de este repositorio

```text
docs/                 Decisiones, metodología, seguridad y evaluación
schemas/              Contratos públicos de entrada y salida
examples/             Datos completamente sintéticos
prompts/              Prompt v4 sanitizado
pseudocode/           Referencias no ejecutables de diseño
assets/screenshots/   Capturas actuales del live demo
```

No se ofrece un backend ejecutable ni instrucciones para reconstruir el sistema
privado.

## Licencia y restricciones

Copyright © 2026 Francisco Rafael Suárez Ruiz. Todos los derechos reservados.
El uso se limita a evaluación técnica conforme a [LICENSE](LICENSE),
[LICENSE_EVALUATION.md](LICENSE_EVALUATION.md) y [NOTICE.md](NOTICE.md).
