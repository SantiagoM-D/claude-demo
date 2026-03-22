# 09 — Perfiles de interacción

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [08 — Agentes](08-agentes.md) | Siguiente: [10 — MCP](10-mcp.md)
>
> **Lo esencial**: El resultado de cada sesión es la intersección de todas las capas de configuración activas. Entender qué hace cada capa te permite construir un "perfil de interacción" adaptado a tu nivel y proyecto — sin repetir las mismas instrucciones en cada prompt.
>
> **Comandos clave**: `/memory`, `/config`, `~/.claude/CLAUDE.md`
>
> **Ejercicio rápido**: Abre `~/.claude/CLAUDE.md` (o créalo si no existe) y escribe dos líneas sobre cómo prefieres trabajar. Observa cómo cambia el tono de las respuestas.

---

## El modelo mental: capas que se superponen

Cada sesión de Claude Code es el resultado de todas las capas activas en ese momento:

```
~/.claude/CLAUDE.md          → quién eres (nivel, estilo, preferencias)
~/.claude/settings.json      → qué puede hacer Claude contigo (permisos base)
~/.claude/skills/            → comandos personales que tienes siempre
~/.claude/agents/            → agentes con tu estilo personal
~/.claude.json               → MCPs que usas en todos los proyectos
         ↓
.claude/CLAUDE.md            → qué es este proyecto (stack, convenciones)
.claude/settings.json        → permisos y hooks del equipo
.claude/skills/              → comandos del equipo
.claude/agents/              → agentes del proyecto
.mcp.json                    → MCPs del proyecto
         ↓
auto-memory                  → qué aprendió Claude de tus patrones
─────────────────────────────────────────────────────────
resultado de la sesión = intersección de todo esto
```

**El proyecto puede sobrescribir cualquier capa global. Prioridad: proyecto > global.**

---

## Mapa completo de scopes

Todas las capas de configuración tienen scope global y de proyecto:

| Capa | Global `~/.claude/` | Proyecto `.claude/` | Local `.claude/*.local` |
|------|--------------------|--------------------|------------------------|
| Instrucciones | `~/.claude/CLAUDE.md` | `.claude/CLAUDE.md` | — |
| Rules | `~/.claude/rules/*.md` | `.claude/rules/*.md` | — |
| Settings + Permisos + Hooks | `~/.claude/settings.json` | `.claude/settings.json` | `.claude/settings.local.json` |
| Skills | `~/.claude/skills/` | `.claude/skills/` | — |
| Agents | `~/.claude/agents/` | `.claude/agents/` | — |
| MCP | `~/.claude.json` | `.mcp.json` | entrada en `~/.claude.json` |
| Keybindings | `~/.claude/keybindings.json` | — (solo global) | — |
| Auto-memory | `~/.claude/projects/<proj>/memory/` | `.claude/agent-memory/` | `.claude/agent-memory-local/` |

---

## Por qué importa el orden de capas

Cada capa condiciona el espacio de posibilidades de la siguiente:

1. **El global define el tono base** — cómo Claude se comunica contigo en cualquier proyecto
2. **El proyecto restringe y especializa** — convenciones, herramientas permitidas, hooks de calidad
3. **Lo local ajusta** — tus overrides sobre el equipo sin tocar el repo
4. **Auto-memory refina** — Claude aprende tus patrones sin que hagas nada explícito

Si el global dice "explícame cada cambio" y el proyecto no lo contradice, Claude explica en todos los proyectos. Si el proyecto dice "respuestas concisas", esa instrucción gana dentro de ese repo.

---

## Tres perfiles con configuración completa

| Perfil | Global (`~/.claude/CLAUDE.md`) | Settings global | Auto-memory |
|--------|-------------------------------|-----------------|-------------|
| **Novice** | Explica cada cambio, avisa riesgos, usa analogías | `defaultMode: plan` | Activada — aprende qué conceptos cuestan |
| **Intermediate** | Convenciones preferidas, sin sobre-explicar | `defaultMode: default` | Activada — refina patrones de trabajo |
| **Expert** | Solo restricciones técnicas, máxima concisión | `defaultMode: acceptEdits` | Opcional |

---

## Templates listos para copiar

Los archivos en `examples/profiles/` están listos para usar:

```
examples/profiles/
├── novice.CLAUDE.md              ← copiar a ~/.claude/CLAUDE.md
├── intermediate.CLAUDE.md        ← copiar a ~/.claude/CLAUDE.md
├── expert.CLAUDE.md              ← copiar a ~/.claude/CLAUDE.md
├── novice.settings.json          ← copiar a ~/.claude/settings.json
├── expert.settings.json          ← copiar a ~/.claude/settings.json
├── global-skill-explain-code.md  ← copiar a ~/.claude/skills/explain-code.md
└── global-agent-code-reviewer.md ← copiar a ~/.claude/agents/code-reviewer.md
```

### Perfil novice — configuración completa

```bash
# 1. Instrucciones
cp examples/profiles/novice.CLAUDE.md ~/.claude/CLAUDE.md

# 2. Settings (plan mode por defecto, deny de comandos destructivos)
cp examples/profiles/novice.settings.json ~/.claude/settings.json

# 3. Skill global para aprender
mkdir -p ~/.claude/skills
cp examples/profiles/global-skill-explain-code.md ~/.claude/skills/explain-code.md
```

Resultado: Claude opera en plan mode por defecto (solo actúa cuando apruebas), explica cada cambio con analogías, y tienes `/explain-code` disponible en cualquier proyecto.

### Perfil expert — configuración completa

```bash
# 1. Instrucciones mínimas
cp examples/profiles/expert.CLAUDE.md ~/.claude/CLAUDE.md

# 2. Settings (auto-accept edits, sin confirmaciones innecesarias)
cp examples/profiles/expert.settings.json ~/.claude/settings.json

# 3. Agente de review con tu estilo personal
mkdir -p ~/.claude/agents
cp examples/profiles/global-agent-code-reviewer.md ~/.claude/agents/code-reviewer.md
```

Resultado: Claude acepta ediciones sin preguntar, respuestas sin preámbulo, y tienes tu estilo de code review personalizado disponible en todos los proyectos.

---

## Cómo evoluciona el perfil

- **El global lo escribes tú** — una vez, o cuando tu nivel cambia
- **El proyecto lo escribe el equipo** — convenciones compartidas en git
- **Lo local** — tus ajustes sobre el equipo sin afectar el repo
- **Auto-memory crece sola** — Claude aprende tus patrones entre sesiones

El ciclo natural: empiezas con novice → a medida que confías, pasas a intermediate → cuando ya no necesitas explicaciones, expert.

---

## Deep Dive

### Detectar si el perfil está mal calibrado

**Claude sobre-explica** → tu CLAUDE.md global tiene demasiadas instrucciones de "explica todo". Simplifica o ajusta `defaultMode` a `default`.

**Claude sub-explica o asume demasiado** → el CLAUDE.md del proyecto tiene instrucciones de concisión que están sobreescribiendo el global. Revisa `.claude/CLAUDE.md` del repo.

**Claude hace cambios sin preguntar** → `defaultMode` está en `acceptEdits` o `bypassPermissions`. Cámbialo con `Shift+Tab` o en settings.

### Ver el perfil activo en cualquier sesión

```bash
# Ver qué CLAUDE.md y memoria está cargada
/memory

# Ver permisos y hooks activos
/hooks
```

### Resetear el perfil

```bash
# Limpiar la auto-memory de un proyecto
rm -rf ~/.claude/projects/<nombre-del-proyecto>/memory/

# Editar el CLAUDE.md global
/memory   # abre el editor con el global al final
```

### Perfiles para trabajo en equipo con distintos niveles

El equipo puede tener un `.claude/CLAUDE.md` compartido con las convenciones técnicas, y cada dev tiene su propio `~/.claude/CLAUDE.md` con su nivel de explicación preferido:

```
Dev novice:  ~/.claude/CLAUDE.md = "explica cambios" + .claude/CLAUDE.md = "FastAPI, pytest"
Dev expert:  ~/.claude/CLAUDE.md = "conciso"         + .claude/CLAUDE.md = "FastAPI, pytest"
```

El resultado: mismo proyecto, mismas convenciones técnicas, comunicación adaptada a cada persona.

---

← [08 — Agentes](08-agentes.md) | [10 — MCP →](10-mcp.md)
