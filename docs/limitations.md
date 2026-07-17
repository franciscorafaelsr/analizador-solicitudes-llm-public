# Limitaciones conocidas

- El live demo es temporal y usa cuotas reducidas de 1 MB y 10 registros.
- SQLite y un solo nodo simplifican la evaluación, no la alta disponibilidad.
- Los proveedores pueden cambiar modelos, límites o disponibilidad.
- La evaluación golden contiene solo 10 ejemplos sintéticos.
- Los resultados LLM pueden variar y requieren revisión humana.
- El flujo CAPTCHA productivo necesita integración completa.
- Ruff y Pyright conservan deuda heredada en el repositorio privado.
- La detección de duplicados basada en similitud puede producir falsos
  positivos o negativos y debe evaluarse con datos representativos.
- La caché exige invalidación estricta cuando cambian prompt, esquema o política.
- Este repositorio no permite ejecutar ni reconstruir el backend privado.
