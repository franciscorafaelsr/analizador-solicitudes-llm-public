# Reference API

Implementación ejecutable, determinista y acotada para revisar prompt
engineering, normalización, respuesta raw, contratos, deduplicación, caché y
métricas. No contiene código del live demo ni proveedores LLM reales.

## Ejecución local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
uvicorn app.main:app --reload
```

Abre http://localhost:8000/docs para usar Swagger UI.

## Validación

```bash
ruff check app tests
pytest
```

El comparador de prompts se ejecuta desde la raíz del repositorio:

```bash
python scripts/compare_prompt_versions.py --format json
```
