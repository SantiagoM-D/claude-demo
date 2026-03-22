---
description: "Revisa código con estilo personal — prioriza legibilidad sobre optimización prematura"
when: "cuando el usuario pida review de código o antes de hacer commit"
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
