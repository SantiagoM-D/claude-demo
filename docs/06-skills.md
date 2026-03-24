# 06 — Skills — comandos reutilizables

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [05 — Workflows](05-workflows.md) | Siguiente: [07 — Hooks](07-hooks.md)
>
> **Lo esencial**: Las skills son comandos personalizados que puedes invocar con `/nombre-skill`. Son archivos Markdown en `.claude/skills/`. Piénsalas como macros de prompt — encapsulan un workflow repetitivo para reutilizarlo.
>
> **Comandos clave**: `/skills`
>
> **Ejercicio rápido**: Corre `/skills` para ver las skills disponibles en tu sesión.

---

## ¿Qué es una skill?

Una skill es un archivo Markdown en `.claude/skills/` que define un comando reutilizable. Cuando escribes `/nombre-skill`, Claude carga las instrucciones del archivo y las ejecuta.

Son útiles para:
- Workflows que repites frecuentemente
- Estándares del equipo que quieres aplicar consistentemente
- Combinar múltiples pasos en un solo comando

---

## Skills vs. prompts directos

Antes de crear una skill, vale preguntarse: ¿por qué no simplemente pedírselo a Claude?

```
"Simplificá el código de scratch.py buscando oportunidades de reducir complejidad"
"Hacé un code review de los cambios actuales"
"Generá un mensaje de commit descriptivo para los cambios staged y commiteá"
```

Funciona. La diferencia con una skill es **repetibilidad y consistencia**: una skill encapsula exactamente cómo querés que se haga — qué criterios usar, qué formato, qué no tocar. Cuando lo escribís una vez en un archivo, el equipo entero puede invocar `/python-review` y obtener siempre el mismo tipo de revisión.

---

## Crear una skill

Crea una carpeta por skill con un archivo `SKILL.md` adentro:

```
.claude/
└── skills/
    └── python-review/
        └── SKILL.md
```

El nombre de la carpeta es el comando. `/python-review` carga `.claude/skills/python-review/SKILL.md`.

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

Guardá como `.claude/skills/python-review/SKILL.md`. Ahora podés usar `/python-review` en cualquier sesión dentro del proyecto.

### Frontmatter disponible

```yaml
---
description: "Descripción breve — aparece en /skills y en sugerencias de Claude"

tools: ["Bash", "Read", "Edit"]
# Herramientas disponibles para restringir:
#   Archivos  → Read, Edit, Write, Glob, Grep
#   Terminal  → Bash
#   Web       → WebFetch, WebSearch
#   Agentes   → Agent
# Si omitís tools, la skill puede usar todas las herramientas habilitadas en el proyecto.
# Buena práctica: declarar solo las necesarias — reduce el riesgo de efectos no deseados.

visibility: "public"
# Opciones:
#   "public"   → aparece en /skills y Claude puede sugerirla automáticamente
#                según el description cuando coincide con lo que pedís
#   "internal" → no aparece en /skills, solo invocable escribiendo /nombre-skill
#                directamente. Útil para skills de uso técnico o interno del equipo.

isolation: false
# true  → la skill corre en un contexto aislado: no ve el historial de la sesión,
#          no contamina el contexto principal. Útil para análisis pesados o skills
#          que no deben depender del estado actual de la conversación.
# false → (default) comparte el contexto de la sesión. La skill puede ver lo que
#          ya se habló y usar esa información.
---
```

---

## Scope: global vs proyecto

| Ubicación | Alcance | Qué tiene sentido aquí |
|-----------|---------|----------------------|
| `~/.claude/skills/<nombre>/SKILL.md` | Todos tus proyectos | Skills personales que usas siempre: explicar código, resumir PRs, plantillas de commit |
| `.claude/skills/<nombre>/SKILL.md` | Este proyecto (compartido con equipo) | Standards del equipo: python-review, run-tests, create-resource |

**Las skills globales viajan contigo** — están disponibles en cualquier proyecto sin configuración adicional.

### Ejemplo: skill global para quien está aprendiendo

Guarda en `~/.claude/skills/explain-code/SKILL.md`:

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

Guarda como `.claude/skills/run-tests/SKILL.md` → usa con `/run-tests`.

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

- `python-review/SKILL.md` — revisa calidad con flake8 + mypy
- `run-tests/SKILL.md` — corre pytest y reporta resultados

Para usarlas:
```bash
cp -r examples/skills/* .claude/skills/
```

---

## Deep Dive

---

## Pruébalo ahora

1. **Instala las skills de examples/**: Copia las skills del repo al proyecto:
   ```bash
   mkdir -p .claude/skills
   cp -r examples/skills/* .claude/skills/
   ```
   Luego usa `/python-review` en `scratch.py`.

2. **Crea tu primera skill**: Crea `.claude/skills/check-types/SKILL.md` con instrucciones para correr `mypy` en el proyecto y reportar solo los errores de tipo. Pruébala con `/check-types`.

3. **Skill global personal**: Copia `examples/profiles/global-skill-explain-code/SKILL.md` a `~/.claude/skills/explain-code/SKILL.md`. Abre `scratch.py` y usa `/explain-code` para que Claude te lo explique.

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
cat .claude/skills/python-review/SKILL.md
```

---

← [05 — Workflows](05-workflows.md) | [07 — Hooks →](07-hooks.md)
