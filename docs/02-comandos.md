# 02 — Slash commands y atajos de teclado

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [01 — Instalación](01-instalacion.md) | Siguiente: [03 — CLAUDE.md](03-claude-md.md)
>
> **Lo esencial**: Los slash commands son el panel de control de Claude Code. Los más usados: `/help`, `/clear`, `/compact`, `/commit`. Los atajos de teclado más importantes: `Ctrl+C` (cancelar), `Ctrl+O` (ver razonamiento), `Shift+Tab` (cambiar modo de permisos).
>
> **Comandos clave**: `/help`, `/clear`, `/commit`, `/model`, `Ctrl+O`, `Shift+Tab`
>
> **Ejercicio rápido**: Corre `claude`, escribe `/help` y explora qué comandos hay disponibles.

---

## Slash commands principales

### Gestión de sesión

| Comando | Qué hace |
|---------|----------|
| `/help` | Lista todos los comandos disponibles |
| `/clear` | Limpia el contexto — nueva conversación desde cero |
| `/compact` | Comprime el historial de conversación (útil cuando el contexto se llena) |
| `/resume` | Retoma una sesión anterior (muestra un picker interactivo) |
| `/cost` | Muestra cuántos tokens y $ lleva la sesión |

### Configuración

| Comando | Qué hace |
|---------|----------|
| `/config` | Abre el menú de configuración interactivo — ver detalle abajo |
| `/model` | Cambia el modelo de IA para la sesión actual |
| `/fast` | Activa modo rápido — usa Haiku (más rápido, menos potente, más barato) |
| `/memory` | Abre para editar los archivos CLAUDE.md activos en la sesión — primero el del proyecto (`./CLAUDE.md`), luego el global (`~/.claude/CLAUDE.md`). Si la auto-memory está activada (ver `/config`), también muestra las notas que Claude ha guardado automáticamente sobre tu proyecto entre sesiones |

#### Qué puedes configurar con `/config`

| Opción | Qué controla | Equivalente |
|--------|-------------|-------------|
| **Modelo** | Cambia entre Opus, Sonnet, Haiku | `/model` |
| **Modo de permisos** | `default` / `acceptEdits` / `plan` — cuándo Claude pide confirmación | `Shift+Tab` para ciclar |
| **Tema** | `dark`, `light`, `system` — colores del diff y el prompt | — |
| **Extended thinking** | Muestra u oculta el razonamiento interno | `Alt+T` |
| **Sandbox** | Aísla los subprocesos de Bash a nivel de OS | — |
| **Notificaciones** | Alertas de escritorio cuando Claude termina o necesita input | hooks de `Notification` |
| **Vim mode** | Navegación estilo Vim en el prompt de entrada | `/vim` |
| **Auto-memory** | Activa/desactiva que Claude guarde sus propias notas | — |

Lo que cambies en `/config` se guarda en alguno de estos archivos según el alcance:

| Archivo | Alcance | Efecto |
|---------|---------|--------|
| `~/.claude/settings.json` | **Global** — todos tus proyectos | Tus preferencias personales por defecto (modelo, tema, vim mode) |
| `.claude/settings.json` | **Proyecto** — este repo, todo el equipo | Reglas compartidas: permisos, hooks, modo de permisos del proyecto |
| `.claude/settings.local.json` | **Proyecto** — solo tú, no se sube a git | Tus overrides personales sobre el proyecto (modelo distinto, permisos extra) |

**Precedencia**: `settings.local.json` > `settings.json` del proyecto > `~/.claude/settings.json`

Por defecto `/config` escribe en el global (`~/.claude/`). Para moverlo al proyecto, edita `.claude/settings.json` manualmente. Ver detalle completo en [04 — Permisos](04-permisos.md#scopes-de-configuración).

### Código y git

| Comando | Qué hace |
|---------|----------|
| `/commit` | Genera y ejecuta un git commit con mensaje automático |
| `/init` | Genera un CLAUDE.md analizando el proyecto actual |
| `/review` | Revisión de código con subagente — comando nativo de Claude Code, sus instrucciones internas no son visibles ni editables. Si necesitas controlar exactamente qué revisa y cómo, crea una skill propia (ver [06 — Skills](06-skills.md)) |

### Información

| Comando | Qué hace |
|---------|----------|
| `/agents` | Lista los subagentes disponibles |
| `/hooks` | Muestra los hooks configurados por evento |
| `/skills` | Lista las skills disponibles |
| `/status` | Información de la sesión y tareas activas |

---

## Atajos de teclado esenciales

### Control de ejecución

| Atajo | Acción |
|-------|--------|
| `Ctrl+C` | Cancela la generación actual o limpia el input |
| `Ctrl+D` | Sale de Claude Code |
| `Ctrl+L` | Limpia la pantalla del terminal |

### Ver el razonamiento

| Atajo | Acción |
|-------|--------|
| `Ctrl+O` | Activa/desactiva modo verbose — muestra el razonamiento interno (gris/itálica) |
| `Alt+T` | Activa/desactiva el pensamiento extendido (extended thinking) |

### Cambiar modo de permisos

`Shift+Tab` cicla entre los tres modos sin salir de la sesión:

| Modo | Qué puede hacer Claude | Cuándo usarlo |
|------|----------------------|---------------|
| **normal** (default) | Leer, editar, ejecutar comandos — pide confirmación la primera vez que usa cada herramienta nueva | Trabajo del día a día |
| **plan** | Solo leer y analizar — no edita ni ejecuta nada hasta que apruebes el plan | Explorar código sin riesgo, entender un proyecto nuevo, revisar antes de un cambio grande |
| **auto-accept edits** | Leer, editar y crear archivos sin pedir confirmación — sí pide permiso para ejecutar comandos en bash | Cuando ya confías en lo que Claude está haciendo y quieres velocidad sin interrupciones |

El indicador de modo aparece en el prompt de Claude para que siempre sepas en cuál estás.

### Edición de texto

| Atajo | Acción |
|-------|--------|
| `Ctrl+K` | Borra hasta el final de línea |
| `Ctrl+U` | Borra toda la línea |
| `Alt+B` / `Alt+F` | Mueve cursor una palabra atrás/adelante |
| `Ctrl+R` | Búsqueda inversa en el historial |

### Multilinea

| Método | Funciona en |
|--------|-------------|
| `Shift+Enter` | iTerm2, WezTerm, Ghostty, Kitty |
| `Option+Enter` | macOS (default) |
| `\` + `Enter` | Universal |
| `Ctrl+J` | Todos |

### Otros

| Atajo | Acción |
|-------|--------|
| `Ctrl+V` | Pega imagen desde clipboard (¡sí, soporta imágenes!) |
| `Esc+Esc` | Rewind — resume/retrocede la conversación |
| `Alt+P` | Cambia modelo |

---

## Prefijos especiales en el prompt

| Prefijo | Comportamiento |
|---------|---------------|
| `/comando` | Ejecuta un slash command |
| `!comando` | Ejecuta directamente en bash, sin pasar por Claude |
| `@archivo` | Menciona un archivo (con autocomplete) |

El prefijo `!` es muy útil: `! git status` ejecuta el comando y el output aparece en la conversación, disponible como contexto para Claude.

---

## Vim mode

Si prefieres navegar el prompt con Vim:

```
/vim   ← activa/desactiva
```

Soporta los comandos principales: `i`, `a`, `dd`, `yy`, `p`, `w`, `b`, `gg`, `G`, movimiento con `hjkl`, text objects `iw`, `i"`, etc.

---

## Deep Dive

### Historial de sesiones

Claude Code guarda el historial de sesiones localmente:

```bash
# Ver sesiones anteriores
/resume

# Renombrar la sesión actual para encontrarla después
/rename "refactor-auth-module"
```

### Comandos en modo no interactivo

```bash
# Ejecutar una tarea y salir
claude -p "lista todos los archivos Python con más de 200 líneas"

# Con output JSON estructurado
claude -p --output-format json "extrae las funciones públicas de app.py"

# Pipe desde stdin
cat error.log | claude -p "identifica el problema principal"
git diff | claude -p "escribe un mensaje de commit"
```

### `/compact` — cuándo y por qué usarlo

El contexto tiene un límite. Cuando se acerca al límite:
- Claude empieza a "olvidar" las primeras partes de la conversación
- Las respuestas pueden volverse menos coherentes

`/compact` comprime el historial usando extended thinking para preservar lo más relevante. Después del compact, el contexto está limpio pero Claude "recuerda" lo esencial.

Alternativa: usar worktrees (sección 10) para tareas largas en contextos aislados.

### Configurar el terminal para Shift+Enter

```bash
# En Claude Code
/terminal-setup
```

Esto configura automáticamente el perfil de tu terminal para soportar `Shift+Enter` como nueva línea.

---

← [01 — Instalación](01-instalacion.md) | [03 — CLAUDE.md →](03-claude-md.md)
