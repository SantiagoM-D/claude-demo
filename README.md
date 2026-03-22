# Claude Code — Guía de aprendizaje

Bienvenido al repositorio de demo para dominar Claude Code. Este repo tiene todo lo que necesitas para pasar de cero a productivo, con una ruta de 2 horas como hilo conductor y la opción de profundizar en cada tema.

## Qué hay aquí

| Carpeta | Qué es |
|---------|--------|
| `docs/` | Guía completa organizada en secciones con capas de profundidad |
| `demo-app/` | FastAPI app con bugs intencionales para practicar los ejercicios |
| `examples/` | Configuraciones listas para copiar: hooks, skills, settings |

---

## Cómo empezar

```bash
git clone <url-del-repo>
cd claude-demo/
```

Eso es todo. El repo ya incluye la `demo-app/` y los `examples/`. No necesitas `git init` — el historial ya está.

---

## Ruta de 2 horas

Sigue esta tabla en orden. Cada sección tiene un bloque de resumen al tope — solo lee ese bloque y continúa al siguiente. Si algo te genera curiosidad, el contenido extendido está en el mismo archivo más abajo.

| # | Tema | Tiempo | Acumulado | Qué aprenderás | Sección |
|---|------|--------|-----------|----------------|---------|
| 0 | Marco mental | ~10 min | 0:10 | Por qué el contexto condiciona la respuesta. Git como red de seguridad que te da libertad para trabajar con más autonomía. | [00 — Conceptos previos](docs/00-conceptos-previos.md) |
| 1 | Instalación | ~5 min | 0:15 | Instalar el CLI, autenticarse, primer `claude` en un proyecto. Superficies disponibles (VS Code, web, desktop). | [01 — Instalación](docs/01-instalacion.md) |
| 2 | Comandos y atajos | ~10 min | 0:25 | Los slash commands más usados (`/clear`, `/commit`, `/compact`). Atajos de teclado esenciales. Prefijos `!` y `@`. | [02 — Comandos](docs/02-comandos.md) |
| 3 | CLAUDE.md | ~10 min | 0:35 | Escribir instrucciones permanentes para el proyecto. Generar un CLAUDE.md con `/init`. El sistema de auto-memory. | [03 — CLAUDE.md](docs/03-claude-md.md) |
| 4 | Permisos | ~10 min | 0:45 | Modos de ejecución (plan, auto-accept, default). Reglas allow/deny. Qué compartir en equipo vs. configurar localmente. | [04 — Permisos](docs/04-permisos.md) |
| 5 | Workflows | ~30 min | 1:15 | Bug fixing, refactoring, generación de tests y code review con la demo-app. El arte del prompt con contexto rico — ejemplo real con pipeline de datos. | [05 — Workflows](docs/05-workflows.md) |
| 6 | Skills | ~10 min | 1:25 | Crear comandos reutilizables con `/nombre`. Encapsular workflows de equipo en archivos `.md`. | [06 — Skills](docs/06-skills.md) |
| 7 | Hooks | ~10 min | 1:35 | Automatización determinista: formatear código, bloquear comandos peligrosos, notificaciones. Exit codes para controlar el flujo. | [07 — Hooks](docs/07-hooks.md) |
| 8 | Agentes | ~10 min | 1:45 | Delegar tareas a subagentes especializados. Crear agentes custom. Trabajo paralelo con worktree isolation. | [08 — Agentes](docs/08-agentes.md) |
| 9 | Perfiles | ~10 min | 1:55 | Cómo todas las capas de configuración se combinan para crear tu perfil de interacción. Templates para novice, intermediate y expert. | [09 — Perfiles](docs/09-perfiles.md) |
| 10 | MCP | ~10 min | 2:05 | Conectar Claude a GitHub, bases de datos, Slack. Instalar servidores MCP. Crear un servidor propio para herramientas internas. | [10 — MCP](docs/10-mcp.md) |
| 11 | Avanzado | ~10 min | 2:15 | Worktrees para trabajo paralelo sin conflictos. Gestión del contexto en sesiones largas. Configuración avanzada de settings. | [11 — Avanzado](docs/11-avanzado.md) |

---

## Rutas alternativas

**Solo quiero ver comandos** → Empieza en [02 — Comandos](docs/02-comandos.md)

**Quiero automatizar con hooks** → Lee [03 — CLAUDE.md](docs/03-claude-md.md) → [07 — Hooks](docs/07-hooks.md)

**Quiero conectar APIs externas** → Lee [04 — Permisos](docs/04-permisos.md) → [10 — MCP](docs/10-mcp.md)

**Quiero entender la teoría primero** → [00 — Conceptos previos](docs/00-conceptos-previos.md) (no te saltes esto)

---

## La demo-app

La carpeta `demo-app/` tiene una API FastAPI funcional con bugs intencionales. Se usa en la sección de workflows para practicar:
- Bug fixing
- Refactoring
- Generación de tests
- Code review con subagentes
- Hooks de formateo automático

Ver [demo-app/README.md](demo-app/README.md) para instrucciones de setup.

---

## Configuraciones de ejemplo

La carpeta `examples/` tiene archivos listos para copiar:
- `CLAUDE.md.template` — plantilla para proyectos Python
- `settings.json.example` — permisos comunes configurados
- `hooks/` — hooks para formatear código, bloquear comandos, enviar notificaciones
- `skills/` — skills para revisar código Python y correr tests
- `agents/` — templates de agentes para tests y code review
- `hooks/` — auto-formato, bloqueo de comandos peligrosos, notificaciones de escritorio
- `profiles/` — templates de CLAUDE.md y settings.json para perfiles novice, intermediate y expert
- `mcp/` — configuración de MCP (GitHub, PostgreSQL)
