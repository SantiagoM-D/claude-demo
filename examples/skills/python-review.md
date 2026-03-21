---
description: "Revisa código Python buscando problemas de calidad, estilo y seguridad"
tools: ["Bash", "Read"]
---

Realiza un code review del código Python en este proyecto.

## Pasos

1. **Análisis estático**
   - Corre `flake8 . --max-line-length=100` y anota todos los problemas
   - Corre `mypy . --ignore-missing-imports` y anota los errores de tipos

2. **Revisión manual**
   Lee los archivos Python principales y busca:
   - Funciones sin type hints
   - Imports no usados
   - Código duplicado
   - Funciones que hacen demasiadas cosas (más de ~20 líneas debería revisarse)
   - Magic numbers o strings sin constante nombrada

3. **Seguridad básica**
   - ¿Hay inputs de usuario que se usan sin validar?
   - ¿Hay stack traces o información sensible que se podría exponer?
   - ¿Los errores HTTP tienen mensajes apropiados?

## Formato del reporte

Presenta los resultados organizados por severidad:

### Errores (deben corregirse)
- `archivo.py:línea` — descripción del problema

### Warnings (deberían corregirse)
- `archivo.py:línea` — descripción del problema

### Sugerencias (opcional)
- descripción de la mejora

Al final, un resumen: "X errores, Y warnings, Z sugerencias".
No modifiques ningún archivo — solo reporta.
