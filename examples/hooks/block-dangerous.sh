#!/bin/bash
# Hook: bloquea comandos peligrosos antes de que Claude los ejecute
#
# USO: configurar como PreToolUse hook para el matcher "Bash"
#
# En .claude/settings.json:
# {
#   "hooks": {
#     "PreToolUse": [{
#       "matcher": "Bash",
#       "hooks": [{
#         "type": "command",
#         "command": "bash examples/hooks/block-dangerous.sh"
#       }]
#     }]
#   }
# }

# Leer el input JSON desde stdin o variable de entorno
INPUT="${CLAUDE_TOOL_INPUT:-$(cat)}"

# Extraer el comando
COMMAND=$(python3 -c "
import sys, json
try:
    d = json.loads('$INPUT')
    print(d.get('tool_input', {}).get('command', ''))
except:
    print('')
" 2>/dev/null)

if [[ -z "$COMMAND" ]]; then
    exit 0  # Si no podemos leer el comando, permitir y dejar que el sistema maneje
fi

# Lista de patrones peligrosos
DANGEROUS_PATTERNS=(
    "rm -rf /"
    "rm -rf ~"
    "> /dev/sda"
    "dd if=/dev/zero"
    "DROP TABLE"
    "DROP DATABASE"
    "TRUNCATE TABLE"
    "DELETE FROM .* WHERE 1=1"
    "git push --force"
    "git push -f"
    ":(){:|:&};:"  # fork bomb
)

for pattern in "${DANGEROUS_PATTERNS[@]}"; do
    if echo "$COMMAND" | grep -qiE "$pattern"; then
        echo "BLOQUEADO: Comando potencialmente peligroso detectado." >&2
        echo "Patrón detectado: $pattern" >&2
        echo "Comando: $COMMAND" >&2
        echo "Si estás seguro de querer ejecutar esto, hazlo manualmente con ! en el prompt." >&2
        exit 2  # exit 2 = bloquear la acción y enviar stderr a Claude como feedback
    fi
done

exit 0  # Permitir
