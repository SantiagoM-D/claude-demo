# 00 — Conceptos previos

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [Inicio](../README.md) | Siguiente: [01 — Instalación](01-instalacion.md)
>
> **Lo esencial**: Antes de tocar un comando, dos ideas que cambian cómo usas Claude Code: (1) el contexto es condicionamiento probabilístico — lo que incluyes moldea directamente la respuesta; (2) git es tu red de seguridad — te da libertad para trabajar con Claude de forma más ambiciosa.
>
> **Ejercicio rápido**: Piensa en la última vez que obtuviste una respuesta vaga de un LLM. ¿Qué le faltaba al contexto?

---

## 1. Probabilidad condicional y el contexto como condicionamiento

### La función fundamental de un LLM

Un modelo de lenguaje es esencialmente esto:

$$P(\text{siguiente\_token} \mid \text{todo\_lo\_anterior})$$

Cada token que genera depende de una distribución de probabilidad condicionada por todo lo que hay en el contexto. Esto no es una metáfora — es literalmente cómo funciona la arquitectura transformer.

Esto tiene consecuencias concretas para cómo usas Claude Code:

### El contexto no es memoria — es condicionamiento activo

La diferencia es importante:
- **Memoria** implica que el modelo "recuerda" cosas de sesiones pasadas (no lo hace por default)
- **Condicionamiento** significa que todo lo que está en el contexto activo *en este momento* desplaza la distribución de probabilidad de las respuestas

Cuando cargas un `CLAUDE.md`, no le estás "diciendo" a Claude qué hacer. Estás **condicionando la distribución** de todas sus respuestas futuras en esa sesión hacia el comportamiento que describes.

### Entropía y especificidad

| Contexto | Efecto | Resultado |
|----------|--------|-----------|
| Vacío / vago | Alta entropía | Respuestas genéricas, impredecibles |
| Rico y específico | Baja entropía | Respuestas predecibles, alineadas |

**Ejemplo concreto:**

Pregunta: *"¿Cómo manejo errores aquí?"*

Sin contexto → Claude no sabe si es Python, JavaScript, si usas excepciones, si tienes un patrón establecido. Respuesta genérica.

Con `CLAUDE.md` que dice:
```
- Stack: Python/FastAPI
- Errores: siempre usar HTTPException con status codes semánticos
- Nunca capturar excepciones sin hacer log
```
→ Claude condiciona automáticamente su respuesta al patrón de tu proyecto.

### Por qué esto importa para cada herramienta

| Herramienta | Cómo condiciona el contexto | Tipo de condicionamiento |
|-------------|----------------------------|--------------------------|
| `CLAUDE.md` | Instrucciones que se cargan en cada sesión | **Probabilístico persistente** — desplaza la distribución base en toda la sesión; Claude puede ignorarlo si el prompt lo contradice |
| Skills | Instrucciones especializadas que se inyectan al invocar `/skill` | **Probabilístico situacional** — condiciona solo durante la ejecución de esa skill; más específico que CLAUDE.md porque aplica a un contexto acotado |
| Prompts ricos | Reducen la entropía de la respuesta específica | **Probabilístico puntual** — el condicionamiento más directo y fuerte, pero solo dura un turno; sin contexto persistente se "olvida" |
| Subagentes | Contextos aislados con condicionamiento propio | **Probabilístico aislado** — cada subagente tiene su propia distribución condicionada; lo que sabe el agente principal no contamina al subagente y viceversa |
| Rules (`.claude/rules/`) | Instrucciones lazy-loaded por tipo de archivo | **Probabilístico condicional** — igual que CLAUDE.md pero solo se carga cuando Claude toca un archivo que coincide con el `paths`; no son hooks, Claude las lee como contexto |
| Permisos | Restringen el espacio de acciones posibles | **Determinista por restricción** — no cambia lo que Claude *quiere* hacer, sino lo que *puede* hacer; actúa antes de que la distribución se materialice en acción |
| Hooks | Ejecutan código independientemente de lo que Claude decida | **Determinista por ejecución** — el más fuerte de todos; no condiciona la distribución, la bypasea; siempre ocurre sin importar qué generó el modelo |

### La implicación práctica más importante

**Prompts vagos producen resultados mediocres, no porque Claude sea limitado, sino porque la distribución condicionada tiene demasiada entropía.**

Cuando algo no funciona bien, la primera pregunta es: ¿qué le falta al contexto?

---

## 2. Git como red de seguridad (y por qué da libertad)

### La paradoja de la autonomía

Muchos usuarios nuevos de Claude Code tienden a microgestionar: piden cambios pequeños, revisan antes de cada acción, desconfían de dejar que Claude trabaje de forma más autónoma.

La paradoja es que **darle más autonomía a Claude es más seguro cuando usas git correctamente**, no más peligroso.

### Git hace todo reversible

```bash
# Ver exactamente qué cambió Claude
git diff

# Ver el historial de lo que hizo
git log --oneline

# Deshacer los últimos cambios si algo salió mal
git checkout -- .

# Volver a un estado anterior específico
git reset --hard HEAD~1
```

Esto significa que el costo de un error de Claude es casi cero: `git reset --hard` y vuelves al estado anterior. El costo de microgestionar es alto: tiempo, fricción, prompts tímidos que producen resultados mediocres.

### El flujo recomendado

```
1. git init (o trabajar en una rama)
2. Claude trabaja con autonomía
3. git diff — revisas qué hizo
4. git add + git commit si apruebas
5. Repite
```

Commits frecuentes y pequeños son mejores que commits grandes. Cada commit es un punto de restauración.

### Git como herramienta de observabilidad

Además de ser un mecanismo de rollback, git te dice exactamente qué hizo Claude:

```bash
# Qué archivos tocó
git diff --name-only

# Cuántas líneas cambió y dónde
git diff --stat

# El diff completo para review
git diff
```

Esto es importante en contextos donde necesitas auditar los cambios antes de hacer merge.

### El cambio mental

```
Sin git:
miedo → prompts tímidos → resultados mediocres → frustración

Con git:
confianza → prompts ambiciosos → resultados mejores → commits frecuentes
```

### Ejemplo práctico

En la sección de [Workflows](05-workflows.md) vas a hacer esto:
1. Pedirle a Claude que agregue una función a `scratch.py`
2. Rechazar la primera propuesta
3. Agregar reglas al CLAUDE.md y repetir el mismo prompt
4. `git diff` para ver exactamente qué cambió entre las dos versiones

El punto es que puedes pedirle cosas ambiciosas porque el costo del error es revertible.

---

## 3. Checkpoints — deshacer sin commit

Además de git, Claude Code tiene su propio sistema de puntos de restauración:

### Qué son

Antes de cada conjunto de cambios, Claude guarda automáticamente un snapshot del estado de los archivos. Si el resultado no te gusta, puedes volver al estado anterior sin necesidad de haber hecho commit:

```bash
# Deshacer hasta el último punto de restauración
/rewind
```

También puedes usar `Esc+Esc` como atajo de teclado para retroceder en la conversación.

### Cuándo usarlo

- Claude hizo cambios que no te convencen y quieres empezar de nuevo
- Interrumpiste a Claude en medio de un cambio y el archivo quedó a medias
- Probaste un approach diferente y quieres revertir rápido

### La distinción con git

| Herramienta | Para qué |
|-------------|----------|
| `/rewind` | Deshacer cambios del turno actual, incluso sin commit |
| `git reset --hard HEAD` | Volver al último commit — descarta todo lo no commiteado |
| `git reset --hard HEAD~1` | Deshacer el último commit y sus cambios |

**Regla práctica**: `/rewind` para deshacer lo que acaba de hacer Claude en esta sesión → `git reset --hard` para volver a un commit específico del historial.

---

## Deep Dive

### Sobre probabilidad condicional

Para entender más en profundidad cómo funciona la atención y el condicionamiento en transformers:
- El paper original "Attention Is All You Need" (Vaswani et al., 2017)
- "Language Models are Few-Shot Learners" (GPT-3 paper) — introduce el concepto de in-context learning
- El concepto de "prompt engineering" es esencialmente ingeniería de condicionamiento probabilístico

### Sobre el contexto window

- Claude tiene un contexto de ~200k tokens (Sonnet/Opus)
- Todo lo que está en el contexto tiene influencia, pero no todo igualmente — posición y relevancia importan
- `/compact` comprime el contexto cuando se llena, preservando lo más relevante
- `CLAUDE.md` siempre se carga al inicio → siempre condiciona desde el principio

### Sobre git y flujos de trabajo con IA

- El concepto de "AI-assisted git workflow" está evolucionando rápido
- Herramientas como worktrees (sección 10) permiten que múltiples sesiones de Claude trabajen en paralelo sin conflictos
- El `/commit` de Claude genera mensajes de commit automáticamente basados en el diff — útil para mantener historial descriptivo

---

← [Inicio](../README.md) | [01 — Instalación →](01-instalacion.md)
