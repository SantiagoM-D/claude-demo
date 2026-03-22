# 07 — Hooks — automatización determinista

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [06 — Skills](06-skills.md) | Siguiente: [08 — Agentes](08-agentes.md)
>
> **Lo esencial**: Los hooks son scripts que se ejecutan automáticamente en respuesta a eventos de Claude (antes/después de editar un archivo, antes de ejecutar un comando, etc.). Son deterministas — siempre corren, independientemente de lo que Claude decida. El caso de uso más común: formatear código automáticamente después de cada edición.
>
> **Comandos clave**: `/hooks`, configurar en `.claude/settings.json`
>
> **Ejercicio rápido**: Agrega el hook de auto-formato de examples/hooks/auto-format.json a tu .claude/settings.json y edita un archivo Python para ver el efecto.

---

## ¿Por qué hooks?

Claude es probabilístico — puede que recuerde formatear el código, puede que no. Los hooks son deterministas — siempre se ejecutan.

Úsalos para comportamientos que deben ocurrir **siempre**, sin depender de que Claude lo recuerde:
- Formatear código después de editar
- Bloquear comandos peligrosos
- Enviar notificaciones cuando Claude termina
- Correr linters automáticamente
- Hacer log de todas las acciones de Claude

---

## Eventos disponibles

| Evento | Cuándo se dispara |
|--------|-------------------|
| `PostToolUse` | Después de que Claude usa una herramienta (exitosamente) |
| `PreToolUse` | Antes de que Claude use una herramienta |
| `SessionStart` | Al iniciar o reanudar una sesión |
| `Notification` | Cuando Claude necesita atención (pide permiso, termina tarea) |

Los más útiles para empezar: `PostToolUse` y `PreToolUse`.

---

## Estructura de configuración

Los hooks van en `.claude/settings.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "autopep8 --in-place \"$(echo $CLAUDE_TOOL_INPUT | python3 -c \"import sys,json; print(json.load(sys.stdin)['file_path'])\")\""
          }
        ]
      }
    ]
  }
}
```

### El matcher

El `matcher` es una expresión regular contra el nombre de la herramienta:
- `"Edit"` — solo cuando Claude edita archivos
- `"Edit|Write"` — cuando edita o crea archivos
- `"Bash"` — cuando Claude ejecuta comandos
- `".*"` — todos los eventos

---

## Hook 1: Auto-formato después de editar Python

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "FILE=$(echo $CLAUDE_TOOL_INPUT | python3 -c \"import sys,json; d=json.load(sys.stdin); print(d.get('file_path',''))\"); if [[ \"$FILE\" == *.py ]]; then autopep8 --in-place \"$FILE\"; fi"
          }
        ]
      }
    ]
  }
}
```

Efecto: cada vez que Claude edita un `.py`, autopep8 lo formatea automáticamente. Claude ni siquiera sabe que pasó.

---

## Hook 2: Bloquear comandos peligrosos

Crea un script `hooks/block-dangerous.sh`:

```bash
#!/bin/bash
# Recibe el input como JSON en stdin
INPUT=$(cat)
COMMAND=$(echo "$INPUT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tool_input',{}).get('command',''))")

# Patrones bloqueados
DANGEROUS_PATTERNS=(
  "rm -rf"
  "DROP TABLE"
  "git push --force"
  "truncate"
  "> /dev/sda"
)

for pattern in "${DANGEROUS_PATTERNS[@]}"; do
  if echo "$COMMAND" | grep -qi "$pattern"; then
    echo "Bloqueado: comando peligroso detectado: $pattern" >&2
    exit 2  # exit 2 = bloquear la acción
  fi
done

exit 0  # exit 0 = permitir
```

Configurar en settings.json:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/block-dangerous.sh"
          }
        ]
      }
    ]
  }
}
```

---

## Hook 3: Notificación cuando Claude termina

### Linux (notify-send)

```json
{
  "hooks": {
    "Notification": [
      {
        "matcher": "idle_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "notify-send 'Claude Code' 'Tarea completada — revisa el resultado'"
          }
        ]
      }
    ]
  }
}
```

### macOS

```bash
osascript -e 'display notification "Tarea completada" with title "Claude Code"'
```

---

## Códigos de salida

Los hooks controlan el flujo con su exit code:

| Exit code | Significado |
|-----------|-------------|
| `0` | Permitir la acción. Si hay output en stdout, Claude lo lee como contexto |
| `2` | Bloquear la acción. El stderr se convierte en feedback para Claude |
| Otro | Error del hook — la acción procede igualmente |

El exit code `2` es poderoso: puedes bloquear una acción Y explicarle a Claude por qué, para que lo intente de otra forma.

```bash
echo "Este comando está bloqueado. Usa 'pytest tests/' en lugar de ejecutar pytest directamente" >&2
exit 2
```

---

## Ver hooks configurados

```bash
/hooks
```

Muestra todos los hooks activos agrupados por evento.

---

## Scope: global vs proyecto

Los hooks van en `settings.json` — cada nivel tiene sus propios hooks:

| Archivo | Alcance | Qué tiene sentido aquí |
|---------|---------|----------------------|
| `~/.claude/settings.json` | Todos tus proyectos | **Notificaciones, preferencias personales**: alertas de escritorio, hooks que dependen de tu entorno local |
| `.claude/settings.json` | Este proyecto (equipo) | **Calidad de código**: auto-formato, bloquear comandos peligrosos, linters del repo |
| `.claude/settings.local.json` | Este proyecto, solo tú | **Overrides locales**: hooks que dependen de tu setup específico (editor, paths) |

**Regla práctica**: si el hook necesita una herramienta instalada en tu máquina (notificador, editor) → global. Si protege el código del repo (formateo, bloqueos) → proyecto.

### Ejemplo: notificación en settings global

```json
// ~/.claude/settings.json
{
  "hooks": {
    "Notification": [
      {
        "matcher": "idle_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "notify-send 'Claude Code' 'Listo — revisa el resultado'"
          }
        ]
      }
    ]
  }
}
```

### Ejemplo: auto-formato en settings del proyecto

```json
// .claude/settings.json  (se sube a git — todo el equipo lo tiene)
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "FILE=$(echo $CLAUDE_TOOL_INPUT | python3 -c \"import sys,json; d=json.load(sys.stdin); print(d.get('file_path',''))\"); if [[ \"$FILE\" == *.py ]]; then autopep8 --in-place \"$FILE\"; fi"
          }
        ]
      }
    ]
  }
}
```

---

## Deep Dive

---

## Pruébalo ahora

1. **Instala el hook de auto-formato**: Copia el contenido de `examples/hooks/auto-format.json` a la sección `"hooks"` de `.claude/settings.json`. Pídele a Claude que modifique cualquier `.py` de la demo-app — el archivo debería formatearse automáticamente después de la edición.

2. **Instala el hook de notificaciones**: Copia `examples/hooks/notify.sh` al proyecto y configura el hook `Notification` en tu `~/.claude/settings.json` global (ver `examples/hooks/notify.sh` para las instrucciones). Pídele a Claude una tarea que tarde unos segundos y observa la notificación de escritorio.

3. **Verifica los hooks activos**: Corre `/hooks` para ver todos los hooks configurados agrupados por evento. Compara lo que ves con lo que tienes en `.claude/settings.json`.

---

### Variables de entorno disponibles en hooks

| Variable | Contenido |
|----------|-----------|
| `$CLAUDE_TOOL_NAME` | Nombre de la herramienta (`Edit`, `Bash`, etc.) |
| `$CLAUDE_TOOL_INPUT` | JSON con los argumentos de la herramienta |
| `$CLAUDE_SESSION_ID` | ID de la sesión actual |
| `stdin` | También recibe el input como JSON |

### Hook de tipo prompt (LLM-based)

Para casos donde necesitas razonamiento:

```json
{
  "type": "prompt",
  "prompt": "El siguiente comando está a punto de ejecutarse: $CLAUDE_TOOL_INPUT. ¿Tiene algún riesgo de seguridad? Responde con JSON: {\"ok\": true/false, \"reason\": \"...\"}",
  "model": "claude-haiku-4-5-20251001"
}
```

Útil para validaciones que requieren juicio, pero ten en cuenta que agrega latencia.

### Hook para re-inyectar contexto después de /compact

```json
{
  "hooks": {
    "PostCompact": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "echo 'Contexto post-compact: el proyecto usa FastAPI, tests con pytest, ver CLAUDE.md para detalles'"
          }
        ]
      }
    ]
  }
}
```

El stdout del hook se agrega al contexto como mensaje del usuario.

### Debugging de hooks

```bash
# Ver si el hook está disparando
CLAUDE_DEBUG=hooks claude

# Test manual del script
echo '{"file_path": "test.py"}' | bash .claude/hooks/block-dangerous.sh
```

---

← [06 — Skills](06-skills.md) | [08 — Agentes →](08-agentes.md)
