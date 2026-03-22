# 11 — Avanzado: worktrees, context y configuración

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [10 — MCP](10-mcp.md) | Fin de la ruta
>
> **Lo esencial**: Tres temas avanzados para cuando ya dominas lo básico: worktrees para trabajo paralelo sin conflictos, gestión del contexto para sesiones largas, y configuración avanzada de settings.
>
> **Comandos clave**: `claude --worktree`, `/compact`, `settings.json`
>
> **Ejercicio rápido**: Crea un worktree con `claude --worktree experimento` y observa cómo tienes un directorio de trabajo completamente aislado.

---

## Worktrees — trabajo paralelo

### El problema que resuelven

Cuando trabajas en múltiples cosas al mismo tiempo (un bug urgente + un feature largo), normalmente tienes que hacer stash, cambiar de rama, etc. Con worktrees puedes tener múltiples copias del repo activas simultáneamente, cada una en su propia rama.

Claude Code integra esto nativamente.

### Crear un worktree

```bash
# Claude crea el worktree y abre una sesión en él
claude --worktree feature-payments

# O con nombre auto-generado
claude --worktree
```

Esto crea:
- Un directorio en `.claude/worktrees/feature-payments/`
- Una rama `worktree-feature-payments`
- Una sesión de Claude enfocada solo en ese worktree

### Trabajar en paralelo

```bash
# Terminal 1: feature nueva
cd mi-proyecto
claude --worktree feature-auth

# Terminal 2: bugfix urgente (sin tocar lo de terminal 1)
cd mi-proyecto
claude --worktree bugfix-login

# Terminal 3: sesión principal
cd mi-proyecto
claude
```

Los tres trabajan sobre el mismo repositorio pero en ramas y directorios separados — sin conflictos.

### Integrar el trabajo

Cuando terminas en un worktree:

```bash
# Desde la sesión principal
git merge worktree-feature-auth

# O crear un PR
/pr
```

### Limpiar worktrees

```bash
# Listar worktrees activos
git worktree list

# Eliminar uno
git worktree remove .claude/worktrees/feature-auth
```

Claude limpia automáticamente los worktrees donde no hubo cambios.

---

## Gestión del contexto

### El problema del contexto lleno

El contexto de Claude tiene un límite (~200k tokens). En sesiones largas:
- Las partes más antiguas de la conversación se "olvidan"
- Las respuestas pueden volverse inconsistentes
- El costo por token aumenta

### `/compact` — comprimir sin perder lo importante

```
/compact
```

Claude usa extended thinking para resumir la conversación, preservando:
- Decisiones de diseño tomadas
- Código escrito y su propósito
- Tareas completadas y pendientes
- Contexto clave del proyecto

Después del compact, el contexto está limpio pero Claude "recuerda" lo esencial.

**Cuándo usarlo**: cuando el indicador de uso de contexto supera el 70%, o cuando la sesión lleva más de 1-2 horas.

### Estrategias alternativas

**Sesiones cortas y enfocadas**: en lugar de una sesión larga para todo, varias sesiones cortas con objetivos específicos.

```bash
# Sesión 1: solo el bug
claude -p "arregla el KeyError en routes/users.py y haz commit"

# Sesión 2: solo los tests
claude -p "genera tests para routes/users.py"
```

**Worktrees para tareas largas**: cada worktree tiene su propio contexto fresco.

**Subagentes para contexto aislado**: cuando una parte de la tarea necesita mucho contexto que no es relevante para el resto.

---

## Configuración avanzada de settings.json

### Estructura completa

```json
{
  "model": "claude-sonnet-4-6",
  "permissions": {
    "defaultMode": "default",
    "allow": ["Read", "Bash(pytest *)", "Bash(git *)"],
    "deny": ["Bash(git push *)", "Edit(.env)"]
  },
  "hooks": {
    "PostToolUse": [...]
  },
  "env": {
    "PYTHONPATH": ".",
    "DEBUG": "false"
  },
  "autoMemoryEnabled": true,
  "claudeMdExcludes": ["**/vendor/**"]
}
```

### Precedencia de configuración

```
Política de empresa (más alta prioridad)
  ↓
CLI flags (--model, --permission-mode)
  ↓
.claude/settings.local.json (tuyo, no en git)
  ↓
.claude/settings.json (del equipo, en git)
  ↓
~/.claude/settings.json (global personal)
  ↓
Defaults (más baja prioridad)
```

### settings.local.json — configuración personal

Para configuración que es tuya y no quieres subir al repo:

```json
// .claude/settings.local.json
{
  "permissions": {
    "allow": [
      "Bash(open *)",
      "Bash(code *)"
    ]
  },
  "env": {
    "MY_LOCAL_API_KEY": "sk-..."
  }
}
```

Agrega a `.gitignore`:
```
.claude/settings.local.json
```

### Variables de entorno en env

```json
{
  "env": {
    "DATABASE_URL": "postgresql://localhost/dev",
    "LOG_LEVEL": "DEBUG",
    "PYTHONPATH": "${PWD}/src"
  }
}
```

Las variables en `env` están disponibles en todos los comandos que Claude ejecuta.

---

## Extended thinking — control del razonamiento

Claude puede "pensar" antes de responder. Esto mejora la calidad en tareas complejas pero consume más tokens.

```bash
# Ver el razonamiento en tiempo real
Ctrl+O

# Cambiar nivel de esfuerzo
/effort low    # respuestas más rápidas y baratas
/effort medium # balance (default)
/effort high   # más profundo
/effort max    # máximo razonamiento

# Toggle rápido
Alt+T
```

Para tareas complejas (diseño de arquitectura, debugging difícil), `/effort high` puede ser la diferencia entre una respuesta mediocre y una excelente.

---

## Gestión de costos

```bash
# Ver costo de la sesión actual
/cost

# Estrategias para reducir costos
/fast          # usa Haiku para tareas simples
/effort low    # menos tokens de thinking
/compact       # comprime el contexto cuando sea grande
```

Para work en equipo: configura el modelo en `settings.json` y usa `/fast` para tareas de exploración simple.

---

## Deep Dive

### Sesiones con nombre y resume

```bash
# Nombrar la sesión actual
/rename "refactor-auth-module-2024"

# Listar sesiones anteriores
/resume

# Retomar una sesión específica por nombre
/resume refactor-auth-module-2024
```

Las sesiones se guardan localmente y puedes retomar exactamente donde las dejaste.

### El flag `--dangerously-skip-permissions`

Para pipelines de CI/CD completamente automatizados:

```bash
claude --dangerously-skip-permissions -p "corre todos los tests y reporta"
```

**Solo usar en entornos aislados** (contenedores, CI). Nunca en tu máquina local — elimina todas las confirmaciones de seguridad.

### Integración con tmux para múltiples sesiones

```bash
# Crear sesión tmux con 3 paneles
tmux new-session -d -s claude-work
tmux split-window -h
tmux split-window -v

# En cada panel, un worktree diferente
# Panel 1: claude --worktree feature-a
# Panel 2: claude --worktree feature-b
# Panel 3: claude (sesión principal)
```

### Métricas y observabilidad

```bash
/insights   # analytics detallados de la sesión
/cost       # costo acumulado
Ctrl+O      # verbose para ver reasoning en tiempo real
```

Para equipos: el dashboard en platform.anthropic.com muestra uso agregado, costos por proyecto, etc.

---

## Recursos para seguir aprendiendo

- Documentación oficial: `claude --help` y `/help`
- CLAUDE.md de este proyecto: patrones específicos para Python/FastAPI
- `examples/` de este repo: configuraciones listas para copiar
- Comunidad: github.com/anthropics/claude-code/discussions

---

← [10 — MCP](10-mcp.md) | [Inicio →](../README.md)
