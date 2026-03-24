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

| Ubicación | Alcance | Qué define | Persistencia |
|-----------|---------|------------|--------------|
| `~/.claude/CLAUDE.md` | Todos tus proyectos | **Quién eres tú** — tu nivel, estilo de comunicación, preferencias personales | Personal, no se comparte |
| `.claude/CLAUDE.md` o `./CLAUDE.md` | Solo este proyecto | **Qué es este repo** — stack, convenciones, comandos | Se comparte vía git con el equipo |
| `mis-preferencias.md` (cualquier nombre) | Solo este proyecto | **Tus preferencias en este repo** — overrides personales que no querés compartir | En `.gitignore`, referenciado con `@` |
| `~/.claude/rules/*.md` | Todos tus proyectos | Reglas globales con scope por tipo de archivo | Personal, no se comparte |
| `.claude/rules/*.md` | Solo este proyecto | Reglas del proyecto con scope por ruta | Se comparte vía git |
| Política administrada (enterprise) | Toda la organización | Restricciones que no se pueden sobreescribir | Controlado por admin |

Claude carga en cascada: política → global → proyecto. El más específico gana.

Para preferencias personales ligadas a un proyecto específico: creá un archivo con cualquier nombre (ej. `mis-preferencias.md`), agregalo al `.gitignore`, y referencialó con `@mis-preferencias.md` en el `CLAUDE.md` del proyecto. Cada dev crea el suyo; el equipo solo versiona el import.

**El global es tu perfil base.** Lo que defines en `~/.claude/CLAUDE.md` viaja contigo a cualquier proyecto. Es el lugar para decirle a Claude cómo comunicarse contigo.

### Ejemplo: CLAUDE.md global para un usuario novato

```markdown
# Mi perfil personal

## Cómo prefiero trabajar
- Soy nuevo en programación — explica cada cambio que hagas y por qué
- Antes de ejecutar cualquier comando que modifique archivos, dime qué va a pasar
- Si hay conceptos que no conozco, explícalos con una analogía simple
- Cuando algo falle, guíame paso a paso en el diagnóstico

## Lo que quiero aprender
- Prefiero entender el "por qué" además del "cómo"
- Si hay una forma más simple de hacer algo, muéstramela

## Estilo de respuesta
- Respuestas cortas y directas, con ejemplos concretos
- Si algo puede salir mal, avísame antes de hacerlo
```

Este archivo vive en `~/.claude/CLAUDE.md` — no en el proyecto. Se aplica en todos tus repos automáticamente.

---

## Cómo generarlo

### El CLAUDE.md del proyecto — con `/init`

```bash
/init
```

Claude analiza el repositorio — lee el `package.json`, `pyproject.toml`, `Makefile`, etc. — y genera un `.claude/CLAUDE.md` con los comandos de build, test y los patrones que detecta.

Revísalo y edítalo. Es un punto de partida, no el resultado final.

### El CLAUDE.md global — lo escribes tú

El `~/.claude/CLAUDE.md` no se puede generar automáticamente porque describe **quién eres tú**, no un proyecto. Lo escribes una vez y lo mantienes.

Punto de partida: copia uno de los templates en `examples/profiles/` según tu nivel y ajústalo.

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

**Cuándo se activan:** las reglas con `paths` se cargan cuando Claude **lee** un archivo que coincide — no cuando ejecuta comandos sobre él. Si pedís `"corré script.py"`, Claude va directo a Bash sin leer el archivo y la rule nunca se activa. Funcionan bien para editar, explicar o refactorizar, donde Claude sí lee el archivo antes de actuar.

### Reglas globales (~/.claude/rules/)

El mismo sistema existe a nivel global. La diferencia clave respecto a `~/.claude/CLAUDE.md`: las reglas son **lazy-loaded** — solo se cargan cuando Claude toca un archivo que coincide con el `paths`. Esto las hace útiles para instrucciones que aplican a ciertos tipos de archivo en *cualquier proyecto*, sin consumir contexto cuando no son relevantes.

```
~/.claude/rules/
├── secrets.md      ← aplica a .env*, secrets*, credentials*
├── migrations.md   ← aplica a **/migrations/**
└── python.md       ← aplica a **/*.py
```

Ejemplos concretos:

```markdown
<!-- ~/.claude/rules/secrets.md -->
---
paths:
  - "**/.env*"
  - "**/secrets*"
  - "**/credentials*"
---

Nunca muestres el contenido de estos archivos en la respuesta.
Avisa antes de editar y muestra solo la línea específica a cambiar.
```

```markdown
<!-- ~/.claude/rules/migrations.md -->
---
paths:
  - "**/migrations/**"
  - "**/alembic/**"
---

Las migraciones pueden ser irreversibles en producción.
Muestra siempre un diff antes de editar y advierte si el cambio es destructivo.
```

**Cuándo usar global rules vs CLAUDE.md global:**
- Regla que aplica a todo → `~/.claude/CLAUDE.md` (siempre cargado)
- Regla que depende del tipo de archivo → `~/.claude/rules/` (se carga solo cuando es relevante)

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

Hay dos patrones según si tus preferencias son iguales en todos los proyectos o específicas de este repo:

**Global** — preferencias que usás siempre, en cualquier proyecto:

```markdown
@~/.claude/my-preferences.md
```

El archivo vive en `~/.claude/` (tu home, nunca en el repo). Lo importás desde el `CLAUDE.md` de cada proyecto donde lo necesités.

**Por proyecto** — preferencias tuyas para este repo en particular, sin compartirlas con el equipo:

```markdown
@mis-preferencias.md
```

El archivo vive en la raíz del proyecto y está en `.gitignore`. Cada dev crea el suyo; el equipo solo versiona el `@` en el `CLAUDE.md`.

---

## Pruébalo ahora

1. **Genera el CLAUDE.md del proyecto**: En la raíz del repo, corre `/init`. Revisa el resultado — ¿capturó los comandos y el estilo correctamente? Agrega una regla que no generó automáticamente.

2. **Crea tu CLAUDE.md global**: Copia `examples/profiles/novice.CLAUDE.md` (o el perfil que corresponda a tu nivel) a `~/.claude/CLAUDE.md`. Abre una nueva sesión y compara el tono de las respuestas.

3. **Prueba una regla con scope**: Crea `.claude/rules/scratch.md` con este contenido:

   ```markdown
   ---
   paths:
     - "scratch.py"
   ---

   Antes de editar este archivo, mostrá un diff de los cambios propuestos y pedí confirmación (pon un emoticón).
   ```

   Pedile a Claude: *"agregá una función que multiplique dos números en scratch.py"*. Claude va a leer el archivo (la rule se activa), mostrar el diff y esperar tu aprobación antes de modificarlo. Borrá el archivo y repetí — esta vez edita directo sin preguntar.

   **Cuándo tiene sentido:** usá rules con `paths` para tareas donde Claude trabaja con el contenido del archivo — editar, explicar, refactorizar. Para ejecutar un archivo, Claude no lo lee, así que la rule no aplica.

---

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

---

← [02 — Slash commands](02-comandos.md) | [04 — Permisos →](04-permisos.md)
