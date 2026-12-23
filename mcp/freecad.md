# FreeCAD MCP server

Lets an agent look at and edit an open FreeCAD model, and run builds in a separate process. For CAD sessions; the
robot's design itself stays in [scripts](../skills/cad-freecad-parametric/SKILL.md). How to work with it, and what to
do when it hangs, is in [cad-freecad-mcp](../skills/cad-freecad-mcp/SKILL.md).

**Version:** 0.1.28 (registry `freecad-mcp`, MIT). Used with FreeCAD 1.1.4 on Windows. On FreeCAD 26.3.0 the headless
build was run (2026-12-23); the live window was not tried there yet.

## Two parts, one version

| Part | Where it runs |
|---|---|
| The bridge, `freecad-mcp` | started by your agent through `uvx`; also runs `execute_code_headless` |
| The addon, `FreeCADMCP` | inside FreeCAD: a small server on `127.0.0.1:9875` |

A bridge and an addon of different versions only warn, but newer tools may be missing. Update both together.

## Install

1. Install [FreeCAD](https://www.freecad.org/downloads.php) and [uv](https://docs.astral.sh/uv/).
2. Take the addon from the matching release, and copy it in with FreeCAD closed:

   ```bash
   git clone --depth 1 --branch v0.1.28 https://github.com/neka-nat/freecad-mcp freecad-mcp-src
   ```

   ```bash
   python skills/cad-freecad-mcp/scripts/install-freecad-addon.py freecad-mcp-src --apply
   ```

   Without `--apply` it only shows what would change. On Linux and macOS pass `--dest` with FreeCAD's own `Mod`
   folder. FreeCAD loads every folder in `Mod/`, so keep backups outside it.
3. Start FreeCAD. In the *FreeCAD MCP* toolbar keep **Remote Connections off**, and start the RPC server or turn on
   its automatic start.

## Config

In the `.mcp.json` of the folder you open in your agent:

```json
"freecad": {
  "type": "stdio",
  "command": "uvx",
  "args": ["freecad-mcp@0.1.28", "--freecadcmd", "\"C:/Program Files/FreeCAD 26.3/bin/freecadcmd.exe\""]
}
```

- **The path is per machine and per version.** FreeCAD 1.1 lives in `FreeCAD 1.1`, 26.3 in `FreeCAD 26.3`: change it
  after an update, or every headless build fails with "freecadcmd not found".
- **Keep the inner quotes** when the path holds a space: the server splits it as a command line.
- A change takes effect in the next session.

## Health check

```bash
python skills/cad-freecad-mcp/scripts/check-freecad.py <folder that holds .mcp.json>
```

It must end with `ready`. If the bridge does not start at all (`CONNECTION_CLOSED`), run `uvx freecad-mcp@0.1.28` in a
terminal and read the error. A broken cached package ("Missing .dist-info") was cured with `uv cache clean <package>`.

## Keep it private

The server runs any Python as you.

- In `%APPDATA%/FreeCAD/v1-1/freecad_mcp_settings.json`, `"remote_enabled": false` listens on `127.0.0.1` only. With
  `true` it listens on every network, and then the allowed addresses and a token are a must.
- After any change, check that port 9875 refuses your computer's own network address. The health check does.
- A person changes these settings, not the agent.

## Others looked at

| Server | Why not | Read |
|---|---|---|
| contextform/freecad-mcp | last change 2025-08, no licence | 2026-11-03 |
| sandraschi/freecad-mcp | 60 tools with Docker and flow simulation; an unsigned installer run straight from the web | 2026-11-03 |
| yoshikouki/freecad-cli | does what `execute_code_headless` does | 2026-11-03 |

## Known traps

They are kept with the skill: [cad-freecad-mcp](../skills/cad-freecad-mcp/SKILL.md#traps).
