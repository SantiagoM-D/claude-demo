# 03 — CLAUDE.md y el sistema de memoria

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [02 — Comandos](02-comandos.md) | Siguiente: [04 — Permisos](04-permisos.md)
>
> **Lo esencial**: `CLAUDE.md` es el archivo donde escribes instrucciones permanentes para Claude — se carga en cada sesión. Es la forma más poderosa de condicionar el comportamiento de Claude en tu proyecto. La auto-memory es el sistema complementario donde Claude guarda sus propias notas.
>
> **Comandos clave**: `/init`, `/memory`, `@archivo`
>
> **Ejercicio rápido**: Corre `/init` en un proyecto y revisa el CLAUDE.md generado. Agrega una regla de estilo específica de tu proyecto.

---

## ¿Qué es CLAUDE.md?

Es un archivo Markdown que Claude lee al inicio de cada sesión. Se carga en el contexto como si fuera un mensaje tuyo — condiciona todas las respuestas de esa sesión.

La diferencia con simplemente escribir instrucciones en cada prompt: `CLAUDE.md` persiste entre sesiones. Lo escribes una vez, Claude lo aplica siempre.

---

## Dónde vive CLAUDE.md

| Ubicación | Alcance | Persistencia |
|-----------|---------|--------------|
| `./CLAUDE.md` o `./.claude/CLAUDE.md` | Solo este proyecto | Se comparte vía git |
| `~/.claude/CLAUDE.md` | Todos tus proyectos | Personal, no se comparte |
| Política administrada (enterprise) | Toda la organización | Controlado por admin |

Claude carga en cascada: primero la política, luego el global, luego el del proyecto. Si hay conflictos, el más específico gana.

---

## Cómo generarlo automáticamente

```bash
/init
```

Claude analiza el proyecto — lee el `package.json`, `pyproject.toml`, `Makefile`, etc. — y genera un `CLAUDE.md` con los comandos de build, test y los patrones que detecta.

Revísalo y edítalo. Es un punto de partida, no el resultado final.

---

## Qué incluir en CLAUDE.md

### Stack y herramientas

```markdown
## Stack
- Python 3.11, FastAPI, Pydantic v2
- Tests: pytest, httpx
- Linting: flake8, mypy
- Formateo: autopep8
```

### Comandos clave

```markdown
## Comandos
- Instalar: `pip install -r requirements.txt`
- Correr: `uvicorn app:app --reload`
- Tests: `pytest -v`
- Lint: `flake8 . && mypy .`
```

### Reglas de código

```markdown
## Reglas
- Type hints obligatorios en todas las funciones
- Modelos Pydantic para todos los I/O de endpoints
- Nunca retornar dicts crudos desde endpoints
- Logging con el módulo `logging` estándar, nivel INFO por defecto
```

### Patrones del proyecto

```markdown
## Patrones
- Errores HTTP: siempre usar `HTTPException(status_code=..., detail=...)`
- Validación: delegar a Pydantic, no validar manualmente
- Dependencias FastAPI: usar `Depends()` para inyección
```

---

## Buenas prácticas

**Sé específico.** "Usa 4 espacios de indentación" es mejor que "formatea bien el código".

**Menos de 200 líneas.** Más largo no es mejor — el contexto tiene costo. Prioriza lo que cambia el comportamiento por default.

**Usa `@` para referenciar otros archivos.** En lugar de copiar y pegar, puedes incluir:

```markdown
## Contexto del proyecto
@README.md
@pyproject.toml
```

Claude leerá esos archivos en la sesión.

**Evita contradicciones.** Si tienes múltiples CLAUDE.md (global + proyecto), revisa que no se contradigan.

---

## Reglas con scope por ruta (.claude/rules/)

Para proyectos grandes donde distintas partes del código tienen reglas diferentes:

```
.claude/rules/
├── api.md        ← solo aplica a src/api/**
├── tests.md      ← solo aplica a tests/**
└── general.md    ← aplica siempre
```

Con frontmatter YAML en cada archivo:

```markdown
---
paths:
  - "src/api/**/*.py"
  - "routes/**/*.py"
---

# Reglas de API

- Siempre documentar endpoints con docstrings
- Status codes semánticos: 200, 201, 400, 404, 422, 500
```

Las reglas sin `paths` aplican siempre. Las reglas con `paths` solo cargan cuando Claude lee archivos que coinciden.

---

## Auto-memory — la memoria que escribe Claude

Además de tu `CLAUDE.md`, Claude tiene su propio sistema de notas que escribe automáticamente:

- Guarda comandos descubiertos, patrones de debugging, preferencias detectadas
- Se almacena en `~/.claude/projects/<proyecto>/memory/`
- Las primeras 200 líneas de `MEMORY.md` se cargan al inicio de cada sesión
- Persiste entre sesiones y después de `/compact`

### Gestionar la auto-memory

```bash
# Ver qué hay en memoria y qué archivos CLAUDE.md están cargados
/memory

# Editar la memoria directamente
# (abre el archivo en tu editor)
```

Para desactivar la auto-memory:

```json
// .claude/settings.json
{
  "autoMemoryEnabled": false
}
```

---

## Deep Dive

### Jerarquía completa de carga

1. Políticas administradas (enterprise) — no se pueden sobreescribir
2. `~/.claude/CLAUDE.md` — global personal
3. `./CLAUDE.md` o `./.claude/CLAUDE.md` — del proyecto
4. `.claude/rules/*.md` — reglas con scope (lazy-loaded)
5. Auto-memory — notas de Claude

### Excluir archivos CLAUDE.md específicos

```json
// .claude/settings.json
{
  "claudeMdExcludes": ["**/legacy/**", "**/vendor/**"]
}
```

### Importar archivos de instrucciones personales

En tu CLAUDE.md del proyecto puedes importar tu configuración personal:

```markdown
@~/.claude/my-preferences.md
```

Útil para equipos: el CLAUDE.md del repo tiene las reglas compartidas, y cada dev tiene sus preferencias personales en su global.

### Anatomía de un CLAUDE.md efectivo

```markdown
# Proyecto X — Instrucciones para Claude

## Contexto rápido
[1-2 líneas de qué hace el proyecto]

## Stack
[tecnologías y versiones]

## Comandos
[build, test, lint, run]

## Reglas de código
[las más importantes, específicas]

## Patrones del proyecto
[cómo se hacen las cosas aquí]

## Lo que NO hacer
[errores comunes a evitar]
```
