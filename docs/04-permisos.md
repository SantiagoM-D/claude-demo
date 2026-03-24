# 04 — Permisos y modos de ejecución

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [03 — CLAUDE.md](03-claude-md.md) | Siguiente: [05 — Workflows](05-workflows.md)
>
> **Lo esencial**: Claude Code te pide permiso antes de ejecutar acciones. Puedes controlar qué se auto-aprueba, qué siempre se bloquea, y en qué modo opera Claude (solo lectura, auto-aceptar edits, etc.). `Shift+Tab` cicla entre los modos más útiles.
>
> **Comandos clave**: `Shift+Tab`, `!comando` (bash directo), `/config`
>
> **Ejercicio rápido**: Abre Claude Code y presiona `Shift+Tab` dos veces. Observa cómo cambia el indicador de modo en el prompt.

---

## Modos de permisos

Hay cuatro modos. Puedes cambiar entre ellos con `Shift+Tab` durante una sesión, o configurar el default.

| Modo | Comportamiento | Cuándo usarlo |
|------|----------------|--------------|
| `default` | Pide confirmación la primera vez que usa cada herramienta | Trabajo normal |
| `acceptEdits` | Auto-acepta ediciones de archivos sin preguntar | Cuando ya confías en los cambios |
| `plan` | Solo lectura — analiza sin modificar nada | Exploración segura, revisión de código |
| `bypassPermissions` | Sin prompts — solo para contenedores aislados | CI/CD automatizado, nunca en tu máquina local |

### Cambiar el modo default

```json
// .claude/settings.json
{
  "permissions": {
    "defaultMode": "plan"
  }
}
```

```bash
# Abrir con un modo específico
claude --permission-mode plan
claude --permission-mode acceptEdits
```

---

## Reglas allow / deny

Puedes pre-aprobar o bloquear herramientas específicas:

### Formato de las reglas

```json
// .claude/settings.json
{
  "permissions": {
    "allow": [
      "Read",
      "Bash(pytest *)",
      "Bash(pip install *)",
      "Bash(git add *)",
      "Bash(git commit *)",
      "Edit(src/**/*.py)"
    ],
    "deny": [
      "Bash(git push *)",
      "Bash(rm -rf *)",
      "Edit(.env)",
      "Edit(.git/**)"
    ]
  }
}
```

### Patrones disponibles

| Patrón | Qué hace |
|--------|----------|
| `Read` | Permite leer cualquier archivo |
| `Bash(npm run *)` | Permite cualquier `npm run <algo>` |
| `Bash(* --help *)` | Permite cualquier comando con `--help` |
| `Edit(src/**/*.py)` | Permite editar .py dentro de src/ |
| `WebFetch(domain:github.com)` | Permite fetch solo a github.com |
| `mcp__github__*` | Permite todas las herramientas del MCP de GitHub |

### Guardar reglas durante una sesión

Cuando Claude pide permiso para algo, aparece la opción "Sí, no volver a preguntar". Esto guarda automáticamente la regla en `.claude/settings.json`.

---

## El diálogo de permisos

Cuando Claude quiere ejecutar algo nuevo, muestra:

```
Claude quiere ejecutar:
  pytest tests/test_users.py -v

¿Permitir?
  [y] Sí, una vez
  [a] Sí, no volver a preguntar (guarda la regla allow)
  [n] No
```

La opción `a` es la más útil — guarda la regla permanentemente para ese comando en este proyecto. Para guardar reglas deny, editá `.claude/settings.json` directamente o usá `/permissions`.

---

## Prefijo `!` — bash directo

Para ejecutar comandos en el terminal sin pasar por el sistema de permisos de Claude:

```
! git status
! pytest tests/ -v
! cat logs/error.log
```

El output aparece en la conversación y Claude puede usarlo como contexto. Útil para compartir estado del sistema sin que Claude lo ejecute.

---

## Plan mode — el modo más seguro

En plan mode, Claude:
- Puede leer archivos y explorar el código
- Usa `AskUserQuestion` para aclarar dudas
- Presenta un plan detallado antes de actuar
- **No edita nada** hasta que apruebes el plan

```bash
# Iniciar en plan mode
claude --permission-mode plan

# Cambiar a plan mode durante la sesión
Shift+Tab (hasta que el indicador diga "plan")
```

Flujo típico con plan mode:
1. Le pides un refactor complejo
2. Claude explora el código (solo lectura)
3. Te presenta el plan paso a paso
4. Apruebas o ajustas
5. Claude ejecuta

---

## Scopes de configuración

Los permisos se pueden configurar en distintos niveles:

| Archivo | Alcance | Qué define | Quién lo ve |
|---------|---------|------------|-------------|
| `~/.claude/settings.json` | Todos tus proyectos | **Tu modo de trabajo base** — defaultMode, hooks personales, permisos que siempre quieres | Solo tú |
| `.claude/settings.json` | Este proyecto | **Reglas del proyecto** — permisos para las herramientas del repo, hooks de calidad | Todo el equipo (git) |
| `.claude/settings.local.json` | Este proyecto | **Tus overrides locales** — modelo preferido, permisos extra personales | Solo tú (.gitignore) |
| Política administrada | Toda la org | Restricciones que no se pueden sobreescribir | Admin |

**Precedencia**: política > CLI flags > settings.local > settings.json > settings globales

### Qué va en cada archivo

| Archivo | Ejemplos de qué incluir | Efecto en el perfil |
|---------|------------------------|---------------------|
| `~/.claude/settings.json` (global) | `defaultMode: plan` para novatos, `defaultMode: acceptEdits` para expertos, hooks de notificación | Define cómo Claude opera contigo en cualquier proyecto |
| `.claude/settings.json` (equipo) | Permisos para `pytest`, `pip`, hooks de autopep8, deny de `git push` | Define qué puede hacer Claude en este repo específico |
| `.claude/settings.local.json` (tuyo) | Modelo preferido, `Bash(open *)`, `Bash(code *)` | Tus overrides sobre las reglas del equipo |

### Flujo para un dev nuevo

```bash
git clone <repo>
cp .claude/settings.local.json.example .claude/settings.local.json
# editar con tus preferencias (modelo, atajos, etc.)
claude
```

El `settings.local.json` está en `.gitignore` — nunca se sube al repo.

---

## Deep Dive

---

## Pruébalo ahora

1. **Cicla entre modos**: En Claude Code, presiona `Shift+Tab` tres veces. Observa cómo cambia el indicador en el prompt. Deja el modo en `plan`.

2. **Pide un cambio en plan mode**: Con plan mode activo, pídele a Claude que "arregle el bug de 404 en routes/users.py". Observa que presenta el plan sin ejecutar nada. Apruébalo o cancélalo.

3. **Guarda una regla durante la sesión**: Pídele a Claude que corra `pytest`. Cuando aparezca el diálogo de permiso, elige "Sí, no volver a preguntar". Verifica que la regla quedó guardada en `.claude/settings.json`.

---

### Sandboxing a nivel de OS

Para mayor aislamiento, puedes activar sandboxing que restringe lo que los subprocesos de Bash pueden hacer:

```bash
# Activar desde el menú de configuración
/config → Sandbox
```

Esto usa mecanismos del OS (seccomp en Linux, sandbox en macOS) para limitar el acceso al filesystem y red de los procesos que Claude ejecuta.

### Permisos para herramientas MCP

```json
{
  "permissions": {
    "allow": [
      "mcp__github__create_issue",
      "mcp__github__*",
      "mcp__*__read_*"
    ]
  }
}
```

### Modo `bypassPermissions` para automatización

Para pipelines de CI/CD donde no hay un humano aprobando:

```json
{
  "permissions": {
    "defaultMode": "bypassPermissions",
    "allow": ["Read", "Bash(pytest *)", "Bash(git *)"]
  }
}
```

Con `bypassPermissions`, Claude ejecuta sin prompts de confirmación. Úsalo solo en entornos aislados (contenedores, CI) — nunca en tu máquina local.

### Auditar qué permisos están activos

```bash
# Ver hooks y permisos configurados
/hooks
/memory
```

O revisar directamente:
```bash
cat .claude/settings.json
cat ~/.claude/settings.json
```

---

← [03 — CLAUDE.md](03-claude-md.md) | [05 — Workflows →](05-workflows.md)
