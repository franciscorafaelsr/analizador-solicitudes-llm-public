# Reference API

Implementación ejecutable, determinista y acotada para revisar contratos,
validación, prompt construction, políticas y API. No contiene código del live
demo ni se conecta a proveedores LLM reales.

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
