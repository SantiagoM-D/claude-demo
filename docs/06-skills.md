# 06 — Skills — comandos reutilizables

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [05 — Workflows](05-workflows.md) | Siguiente: [07 — Hooks](07-hooks.md)
>
> **Lo esencial**: Las skills son comandos personalizados que puedes invocar con `/nombre-skill`. Son archivos Markdown en `.claude/skills/`. Piénsalas como macros de prompt — encapsulan un workflow repetitivo para reutilizarlo.
>
> **Comandos clave**: `/skills`, `/simplify`, `/review`
>
> **Ejercicio rápido**: Corre `/skills` para ver las skills disponibles. Luego prueba `/simplify` en un archivo de la demo-app.

---

## ¿Qué es una skill?

Una skill es un archivo Markdown en `.claude/skills/` que define un comando reutilizable. Cuando escribes `/nombre-skill`, Claude carga las instrucciones del archivo y las ejecuta.

Son útiles para:
- Workflows que repites frecuentemente
- Estándares del equipo que quieres aplicar consistentemente
- Combinar múltiples pasos en un solo comando

---

## Skills integradas

| Skill | Qué hace |
|-------|----------|
| `/simplify` | Analiza el código cambiado buscando oportunidades de simplificación y las implementa |
| `/review` | Code review con subagente especializado |
| `/commit` | Genera y ejecuta un commit con mensaje descriptivo |
| `/init` | Genera CLAUDE.md analizando el proyecto |

---

## Crear una skill

Crea el archivo en `.claude/skills/`:

```
.claude/
└── skills/
    └── python-review.md
```

### Estructura básica

```markdown
---
description: "Revisa código Python buscando problemas de calidad"
---

Analiza el código Python en los archivos modificados recientemente:

1. Corre `flake8 .` y reporta los problemas encontrados
2. Corre `mypy .` y reporta los errores de tipos
3. Busca funciones sin type hints
4. Identifica imports no usados
5. Sugiere mejoras de legibilidad

Presenta los resultados en orden de severidad: errores primero,
luego warnings, luego sugerencias.
```

Ahora puedes usar `/python-review` en cualquier sesión dentro del proyecto.

### Frontmatter disponible

```yaml
---
description: "Descripción de qué hace esta skill"
tools: ["Bash", "Read", "Edit"]   # restricción de herramientas
visibility: "internal"             # quién puede invocarla
---
```

---

## Scope: global vs proyecto

| Ubicación | Alcance | Qué tiene sentido aquí |
|-----------|---------|----------------------|
| `~/.claude/skills/` | Todos tus proyectos | Skills personales que usas siempre: explicar código, resumir PRs, plantillas de commit |
| `.claude/skills/` | Este proyecto (compartido con equipo) | Standards del equipo: python-review, run-tests, create-resource |

**Las skills globales viajan contigo** — están disponibles en cualquier proyecto sin configuración adicional.

### Ejemplo: skill global para quien está aprendiendo

Guarda en `~/.claude/skills/explain-code.md`:

```markdown
---
description: "Explica el código indicado con analogías y sin jerga técnica"
tools: ["Read"]
---

Lee el código indicado y explícalo para alguien que está aprendiendo:

1. ¿Qué hace en una oración?
2. ¿Por qué existe? (qué problema resuelve)
3. Explica cada parte importante con una analogía simple
4. ¿Qué podría salir mal? ¿Cómo se maneja?

Evita jerga técnica. Si necesitas usar un término técnico, explícalo primero.
```

Disponible con `/explain-code` en cualquier proyecto, sin configuración extra.

---

## Ejemplo: skill para correr tests

```markdown
---
description: "Corre pytest y reporta resultados de forma concisa"
tools: ["Bash", "Read"]
---

Ejecuta los tests del proyecto:

1. Corre `pytest -v --tb=short`
2. Si hay fallos, lee los archivos de test relevantes
3. Explica por qué fallan en lenguaje simple
4. Sugiere los cambios necesarios para que pasen

No modifiques ningún archivo — solo reporta.
```

Guarda como `.claude/skills/run-tests.md` → usa con `/run-tests`.

---

## Ejemplo: skill de refactor Python

```markdown
---
description: "Refactoriza código Python siguiendo las convenciones del proyecto"
tools: ["Read", "Edit", "Bash"]
---

Refactoriza el código Python señalado:

1. Lee CLAUDE.md para entender las convenciones del proyecto
2. Agrega type hints donde falten
3. Extrae lógica duplicada a funciones reutilizables
4. Asegura que los modelos Pydantic se usen para I/O
5. Corre `pytest` al final para verificar que nada se rompió

Sigue estrictamente el estilo definido en CLAUDE.md.
```

---

## Invocar una skill

```bash
# Explícitamente
/python-review

# Con contexto adicional
/run-tests solo los tests de users.py

# Claude también puede invocarlas automáticamente
# si el description coincide con lo que pides
```

---

## Skills en la carpeta examples/

Este repo incluye dos skills listas para copiar en `examples/skills/`:

- `python-review.md` — revisa calidad con flake8 + mypy
- `run-tests.md` — corre pytest y reporta resultados

Para usarlas:
```bash
cp examples/skills/*.md .claude/skills/
```

---

## Deep Dive

---

## Pruébalo ahora

1. **Instala las skills de examples/**: Copia las skills del repo al proyecto:
   ```bash
   mkdir -p .claude/skills
   cp examples/skills/*.md .claude/skills/
   ```
   Luego usa `/python-review` en `demo-app/utils.py`.

2. **Crea tu primera skill**: Crea `.claude/skills/check-types.md` con instrucciones para correr `mypy` en el proyecto y reportar solo los errores de tipo. Pruébala con `/check-types`.

3. **Skill global personal**: Copia `examples/profiles/global-skill-explain-code.md` a `~/.claude/skills/explain-code.md`. Abre cualquier archivo de la demo-app y usa `/explain-code` para que Claude te lo explique.

---

### Skills con variables dinámicas

```markdown
---
description: "Crea un endpoint FastAPI para el recurso especificado"
---

Crea un nuevo endpoint FastAPI para el recurso: $ARGUMENTS

Incluye:
1. Router en `routes/$ARGUMENTS.py`
2. Modelo Pydantic en `models.py`
3. CRUD básico: GET (lista), GET por ID, POST, DELETE
4. Tests en `tests/test_$ARGUMENTS.py`
5. Registra el router en `app.py`

Sigue los patrones existentes en el código.
```

Uso: `/create-resource products`

### Skills con subagentes

```yaml
---
description: "Análisis de seguridad usando subagente especializado"
isolation: true
tools: ["Read", "Bash"]
---
```

Con `isolation: true`, la skill corre en su propio contexto aislado — útil para análisis que requieren mucho contexto sin contaminar la sesión principal.

### Compartir skills en el equipo

Las skills en `.claude/skills/` se versionan con git — todo el equipo las tiene automáticamente. Es la forma de estandarizar workflows sin documentos de proceso.

```bash
# Ver todas las skills disponibles
/skills

# Ver el contenido de una skill
cat .claude/skills/python-review.md
```

---

← [05 — Workflows](05-workflows.md) | [07 — Hooks →](07-hooks.md)
