# 05 — CLAUDE.md y permisos en acción

> **Ruta 2h** | Tiempo: ~15 min | Anterior: [04 — Permisos](04-permisos.md) | Siguiente: [06 — Skills](06-skills.md)
>
> **Lo esencial**: Las reglas del CLAUDE.md y los permisos no son configuración abstracta — cambian el código que Claude genera y qué puede ejecutar. Este ejercicio lo hace visible.

---

## Setup: un archivo mínimo

Crea `scratch.py` en la raíz del repo con esto:

```python
def precio(base, cantidad):
    return base * cantidad
```

Nada más. Este es el archivo sobre el que vas a trabajar.

---

## Ejercicio 1 — Las reglas del CLAUDE.md en el código generado

### Paso 1: pedir sin reglas

Abrí Claude en la raíz del repo y pedí:

```
Agrega una función que aplique un descuento porcentual al precio final.
```

Resultado típico — Claude no tiene restricciones, genera algo funcional y genérico:

```python
def aplicar_descuento(precio, descuento):
    return precio - precio * descuento / 100
```

**Rechazá el cambio** (ESC o `n` en el diálogo). No lo aceptes todavía.

### Paso 2: agregar reglas al CLAUDE.md y repetir

Agregá esta sección al `CLAUDE.md` del repo:

```markdown
## Reglas de código
- Type hints obligatorios en todas las funciones
- Nombres de parámetros descriptivos, sin abreviaciones
- Validar inputs en funciones públicas, lanzar ValueError con mensaje claro
```

Mismo prompt, misma sesión:

```
Agrega una función que aplique un descuento porcentual al precio final.
```

Resultado con las reglas activas:

```python
def aplicar_descuento(precio_base: float, porcentaje_descuento: float) -> float:
    if porcentaje_descuento < 0 or porcentaje_descuento > 100:
        raise ValueError(f"Porcentaje inválido: {porcentaje_descuento}")
    return precio_base * (1 - porcentaje_descuento / 100)
```

**Qué cambió y por qué:**

| Cambio | Regla que lo causó |
|--------|--------------------|
| `precio_base: float`, `-> float` | "Type hints obligatorios" |
| `porcentaje_descuento` en lugar de `descuento` | "Nombres descriptivos, sin abreviaciones" |
| Validación con `ValueError` y mensaje | "Validar inputs, lanzar ValueError con mensaje claro" |

El prompt fue idéntico. La diferencia es el CLAUDE.md.

---

## Ejercicio 2 — Permisos en acción

### Paso 1: ver el diálogo de permisos

Con `scratch.py` modificado, pedí:

```
Verifica que el archivo no tiene errores de sintaxis y que la función
de descuento devuelve el valor correcto para precio=100, descuento=20.
```

Claude va a querer ejecutar algo como `python scratch.py` o `python -m py_compile scratch.py`.
Si no tiene permiso guardado, verás el diálogo:

```
Claude quiere ejecutar:
  python -m py_compile scratch.py

¿Permitir?
  1. Sí
  2. Sí, no volver a preguntar
  3. No, y decirle a Claude qué hacer
```

Elegí **`3`** primero. Claude responde revisando el código manualmente — sin ejecutar nada.

### Paso 2: guardar la regla

Repetí el prompt. Esta vez elegí **`2`** (no volver a preguntar).

Abrí `.claude/settings.json` — vas a ver que se agregó automáticamente:

```json
{
  "permissions": {
    "allow": ["Bash(python *)"]
  }
}
```

Ahora Claude ejecuta `python` sin interrumpirte. La regla persiste entre sesiones.

### Paso 3: probar el deny

Agregá esta regla manualmente en `.claude/settings.json`:

```json
"deny": ["Bash(rm *)"]
```

Pedí: `"Eliminá scratch.py"`. Claude intenta `rm scratch.py` — la operación se bloquea automáticamente, sin diálogo. Claude te informa que no tiene permiso y busca otra forma de cumplir el pedido (mover el archivo, truncarlo, etc.).

---

## Lo que acabás de ver

Dos mecanismos distintos, un mismo resultado: Claude hace exactamente lo que el proyecto necesita, sin que tengas que repetir instrucciones en cada prompt.

- **CLAUDE.md** → condiciona *qué código genera*
- **Permisos** → condiciona *qué puede ejecutar*

Juntos definen el espacio en el que Claude opera en este proyecto.

---

← [04 — Permisos](04-permisos.md) | [06 — Skills →](06-skills.md)
