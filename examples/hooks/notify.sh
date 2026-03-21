#!/bin/bash
# Hook: envía notificación de escritorio cuando Claude termina una tarea
#
# USO: configurar como Notification hook
#
# En .claude/settings.json:
# {
#   "hooks": {
#     "Notification": [{
#       "matcher": "idle_prompt",
#       "hooks": [{
#         "type": "command",
#         "command": "bash examples/hooks/notify.sh"
#       }]
#     }]
#   }
# }

MESSAGE="${1:-Claude Code necesita tu atención}"

# Detectar el sistema operativo y enviar la notificación apropiada
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    osascript -e "display notification \"$MESSAGE\" with title \"Claude Code\" sound name \"Glass\""

elif command -v notify-send &> /dev/null; then
    # Linux con libnotify (GNOME, KDE, etc.)
    notify-send "Claude Code" "$MESSAGE" --icon=dialog-information --urgency=normal

elif command -v powershell.exe &> /dev/null; then
    # Windows / WSL
    powershell.exe -Command "
    Add-Type -AssemblyName System.Windows.Forms
    \$notification = New-Object System.Windows.Forms.NotifyIcon
    \$notification.Icon = [System.Drawing.SystemIcons]::Information
    \$notification.Visible = \$true
    \$notification.ShowBalloonTip(3000, 'Claude Code', '$MESSAGE', [System.Windows.Forms.ToolTipIcon]::Info)
    Start-Sleep -Seconds 4
    \$notification.Dispose()
    " 2>/dev/null

else
    # Fallback: imprimir en terminal
    echo -e "\n[Claude Code] $MESSAGE\n" >&2
fi

exit 0
