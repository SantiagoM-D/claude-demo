# Claude Code Demo — Instrucciones del proyecto

## Stack
- Python 3.11+, FastAPI, Pydantic v2
- Tests: pytest, httpx (async)
- Formateo: autopep8 (PEP 8)
- Linting: flake8, mypy

## Comandos clave
```bash
# Instalar dependencias
pip install -r demo-app/requirements.txt

# Correr la app
cd demo-app && uvicorn app:app --reload

# Correr tests
cd demo-app && pytest

# Formatear código
autopep8 --in-place --recursive demo-app/
```

## Reglas de código
- Type hints obligatorios en todas las funciones
- Modelos Pydantic para todos los request/response bodies
- Nunca retornar dicts crudos — siempre usar modelos de respuesta
- Separación de responsabilidades: routes solo coordinan, lógica va en utils o servicios

## Estilo
- Indentación: 4 espacios
- Nombres de variables y funciones: snake_case
- Nombres de clases: PascalCase
- Máximo 80 caracteres por línea

## Workflow de Git
- Commits frecuentes y pequeños
- Mensajes de commit en formato: `tipo: descripción` (feat, fix, refactor, test, docs)
- Siempre correr `pytest` antes de hacer commit

## Este repo es un demo de Claude Code
- La carpeta `docs/` contiene la guía de aprendizaje
- La carpeta `demo-app/` tiene bugs intencionales para practicar
- La carpeta `examples/` tiene configuraciones listas para copiar
