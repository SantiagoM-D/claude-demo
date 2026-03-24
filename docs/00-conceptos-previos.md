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

La paradoja es que **darle más autonomía a Claude es más seguro cuando usas git correctamente**, no más peligroso. Git convierte cada error en algo reversible — y eso cambia cómo le pedís las cosas.

### Dónde ver esto en VSCode

Si ya usás VSCode, tenés dos herramientas listas para seguir lo que hace Claude:

- **Source Control** (ícono de rama en la barra lateral) — muestra los archivos modificados y el diff de cada uno. Suficiente para el 90% de los casos.
- **[Git Graph](https://marketplace.visualstudio.com/items?itemName=mhutchie.git-graph)** (extensión) — visualiza el historial como árbol. Útil para ver ramas y decidir si mergear o descartar.

### Dos flujos según el riesgo del cambio

**Flujo controlado** — para cambios sobre código que ya funciona:

```
Claude hace cambios
    → Source Control: revisás el diff archivo por archivo
    → Aprobás → commit (punto de restauración)
    → Repite
```

Cada commit es un checkpoint. Si algo sale mal después, volvés a ese punto.

---

**Flujo libre** — para explorar algo ambicioso o incierto:

```
Nueva rama
    → Claude trabaja con autonomía total
    → Revisás el resultado completo
    → Merge si te convence / descartás la rama si no
```

El costo de descartar una rama es cero. Esto te permite pedirle a Claude cosas que no pedirías si estuvieras trabajando directo en `main`.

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
4. Ver en Source Control exactamente qué cambió entre las dos versiones

El punto es que podés pedirle cosas ambiciosas porque el costo del error es revertible.

---

## 3. Checkpoints — deshacer sin commit

Claude guarda automáticamente un snapshot antes de cada conjunto de cambios. Es independiente de git — no necesitás haber hecho commit para poder revertir.

### Probalo ahora

```
Prompt: "Borrá todo el contenido de scratch.py y reemplazalo
con un print('hola mundo')"
```

Claude lo hace. `scratch.py` quedó destruido. Ahora:

```
/rewind
```

El archivo vuelve al estado anterior. Git no se enteró de nada — no hay commit, no hay diff, el checkpoint es interno de Claude Code.

`Esc+Esc` hace lo mismo como atajo de teclado.

### Cuándo usarlo vs. git

| Situación | Herramienta |
|-----------|-------------|
| Claude acaba de hacer algo que no te gusta | `/rewind` |
| Interrumpiste a Claude y el archivo quedó a medias | `/rewind` |
| Querés volver a un commit anterior del historial | Source Control → revert |

**La distinción clave**: `/rewind` deshace lo que Claude hizo en *esta sesión*, sin importar si commiteaste o no. Git opera sobre el historial de commits.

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
- Pedirle a Claude que genere el mensaje de commit ("commiteá los cambios con un mensaje descriptivo") produce mejores mensajes que escribirlos manualmente — y mantiene el historial legible

---

← [Inicio](../README.md) | [01 — Instalación →](01-instalacion.md)
