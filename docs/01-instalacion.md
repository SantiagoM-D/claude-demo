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

| Superficie | Qué es |
|-----------|--------|
| **VS Code** | Extensión nativa con panel visual: revisás el plan antes de aprobar, ves los diffs inline, usás `@archivo` directamente desde el editor |
| **JetBrains** *(beta)* | Plugin para IntelliJ, PyCharm, WebStorm y el resto de la familia. Requiere tener el CLI instalado — el plugin es una interfaz sobre el mismo motor |
| **Remote Control** | Continuás una sesión activa desde cualquier navegador o celular. La sesión sigue corriendo en tu máquina — vos solo la controlás de forma remota |
| **GitHub Actions / CI** | Claude Code corre en pipelines de CI sin interfaz humana, con `bypassPermissions` y una lista explícita de herramientas permitidas |
| **Desktop App** | Acceso desde la app de escritorio de Claude, con integración a archivos locales |

Para este demo usamos el CLI de terminal — es la superficie más completa y la que funciona igual en todos los entornos.

---

## Actualizaciones

Claude Code se actualiza automáticamente. Para forzar una actualización:

```bash
claude update
```

---

## Deep Dive

### Cuentas y sesiones

```bash
# Login — abre el navegador para autenticarte
claude auth login

# Ver con qué cuenta estás conectado
claude auth status

# Logout
claude auth logout

# Múltiples perfiles (personal y trabajo en la misma máquina)
claude auth login --profile work
claude --profile work   # abre Claude con ese perfil
```

### Continuar una sesión desde otro dispositivo

Si tenés una sesión activa en tu máquina y querés seguir desde el celular o una pestaña del navegador, Remote Control te conecta sin interrumpir lo que está corriendo:

1. En la sesión activa: `/remote` — genera un link
2. Abrís el link desde cualquier navegador o la app mobile de Claude
3. La sesión sigue corriendo en tu máquina — vos la controlás de forma remota

Útil para revisar el progreso de una tarea larga sin estar en la computadora.

---

← [00 — Conceptos previos](00-conceptos-previos.md) | [02 — Slash commands →](02-comandos.md)
