# Demo App — FastAPI con bugs intencionales

Esta app es el campo de práctica para los ejercicios de la guía de Claude Code.
Tiene bugs intencionales diseñados para practicar bug fixing, refactoring y generación de tests.

## Setup

```bash
cd demo-app/
pip install -r requirements.txt
```

## Correr la app

```bash
uvicorn app:app --reload
```

La documentación interactiva queda en: http://localhost:8000/docs

## Correr tests

```bash
pytest -v
```

Resultado esperado al inicio:
- 4 tests pasan (los básicos)
- 4 tests fallan (los que prueban los bugs)
- Varios TODO pendientes

## Estructura

```
demo-app/
├── app.py              # FastAPI principal, registra los routers
├── models.py           # Modelos Pydantic (con bugs de validación)
├── utils.py            # Utilidades (con lógica duplicada y bugs)
├── routes/
│   ├── users.py        # CRUD de usuarios (KeyErrors no manejados)
│   └── calc.py         # Calculadora (division by zero, operación inválida)
└── tests/
    └── test_app.py     # Tests: 4 pasan, 4 fallan, varios TODO
```

## Bugs intencionales — lista completa

### routes/users.py
- `GET /users/{id}`: KeyError → 500 si el usuario no existe (debería ser 404)
- `POST /users`: no valida emails duplicados
- `PATCH /users/{id}/status`: KeyError → 500 + no valida valores de status
- `DELETE /users/{id}`: KeyError → 500 si el usuario no existe

### routes/calc.py
- `GET /calc/`: ZeroDivisionError si b=0
- `GET /calc/`: operación inválida devuelve None en lugar de error
- Expone `internal_debug_info` en la respuesta pública

### models.py
- `User.email`: sin validación de formato de email
- `User.age`: sin validación de rango (0-150)
- `User.status`: acepta cualquier string, no solo "active"/"inactive"
- `UserCreate.extra_data`: sin type hint

### utils.py
- `format_user_name`: strip() duplicado
- `format_user_display`: duplica exactamente `format_user_name`
- `calculate`: no maneja division by zero
- `calculate`: sin type hint en el return
- `validate_age`: sin type hints, no valida rango máximo
- Import `json` no usado

## Ejercicios sugeridos

Úsalos con Claude Code siguiendo la sección [05 — Workflows](../docs/05-workflows.md):

1. **Bug fixing**: Corrige los 4 endpoints con KeyError
2. **Refactoring**: Elimina la duplicación en utils.py y el bug de division by zero
3. **Tests**: Completa los TODO en test_app.py
4. **Code review**: Pídele a Claude un review completo y aplica las sugerencias
5. **Feature nueva**: Agrega endpoint `POST /users/{id}/deactivate`
