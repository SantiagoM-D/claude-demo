# Claude Code — Guía de aprendizaje

Bienvenido al repositorio de demo para dominar Claude Code. Este repo tiene todo lo que necesitas para pasar de cero a productivo, con una ruta de 2 horas como hilo conductor y la opción de profundizar en cada tema.

## Qué hay aquí

| Carpeta | Qué es |
|---------|--------|
| `docs/` | Guía completa organizada en secciones con capas de profundidad |
| `demo-app/` | FastAPI app con bugs intencionales para practicar los ejercicios |
| `examples/` | Configuraciones listas para copiar: hooks, skills, settings |

---

## Ruta de 2 horas

Sigue esta tabla en orden. Cada sección tiene un bloque de resumen al tope — solo lee ese bloque y continúa al siguiente. Si algo te genera curiosidad, el contenido extendido está en el mismo archivo más abajo.

| # | Tema | Tiempo | Acumulado | Sección |
|---|------|--------|-----------|---------|
| 0 | Marco mental: contexto y git | ~10 min | 0:10 | [00 — Conceptos previos](docs/00-conceptos-previos.md) |
| 1 | Instalación y primer comando | ~5 min | 0:15 | [01 — Instalación](docs/01-instalacion.md) |
| 2 | Slash commands y atajos | ~10 min | 0:25 | [02 — Comandos](docs/02-comandos.md) |
| 3 | CLAUDE.md y memoria | ~10 min | 0:35 | [03 — CLAUDE.md](docs/03-claude-md.md) |
| 4 | Permisos y modos | ~10 min | 0:45 | [04 — Permisos](docs/04-permisos.md) |
| 5 | Workflows reales con la demo-app | ~30 min | 1:15 | [05 — Workflows](docs/05-workflows.md) |
| 6 | Skills — comandos reutilizables | ~10 min | 1:25 | [06 — Skills](docs/06-skills.md) |
| 7 | Hooks — automatización determinista | ~10 min | 1:35 | [07 — Hooks](docs/07-hooks.md) |
| 8 | Agentes y subagentes | ~10 min | 1:45 | [08 — Agentes](docs/08-agentes.md) |
| 9 | MCP — conectar herramientas externas | ~10 min | 1:55 | [09 — MCP](docs/09-mcp.md) |
| 10 | Avanzado: worktrees y context | ~10 min | 2:05 | [10 — Avanzado](docs/10-avanzado.md) |

---

## Rutas alternativas

**Solo quiero ver comandos** → Empieza en [02 — Comandos](docs/02-comandos.md)

**Quiero automatizar con hooks** → Lee [03 — CLAUDE.md](docs/03-claude-md.md) → [07 — Hooks](docs/07-hooks.md)

**Quiero conectar APIs externas** → Lee [04 — Permisos](docs/04-permisos.md) → [09 — MCP](docs/09-mcp.md)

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
