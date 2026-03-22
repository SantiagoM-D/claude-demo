# 05 — Workflows reales con la demo-app

> **Ruta 2h** | Tiempo: ~30 min | Anterior: [04 — Permisos](04-permisos.md) | Siguiente: [06 — Skills](06-skills.md)
>
> **Lo esencial**: La forma más rápida de aprender Claude Code es usarlo en código real. Esta sección tiene 4 workflows concretos usando la demo-app: bug fixing, refactoring, generación de tests y code review. Cada uno demuestra un patrón diferente.
>
> **Comandos clave**: `/commit`, `git diff`, `git reset --hard HEAD`
>
> **Ejercicio rápido**: Antes de empezar, clona el repo, crea una rama de práctica y corre los tests para ver el estado inicial.

---

## La demo-app — qué hay aquí

Antes de los workflows, una vista rápida de lo que tiene `demo-app/`:

```
demo-app/
├── app.py              ← punto de entrada FastAPI
├── models.py           ← modelos Pydantic (con bugs intencionales)
├── utils.py            ← utilidades (con bugs intencionales)
├── routes/
│   ├── users.py        ← CRUD de usuarios (con bugs)
│   └── calc.py         ← endpoints de calculadora (con bugs)
├── tests/
│   └── test_app.py     ← tests (algunos pasan, otros fallan — es esperado)
└── requirements.txt
```

La app tiene dos grupos de endpoints:
- `GET/POST/PATCH/DELETE /users` — CRUD básico de usuarios en memoria
- `POST /calc` — calculadora con operaciones suma, resta, multiplicación y división

Los bugs están documentados en `demo-app/README.md`. No los leas antes de los workflows — el objetivo es descubrirlos con Claude.

---

## Setup previo

```bash
# Clona el repo (si todavía no lo tienes)
git clone <url-del-repo>
cd claude-demo/

# Crea una rama de práctica — master queda intacto
git checkout -b practica

# Instala dependencias
cd demo-app/
python -m venv .venv
source .venv/bin/activate        # macOS / Linux / WSL
# .venv\Scripts\activate         # Windows PowerShell

pip install -r requirements.txt

pytest  # deberían pasar algunos, fallar otros
```

Ahora tienes dos redes de seguridad:
- `git reset --hard HEAD` — deshace los cambios del turno actual
- `git checkout master` — vuelve al estado original sin importar cuánto hayas roto

Desde aquí puedes pedirle cosas ambiciosas a Claude. Si algo sale muy mal, `git checkout master && git checkout -b practica` y empiezas de cero.

> El `.venv` ya está en `.gitignore` — no se sube al repo.

---

## Workflow 1: Bug fixing

### El bug

`GET /users/999` devuelve un error 500 sin mensaje útil. El problema está en `routes/users.py`.

### Cómo hacerlo con Claude

```
Abre Claude Code en demo-app/

Prompt: "El endpoint GET /users/{user_id} devuelve 500 cuando el
usuario no existe. Encuentra el bug, corrígelo con el manejo de
error apropiado para FastAPI, y verifica que los tests pasen."
```

Claude va a:
1. Leer `routes/users.py`
2. Identificar el `KeyError` no manejado
3. Agregar `HTTPException(status_code=404, detail="User not found")`
4. Correr `pytest` para verificar

### Revisar y aprobar

```bash
git diff        # ver exactamente qué cambió
git add .
/commit         # Claude genera el mensaje de commit
```

Mensaje generado automáticamente:
```
fix: handle missing user with 404 instead of 500

GET /users/{user_id} now returns HTTP 404 with a descriptive
message when the user does not exist, instead of raising an
unhandled KeyError that results in a 500.
```

---

## Workflow 2: Refactoring

### El problema

`routes/calc.py` mezcla validación, lógica de negocio y manejo de errores en el mismo lugar. Es difícil de testear y mantener.

### Cómo hacerlo con Claude

```
Prompt: "El archivo routes/calc.py tiene lógica de negocio mezclada
con el endpoint. Refactoriza para separar la lógica en utils.py,
agrega type hints donde falten, y asegúrate de que los tests
existentes sigan pasando."
```

**Recomendación: usar Plan Mode para refactors**

```bash
# Cambiar a plan mode con Shift+Tab antes de pedir el refactor
# Claude primero muestra el plan, tú apruebas, luego ejecuta
```

Claude va a:
1. Analizar `routes/calc.py` y `utils.py`
2. Proponer la nueva estructura
3. Esperar tu aprobación
4. Ejecutar el refactor
5. Correr `pytest` para verificar

### El patrón "refactor ambicioso"

Dado que tienes git, puedes pedirle cosas grandes:

```
Prompt: "Revisa todo el proyecto y:
1. Agrega type hints donde falten
2. Extrae la lógica de negocio de los routes a un módulo services/
3. Estandariza el manejo de errores
Usa el estilo definido en CLAUDE.md."
```

Si el resultado no te gusta: `git reset --hard HEAD` y vuelves al estado anterior.

---

## Workflow 3: Generación de tests

### El problema

`tests/test_app.py` tiene solo 2 tests básicos. Necesitas cobertura para los casos de error, validación y edge cases.

### Cómo hacerlo con Claude

```
Prompt: "Genera tests comprehensivos para routes/users.py y
routes/calc.py. Usa httpx con pytest-asyncio. Cubre:
- Casos happy path
- Errores 404 y 422
- Validación de inputs inválidos
- Edge cases (divisor cero, user_id negativo, etc.)"
```

Claude va a:
1. Leer el código de los endpoints
2. Leer los tests existentes (para seguir el mismo estilo)
3. Generar los tests faltantes
4. Correr `pytest` y arreglar los que fallen

### Iterar sobre los tests

```
Prompt de seguimiento: "El test test_calc_division_by_zero está
fallando. El endpoint devuelve 422 pero el test espera 400.
¿Cuál es el comportamiento correcto según FastAPI?"
```

Claude analiza y decide — en este caso, 422 es el código correcto para inputs inválidos en FastAPI, así que ajusta el test.

---

## Workflow 4: Code review con subagente

Este workflow usa la capacidad de Claude de delegar a un subagente especializado.

### Cómo hacerlo

```
Prompt: "Haz un code review de los cambios que hice desde el
commit inicial. Busca:
- Problemas de seguridad
- Violaciones del estilo definido en CLAUDE.md
- Oportunidades de simplificación
- Tests faltantes"
```

Claude puede:
1. Correr `git diff HEAD~1` para ver los cambios
2. Delegar el análisis a un subagente Explore
3. Consolidar el resultado en un reporte

### Iterar sobre el review

```
Prompt de seguimiento: "Implementa las sugerencias del review.
Empieza por los problemas de seguridad."
```

---

## Workflow 5: El ciclo completo (feature de principio a fin)

Este workflow combina todo:

```
Prompt: "Implementa un nuevo endpoint POST /users/{user_id}/deactivate
que:
1. Valide que el usuario existe (404 si no)
2. Cambie el status del usuario a 'inactive'
3. Devuelva el usuario actualizado
4. Siga los patrones del proyecto (CLAUDE.md)

Incluye tests y haz commit cuando todo esté verde."
```

Claude va a:
1. Leer el código existente para entender los patrones
2. Implementar el endpoint en `routes/users.py`
3. Agregar el modelo de respuesta en `models.py`
4. Escribir los tests
5. Correr `pytest`
6. Arreglar lo que falle
7. Proponer el commit

---

## Workflow 6: El prompt con contexto rico

Del doc 00: la calidad del resultado depende directamente de cuánta entropía tiene la distribución de probabilidad. Un prompt vago deja demasiadas variables abiertas — Claude tiene que adivinar, y adivina genérico.

Este workflow enseña **el principio**, no un caso de uso específico.

### Las 5 preguntas antes de escribir un prompt complejo

Antes de escribir cualquier prompt que requiera código no trivial, respóndete estas:

1. **¿Qué existe que Claude no puede inferir?** → arquitectura, APIs internas, convenciones, decisiones de diseño
2. **¿Qué NO quiero que genere?** → acotar el scope explícitamente evita trabajo innecesario
3. **¿Cuál es el contrato de entrada/salida?** → tipos, esquemas, firmas de funciones, códigos de error
4. **¿Qué restricciones técnicas hay?** → librerías específicas, patrones del proyecto, versiones
5. **¿Qué estructura de archivos se espera?** → para que el output encaje sin mover nada

Las preguntas que no puedas responder en 30 segundos son exactamente las que Claude tampoco puede inferir.

---

### El mismo pedido, dos prompts

**Prompt vago:**

```
"Agrega validación al endpoint de usuarios"
```

Claude no sabe qué validar, en qué capa, con qué librería, qué código de error devolver, ni si debe crear archivos nuevos. El resultado es genérico y necesita 2-3 iteraciones.

---

**Prompt rico** (con las 5 preguntas respondidas):

```
Quiero agregar validación al modelo UserCreate en models.py.

Qué existe que no puedes inferir: el proyecto usa Pydantic v2 —
toda validación va en el modelo, no en el route.

Qué NO tocar: routes/users.py, utils.py, y los tests existentes.

Contrato: UserCreate recibe {name, email, age, status}.
Validar:
- email: debe ser un email válido (usa EmailStr de pydantic)
- age: entero entre 0 y 120
- status: solo "active" o "inactive"
Los errores de validación deben devolver 422 automáticamente
(Pydantic lo maneja solo, no agregues código extra).

Restricciones: type hints en todo, sigue el estilo de models.py.

Archivos a modificar: solo models.py.
```

Claude va directamente a `models.py`, agrega los validators correctos con `EmailStr`, `Annotated` y `Literal`, y no toca nada más.

---

### Por qué funciona — mapeado a las 5 preguntas

| Pregunta | Lo que evita si no la respondes |
|----------|---------------------------------|
| Qué existe que Claude no puede inferir | Que invente convenciones o use una librería diferente |
| Qué NO generar | Que toque código fuera del scope y rompa algo |
| Contrato de entrada/salida | Que adivine tipos, valores permitidos o comportamiento de error |
| Restricciones técnicas | Que use patrones que no están en el proyecto |
| Estructura de archivos | Que cree archivos donde no deben estar |

**El resultado**: código que puedes aplicar directamente, en lugar de una propuesta genérica que tienes que reescribir.

Más contexto = distribución de probabilidad más concentrada = resultado más preciso.

---

## Patrones clave que verás en estos workflows

**Claude lee antes de escribir.** Siempre lee el contexto antes de proponer cambios. Si quieres acelerar esto, pon la información relevante en el prompt.

**Claude corre los tests.** Si tienes `pytest` configurado, Claude lo corre después de cada cambio para verificar. Si falla, arregla hasta que pase.

**git diff es tu friend.** Después de cada cambio importante, revisa el diff antes de aprobar.

**Los prompts de seguimiento son normales.** Una sola instrucción raramente captura todo. Es normal iterar 2-3 veces.

---

## Deep Dive

### Combinando con Unix pipes

```bash
# Compartir el contexto del error directamente
pytest 2>&1 | claude -p "estos tests fallan, encuéntra el bug"

# Review de un PR
git diff main..feature-branch | claude -p "review de seguridad"

# Analizar logs
tail -200 logs/app.log | claude -p "identifica el error más frecuente"
```

### Automatizar el workflow completo

Con el flag `-p` puedes crear scripts:

```bash
#!/bin/bash
# fix-and-test.sh
git stash
claude -p "corrige los tests fallando sin cambiar los tests mismos"
pytest
if [ $? -eq 0 ]; then
  git add .
  git commit -m "fix: tests passing"
else
  echo "Tests aún fallando"
  git stash pop
fi
```

### Manejo de archivos grandes

Si el archivo es muy grande para que Claude lo lea completo:

```
Prompt: "Lee solo las funciones relacionadas con autenticación en
app.py (aproximadamente líneas 100-200) y optimiza el manejo de
sesiones."
```

O mejor: refactoriza primero para separar en archivos más pequeños.

---

← [04 — Permisos](04-permisos.md) | [06 — Skills →](06-skills.md)
