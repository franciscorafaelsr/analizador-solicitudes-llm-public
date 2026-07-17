# Evolución hacia producción

Este roadmap es deliberadamente no vinculante y no amplía el alcance del demo.

1. Completar CAPTCHA, rate limiting distribuido y revisión independiente de
   autenticación/sesiones.
2. Migrar persistencia a un servicio administrado y procesamiento a una cola
   durable con workers idempotentes.
3. Centralizar secretos, auditoría, métricas, trazas y alertas.
4. Versionar datasets de evaluación y ejecutar regresiones continuas por
   proveedor/modelo.
5. Definir SLO, recuperación ante desastres, retención y borrado verificable.
6. Realizar threat modeling, pentest y revisión de privacidad antes de tratar
   datos reales.
7. Corregir completamente Ruff/Pyright y establecer gates obligatorios de CI.
