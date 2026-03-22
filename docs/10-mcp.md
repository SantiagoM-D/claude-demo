# 10 — MCP — conectar herramientas externas

> **Ruta 2h** | Tiempo: ~10 min | Anterior: [09 — Perfiles](09-perfiles.md) | Siguiente: [11 — Avanzado](11-avanzado.md)
>
> **Lo esencial**: MCP (Model Context Protocol) es el sistema que conecta Claude con herramientas externas: GitHub, bases de datos, Slack, Jira, etc. Una vez configurado un servidor MCP, Claude puede usar esas herramientas directamente en la conversación.
>
> **Comandos clave**: Configurar en `.claude/mcp.json` o `~/.claude/mcp.json`
>
> **Ejercicio rápido**: Instala el MCP de GitHub siguiendo la sección de instalación. Luego pídele a Claude que liste los issues abiertos de un repositorio público.

---

## ¿Qué es MCP?

Es un estándar abierto que define cómo un LLM puede comunicarse con herramientas externas. Es la diferencia entre un Claude que solo puede leer archivos locales y un Claude que puede:
- Crear issues en GitHub
- Consultar una base de datos
- Buscar en Slack
- Actualizar tickets de Jira
- Correr queries en BigQuery

Piénsalo como un USB-C universal para herramientas de IA.

---

## Arquitectura

```
Claude Code
    ↕ MCP protocol
Servidor MCP (local o remoto)
    ↕ API nativa
Herramienta externa (GitHub, PostgreSQL, Slack...)
```

El servidor MCP puede ser:
- **Stdio**: un proceso local que corre en tu máquina
- **HTTP/SSE**: un servicio remoto accesible por red

---

## Configuración

Los servidores MCP se configuran en `.claude/mcp.json` (proyecto) o `~/.claude/mcp.json` (global):

```json
{
  "mcpServers": {
    "github": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

---

## Scope: global vs proyecto vs local

MCP también respeta la jerarquía de configuración:

| Archivo | Alcance | Qué tiene sentido aquí |
|---------|---------|----------------------|
| `~/.claude.json` | Todos tus proyectos | **MCPs personales globales**: GitHub con tu token personal, herramientas que usas en todos los proyectos |
| `.mcp.json` | Este proyecto (equipo) | **MCPs del proyecto**: PostgreSQL del repo, Jira de tu org, APIs específicas del proyecto |
| Entrada local en `~/.claude.json` | Solo tú en este proyecto | **Credenciales personales**: tu token para un MCP del equipo |

**Regla práctica**: GitHub MCP global (cada dev tiene su propio token), PostgreSQL en el proyecto (apunta a la DB del repo).

### Ejemplo: GitHub MCP global

```json
// ~/.claude.json
{
  "mcpServers": {
    "github": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": { "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}" }
    }
  }
}
```

### Ejemplo: PostgreSQL por proyecto

```json
// .mcp.json  (en git — todo el equipo lo tiene)
{
  "mcpServers": {
    "postgres": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres", "${DATABASE_URL}"]
    }
  }
}
```

Cada dev define `DATABASE_URL` en su entorno apuntando a su BD local.

---

## Servidores MCP populares

### GitHub

```json
{
  "mcpServers": {
    "github": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

Habilita:
- `search_repositories` — buscar repos
- `create_issue` / `list_issues` — gestión de issues
- `create_pull_request` — crear PRs
- `get_file_contents` — leer archivos de repos remotos

Uso:
```
"Crea un issue en mi-org/mi-repo con el título 'Bug: ...'
y asígnalo a @usuario"
```

### PostgreSQL

```json
{
  "mcpServers": {
    "postgres": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres",
               "postgresql://localhost/mydb"]
    }
  }
}
```

Uso:
```
"¿Cuántos usuarios se registraron esta semana?"
"Muéstrame los 5 pedidos más recientes con sus items"
```

### Filesystem (acceso extendido)

```json
{
  "mcpServers": {
    "filesystem": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem",
               "/home/user/documentos"]
    }
  }
}
```

Útil para dar acceso a Claude a directorios fuera del proyecto actual.

---

## Usar herramientas MCP en la conversación

Una vez configurado, las herramientas del servidor aparecen disponibles automáticamente:

```
"Crea un issue en GitHub para el bug que acabamos de arreglar"
→ Claude usa create_issue del MCP de GitHub

"¿Cuántos errores 500 tuvimos ayer?"
→ Claude consulta la base de datos via MCP de PostgreSQL

"Manda un mensaje a #deploys en Slack diciendo que la versión 2.1 está lista"
→ Claude usa el MCP de Slack
```

No necesitas decirle a Claude que "use el MCP" — lo detecta automáticamente cuando el contexto lo requiere.

---

## Servidor MCP local (para proyectos custom)

Puedes crear tu propio servidor MCP para exponer herramientas internas:

```python
# mcp_server.py — ejemplo simplificado
from mcp import Server, Tool
import subprocess

server = Server("mi-proyecto-tools")

@server.tool()
def run_migrations() -> str:
    """Corre las migraciones de base de datos"""
    result = subprocess.run(
        ["alembic", "upgrade", "head"],
        capture_output=True, text=True
    )
    return result.stdout

@server.tool()
def get_deployment_status() -> dict:
    """Obtiene el estado del deployment actual"""
    # conectar a tu sistema de deployment
    return {"status": "running", "version": "2.1.0"}

if __name__ == "__main__":
    server.run()
```

Configurar en `.claude/mcp.json`:
```json
{
  "mcpServers": {
    "proyecto": {
      "type": "stdio",
      "command": "python",
      "args": ["mcp_server.py"]
    }
  }
}
```

---

## Permisos para MCP

```json
{
  "permissions": {
    "allow": [
      "mcp__github__list_issues",
      "mcp__github__create_issue",
      "mcp__postgres__query"
    ],
    "deny": [
      "mcp__postgres__execute",
      "mcp__github__delete_*"
    ]
  }
}
```

---

## Deep Dive

### Servidor MCP remoto (HTTP)

Para servicios que no corren localmente:

```json
{
  "mcpServers": {
    "mi-api": {
      "type": "http",
      "url": "https://mcp.mi-empresa.com",
      "headers": {
        "Authorization": "Bearer ${API_TOKEN}"
      }
    }
  }
}
```

### Variables de entorno en MCP

Nunca pongas credenciales directamente en `mcp.json`. Usa referencias a variables de entorno:

```json
{
  "env": {
    "API_KEY": "${MI_API_KEY}"
  }
}
```

Y define la variable en tu shell:
```bash
export MI_API_KEY=secret-key-here
```

### MCP en el contexto de la ruta 2h

MCP es el tema más avanzado de esta guía porque requiere:
1. Instalar servidores externos
2. Configurar credenciales
3. Entender qué herramientas expone cada servidor

Para el demo, el ejercicio de GitHub MCP es el más accesible porque solo necesitas un Personal Access Token. Los demás (PostgreSQL, Slack) requieren credenciales adicionales.

### Recursos útiles

- Lista de servidores oficiales: `@modelcontextprotocol` en npm
- Directorio de servidores de la comunidad: github.com/modelcontextprotocol/servers
- SDK para crear servidores propios: `pip install mcp`

---

← [09 — Perfiles](09-perfiles.md) | [11 — Avanzado →](11-avanzado.md)
