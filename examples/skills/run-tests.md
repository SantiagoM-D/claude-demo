---
description: "Corre pytest y reporta resultados de forma concisa con análisis de fallos"
tools: ["Bash", "Read"]
---

Corre los tests del proyecto y reporta los resultados.

## Pasos

1. **Ejecutar tests**
   ```bash
   pytest -v --tb=short 2>&1
   ```

2. **Si hay fallos**
   - Lee el archivo de test relevante para entender qué se esperaba
   - Lee el código de producción para entender el comportamiento actual
   - Explica en lenguaje simple por qué falla cada test
   - Sugiere el cambio necesario para que pase

3. **Reporte**
   Presenta un resumen conciso:
   - Tests pasando: X
   - Tests fallando: Y
   - Para cada fallo: qué esperaba vs qué obtuvo, y la causa probable

## Reglas
- No modifiques ningún archivo
- Si un test parece estar mal escrito (prueba el comportamiento equivocado), menciona también eso
- Prioriza claridad: explica los fallos como si le hablaras a alguien que no conoce el código
