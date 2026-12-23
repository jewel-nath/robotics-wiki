# Copperpour MCP server for KiCad

Lets an agent edit KiCad 10 schematics and boards, and run ERC, DRC and exports. Copperpour is the open fork of Konnect,
whose repository was archived in November 2026 when it went closed source. How to work with it:
[pcb-kicad-mcp](../skills/pcb-kicad-mcp/SKILL.md). How it compares with others:
[Make a circuit board with AI](../wiki/build-with-ai/pcb-design/README.md).

**Version:** 0.21.1, the newest on 2026-12-24. It finished the layout of a private four-layer board of 294 parts on Windows with
KiCad 10.0.8 (registry `copperpour`, AGPL-3.0, beta). Before it, 0.16.1 to 0.18.0 were used on the same board. Read its
[known trap](../wiki/build-with-ai/pcb-design/README.md#1-for-an-agent-in-an-editor) first.

## Install

1. Install [KiCad 10](https://www.kicad.org/download/).
2. Take the archive for your system from [its releases](https://github.com/Copperpour/Copperpour/releases). Check its
   SHA-256 against the one GitHub shows. It holds one program, which is not code-signed.
3. Unpack it into a folder that carries the version, so the last one stays as a way back.
4. **Do not double-click it or run it bare in a terminal:** it then starts an installer that edits your agent's own settings.
   Started by an agent, it serves MCP.

## Config

In the `.mcp.json` of the folder you open in your agent:

```json
"copperpour": {
  "command": "<folder>/copperpour/0.21.1/copperpour.exe",
  "env": { "KICAD_API_SOCKET": "<KiCad's socket, for example ipc://C:/Users/<you>/AppData/Local/Temp/kicad/api.sock>" }
}
```

Coming from Konnect with its hooks installed? They match on the name `konnect`, so keep it for the entry while you use them.
Copperpour's own hooks match on `copperpour` (0.21.1), and from 0.20.0 Copperpour no longer reads Konnect's settings, journals
or hooks ([release notes](https://github.com/Copperpour/Copperpour/releases/tag/v0.20.0)). Point the entry back at the older
folder to roll back.

## KiCad's side: three things at once

Schematic tools read and write files and work with KiCad closed. **The live board tools need all of these:**

1. KiCad, Preferences, Plugins, **Enable KiCad API** is on.
2. KiCad was started **after** that: the socket opens at the start.
3. `KICAD_API_SOCKET` names that socket. KiCad sets it only for plugins it starts itself. The path is per machine.

And the board must be open in the **first** KiCad process. A project file double-clicked in Explorer starts a second one, which
the server cannot see: open the project from inside the first.

## Health check

```bash
python skills/pcb-kicad-mcp/scripts/check-kicad.py <folder that holds .mcp.json>
```

With KiCad open it must end with `ready`; it prints the socket KiCad really opened. Run it after **every** start: twice out of
four, KiCad came up without its socket, and a restart cured it. It reads Windows' named pipes, so it is for Windows only.

## Updating

1. Unpack the new version beside the old one.
2. Run the same edits with both on two copies of your board, with KiCad closed, and compare the files, ERC, DRC and netlist.
3. Then try one live edit on a copy that is open in KiCad.
4. Only then change the entry. Restart the session.

0.18.0 and 0.21.1 were compared this way on 2026-12-23: the same edits gave the same schematic.

## Privacy

From 0.18.0 a call that fails unexpectedly stores a report on your disk; 0.21.1 still does. `report_issue` sends one to the
makers: read the text first. With `always_send` it sends every later one without asking. `discard_pending_reports` removes them,
and with `never_ask` no more are stored.

## Others looked at

The [circuit board page](../wiki/build-with-ai/pcb-design/README.md#the-tools) compares the main ones. Also read:

| Server | Why not | Read |
|---|---|---|
| BeckhamLabsLLC/kicad-jlcpcb | rests on unofficial part services, places stand-in footprints, runs no DRC | 2026-11-03 |
| Huaqiu-Electronics/kicad-mcp | heavy to install, fewer tools | 2026-08 |
| oaslananka/kicad-mcp-pro | open and active (AGPL-3.0): a fallback, not tried | 2026-12-14 |

## Known traps

They are kept with the skill: [pcb-kicad-mcp](../skills/pcb-kicad-mcp/SKILL.md#traps).
