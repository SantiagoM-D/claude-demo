# 01 — Instalación y primer comando

> **Ruta 2h** | Tiempo: ~5 min | Anterior: [00 — Conceptos previos](00-conceptos-previos.md) | Siguiente: [02 — Comandos](02-comandos.md)
>
> **Lo esencial**: Claude Code es un CLI. Se instala con un comando, se autentica con tu cuenta de Anthropic, y se usa corriendo `claude` dentro de tu proyecto.
>
> **Comandos clave**: `curl -fsSL https://claude.ai/install.sh | bash`, `claude`, `claude --help`
>
> **Ejercicio rápido**: Instala Claude Code y corre `claude --help` para ver las opciones disponibles.

---

## Instalación

### macOS / Linux / WSL (recomendado)

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

### Windows (PowerShell)

```powershell
irm https://claude.ai/install.ps1 | iex
```

### Homebrew (macOS)

```bash
brew install --cask claude-code
```

### Verificar instalación

```bash
claude --version
claude --help
```

---

## Autenticación

> Todos estos comandos van en el **terminal**, antes de abrir una sesión.

La primera vez que corres `claude`, te pide autenticarte. Tienes tres opciones:

| Método | Cuándo usarlo |
|--------|--------------|
| Cuenta Claude (claude.ai) | Uso personal, suscripción Pro/Max |
| API key de Anthropic Console | Proyectos de equipo, facturación por uso |
| AWS Bedrock / Google Vertex | Entornos enterprise con control de infraestructura |

```bash
# terminal — primera vez, abre el navegador para login
claude

# terminal — ver estado de autenticación
claude auth status

# terminal — cambiar cuenta / cerrar sesión
claude auth logout
```

---

## Primer uso

```bash
# terminal — navega a tu proyecto
cd mi-proyecto

# terminal — inicia Claude Code (abre la sesión interactiva)
claude
```

Claude lee el directorio actual. Si hay un `CLAUDE.md`, lo carga automáticamente.

A partir de aquí estás **dentro de la sesión** — lo que escribes va directo a Claude.

### Cómo distinguir dónde estás

| Contexto | Cómo se ve |
|----------|------------|
| Terminal normal | Prompt de tu shell: `$`, `>`, `❯` |
| Sesión de Claude | Prompt de Claude con indicador de modo |

Para salir de la sesión y volver al terminal: `Ctrl+D` o `/exit`.

### Flags al abrir la sesión — van en el terminal

```bash
# terminal — abre en modo solo lectura (Claude analiza pero no edita)
claude --permission-mode plan

# terminal — ejecuta una tarea y cierra sin abrir sesión interactiva
claude -p "resume qué hace este proyecto"
```

### Comandos dentro de la sesión — van en Claude

```
/config       ← ver y cambiar modelo, tema, configuración
/help         ← lista de todos los comandos disponibles
! git status  ← ejecutar un comando de terminal sin salir de la sesión
```

---

## Superficies alternativas

Claude Code no es solo el CLI de terminal:

| Superficie | Cómo acceder |
|-----------|--------------|
| VS Code | Extensión "Claude Code" en el marketplace |
| JetBrains | Plugin en JetBrains Marketplace |
| Web | claude.ai/code (requiere suscripción) |
| Desktop App | Descarga desde claude.ai |

Para este demo usamos el CLI de terminal — es la superficie más completa y portable.

---

## Actualizaciones

Claude Code se actualiza automáticamente. Para forzar una actualización:

```bash
claude update
```

---

## Deep Dive

### Instalación en entornos sin internet

```bash
# Descarga el binario directamente
curl -fsSL https://claude.ai/install.sh -o install.sh
# Inspecciona el script antes de correrlo
cat install.sh
# Instala
bash install.sh
```

### Múltiples cuentas

Si necesitas alternar entre una cuenta personal y una de trabajo:

```bash
# Perfil de trabajo
claude auth login --profile work

# Cambiar de perfil
claude --profile work
```

### Variables de entorno

```bash
# API key directamente (sin login interactivo)
export ANTHROPIC_API_KEY=sk-ant-...
claude

# Forzar un modelo específico
export CLAUDE_MODEL=claude-opus-4-6
claude
```

### Integración con herramientas de terminal

Claude Code funciona bien con:
- `tmux` — múltiples sesiones en paralelo
- `zsh` / `fish` — autocomplete nativo
- Terminal multiplexers — ver worktrees en sección 10

---

← [00 — Conceptos previos](00-conceptos-previos.md) | [02 — Slash commands →](02-comandos.md)
