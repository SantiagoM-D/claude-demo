# 08 — Agentes y subagentes

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [07 — Hooks](07-hooks.md) | Siguiente: [09 — Perfiles](09-perfiles.md)
>
> **Lo esencial**: Claude puede delegar tareas a subagentes — instancias especializadas de Claude con contexto propio. Los subagentes son útiles para tareas largas (no contaminan el contexto principal), para trabajo en paralelo, y para operaciones especializadas como explorar código o revisar seguridad.
>
> **Comandos clave**: `/agents`, `isolation: worktree` en frontmatter
>
> **Ejercicio rápido**: Corre `/agents` para ver los subagentes disponibles. Luego pídele a Claude que "revise los cambios recientes para problemas de seguridad" — observa cómo delega a un subagente.

---

## ¿Qué son los subagentes?

Son instancias de Claude que corren en un contexto separado. Cuando le pides a Claude algo que requiere trabajo especializado o que podría consumir mucho contexto, puede delegarlo a un subagente.

Beneficios:
- **Contexto aislado**: el subagente no ve la conversación principal
- **Especialización**: cada subagente tiene instrucciones específicas para su tarea
- **Paralelismo**: múltiples subagentes pueden trabajar en simultáneo
- **Protección de contexto**: tareas largas no "ensucian" el contexto principal

---

## Subagentes integrados

| Subagente | Qué hace | Cuándo se activa |
|-----------|----------|-----------------|
| `Explore` | Investiga código, busca archivos, responde preguntas sobre el codebase | "Explica cómo funciona X", "¿Dónde está Y?" |
| `Plan` | Diseña planes de implementación antes de ejecutar | Tareas complejas en plan mode |

### Activación automática vs explícita

Claude activa subagentes automáticamente cuando detecta que la tarea lo justifica. También puedes pedirlo explícitamente:

```
"Usa un subagente para revisar todos los archivos de tests y
reportar qué cobertura tiene cada módulo"
```

---

## Crear un subagente personalizado

Crea el archivo en `.claude/agents/`:

```
.claude/
└── agents/
    └── security-reviewer.md
```

```markdown
---
description: "Revisa código Python buscando vulnerabilidades de seguridad"
when: "cuando el usuario pida revisión de seguridad o antes de hacer merge"
tools: ["Read", "Bash"]
model: "claude-opus-4-6"
maxTurns: 15
---

Eres un experto en seguridad de aplicaciones Python/FastAPI.

Cuando se te pida revisar código:

1. Busca vulnerabilidades OWASP Top 10:
   - Injection (SQL, command injection)
   - Broken authentication
   - Sensitive data exposure
   - Missing input validation

2. Revisa el manejo de errores:
   - ¿Se exponen stack traces al cliente?
   - ¿Se loggean datos sensibles?

3. Revisa dependencias:
   - Corre `pip-audit` si está disponible
   - Identifica versiones con vulnerabilidades conocidas

4. Presenta un reporte con:
   - Severidad: Critical / High / Medium / Low
   - Archivo y línea exacta
   - Descripción del problema
   - Cómo solucionarlo

Sé específico. No hagas observaciones genéricas.
```

---

## Scope: global vs proyecto

| Ubicación | Alcance | Qué tiene sentido aquí |
|-----------|---------|----------------------|
| `~/.claude/agents/` | Todos tus proyectos | Agentes personales que usas siempre: tu estilo de code review, tu forma de explicar código |
| `.claude/agents/` | Este proyecto (equipo) | Agentes del proyecto: security-reviewer, test-generator, migration-helper |

### Memoria de agentes — tres scopes

Los subagentes también tienen su propia memoria persistente entre sesiones:

| Ubicación | Alcance |
|-----------|---------|
| `~/.claude/projects/<proj>/agent-memory/` | Memoria del agente para este proyecto, solo tuya |
| `.claude/agent-memory/` | Memoria del agente compartida con el equipo |
| `.claude/agent-memory-local/` | Memoria local solo tuya (en .gitignore) |

### Ejemplo: agente global de code review con estilo personal

Guarda en `~/.claude/agents/code-reviewer.md`:

```markdown
---
description: "Revisa código con mi estilo — prioriza legibilidad sobre optimización prematura"
when: "cuando pida review de código o antes de hacer commit"
tools: ["Read", "Bash"]
---

Revisa el código con estas prioridades (en orden):
1. ¿Es legible para alguien que lo ve por primera vez?
2. ¿Los nombres de variables y funciones explican su propósito?
3. ¿Hay lógica duplicada que podría extraerse?
4. ¿Los casos de error están manejados?
5. Solo al final: consideraciones de performance

Feedback directo y específico. Señala el problema y sugiere la mejora concreta.
No hagas observaciones genéricas como "considera refactorizar esto".
```

Disponible en cualquier proyecto. El equipo no lo ve — es tu estilo personal.

---

## Opciones de configuración

```yaml
---
description: "Descripción clara de cuándo usar este agente"
when: "cuándo Claude debería delegarle tareas"
tools: ["Read", "Bash", "Edit"]    # herramientas disponibles
model: "claude-opus-4-6"           # modelo a usar
maxTurns: 20                       # límite de iteraciones
isolation: "worktree"              # trabajar en copia aislada del repo
---
```

### `isolation: worktree`

Cuando un subagente tiene `isolation: worktree`, Claude crea automáticamente un git worktree temporal donde el agente trabaja. Los cambios no afectan el directorio principal hasta que los apruebas.

Útil para:
- Refactors grandes que quieres revisar antes de integrar
- Experimentos que pueden romper cosas
- Cambios paralelos en diferentes partes del código

---

## Ejemplo: subagente para generar tests

```markdown
---
description: "Genera tests comprehensivos para código Python"
tools: ["Read", "Write", "Bash"]
model: "claude-sonnet-4-6"
---

Eres un experto en testing de Python. Tu tarea es generar tests
comprehensivos usando pytest y httpx.

Para cada módulo que se te indique:
1. Lee el código fuente completo
2. Identifica todos los casos de uso (happy path + edge cases + errores)
3. Escribe tests que:
   - Sean independientes entre sí
   - Usen fixtures apropiados
   - Tengan nombres descriptivos
   - Incluyan docstrings explicando qué prueban
4. Corre `pytest` para verificar que pasen
5. Si algún test falla, corrígelo antes de reportar

Objetivo: cobertura >90% en el módulo analizado.
```

---

## Ejemplo: trabajo paralelo con worktrees

```bash
# Terminal 1: trabajar en feature nueva
claude --worktree feature-payments

# Terminal 2: trabajar en bugfix
claude --worktree bugfix-auth-timeout

# Ambos trabajan en paralelo, sin conflictos
# Cada uno tiene su propio directorio y rama de git
```

---

## Ver y gestionar agentes

```bash
# Ver subagentes disponibles
/agents

# En el prompt, referenciar explícitamente
"Usa el subagente security-reviewer para analizar routes/users.py"
```

---

## Deep Dive

---

## Pruébalo ahora

1. **Lista los subagentes disponibles**: Corre `/agents` para ver los subagentes integrados (`Explore`, `Plan`).

2. **Instala un agente de ejemplo**: Copia uno de los templates del repo:
   ```bash
   mkdir -p .claude/agents
   cp examples/agents/test-generator.md .claude/agents/
   ```
   Luego pídele a Claude: "Usa el agente test-generator para generar tests de utils.py".

3. **Observa un subagente en acción**: Activa verbose mode con `Ctrl+O`. Pídele a Claude que "revise los cambios recientes para problemas de seguridad". Observa cuándo delega a un subagente y qué le comunica.

---

### Cadena de subagentes

Los subagentes pueden a su vez lanzar subagentes:

```
Agente principal
└── Agente Explore (investiga el código)
    └── Agente Plan (diseña la solución)
        └── Agente de implementación (ejecuta)
```

Esto permite workflows multi-etapa donde cada fase tiene su contexto limpio.

### Limitar el scope de un subagente

```yaml
---
tools: ["Read"]          # solo puede leer, no modificar
maxTurns: 5              # máximo 5 iteraciones
---
```

Útil para subagentes de análisis donde no quieres que modifiquen nada accidentalmente.

### Subagentes con memoria persistente

```yaml
---
persistentMemory: true
---
```

El subagente acumula notas entre invocaciones — aprende de cada sesión que tiene.

### Debugging de subagentes

Con `Ctrl+O` (verbose mode) puedes ver cuándo Claude lanza subagentes y qué les comunica. Es la forma de entender qué está pasando internamente.

---

← [07 — Hooks](07-hooks.md) | [09 — Perfiles →](09-perfiles.md)
