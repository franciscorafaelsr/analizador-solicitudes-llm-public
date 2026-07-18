# Estrategia de pruebas

La implementación privada alineada con esta documentación ejecutó 29 pruebas
automatizadas en la validación del 2026-07-17.

La implementación pública añade una suite independiente y ejecutable para CSV,
contratos, prompt builder, clasificación mock, políticas y API. Se ejecuta con:

```bash
pip install './reference_app[dev]'
pytest reference_app/tests
ruff check reference_app/app reference_app/tests
```

## Capas

| Capa | Evidencia buscada |
|---|---|
| Unidad | CSV, normalización, duplicidad, inyección, proveedores y avisos |
| Integración | Creación, polling, resumen y exportación de jobs |
| Adversarial | Instrucciones hostiles tratadas como datos |
| Contrato | JSON Schema y enumeraciones |
| Release | Build frontend, imagen, health/ready y secret scan |

## Casos críticos

- Timeout antes y durante procesamiento.
- Resultado parcial y estado terminal coherente.
- Proveedor temporalmente no disponible.
- Near duplicate sin reutilización automática.
- Prompt injection no cacheada.
- Diferencias en prioridad manual o comentarios.
- OTP usado, expirado, reenviado o con SMTP fallido.
- Archivo inválido sin consumo de cuota LLM.

## Estado de herramientas

Pytest y el build frontend pasan en la entrega alineada. Ruff y Pyright todavía
reportan deuda heredada a nivel de repositorio privado; no se presentan como
controles verdes hasta corregirla. Ruff y Pytest sí son gates obligatorios para
la implementación pública de referencia.
