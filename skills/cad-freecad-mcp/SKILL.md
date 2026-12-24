---
name: cad-freecad-mcp
description: >-
  Drive FreeCAD from an agent through the freecad-mcp server: which tool fits which job, when to build headless
  instead, what to do when a call hangs, and how to keep the server private. Use when starting a CAD session, when a
  freecad MCP call hangs, times out or fails to connect, or when choosing between execute_code, execute_code_async and
  execute_code_headless.
license: Apache-2.0
metadata:
  sources: [freecad-mcp, freecad]
  evidence: built
  last_verified: 2026-12-24
---

# FreeCAD through its MCP server

For [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp) 0.1.28. Installing it is
[mcp/freecad.md](../../mcp/freecad.md). Used on FreeCAD 1.1.4 on Windows; on 26.3.0 only the headless build was run.
*Documented* means upstream says so and it was not run here.

## When to use

- Looking at a model in the open window, a screenshot, a small live edit while someone watches.
- A heavy or crash-prone job that should not touch the window: `execute_code_headless`.
- **Not for the design itself.** What should stay goes into a build script
  ([cad-freecad-parametric](../cad-freecad-parametric/SKILL.md)); an edit in the window is never the record.

## Before use

Check that one source, in the wiki's folder, two levels above this skill's own:

```bash
uv run tools/check_sources.py --before-use freecad-mcp
```

Nothing new: go on. A newer version: read its release notes, say what changed, and stay on the version tested here until somebody has
tried the new one. No network: say that it was not checked.
Without the wiki's folder, compare [its versions](https://pypi.org/project/freecad-mcp/#history) with the one above.

## Quick start

1. FreeCAD is open and its RPC server is started (toolbar *FreeCAD MCP*).
2. `get_rpc_status` shows `addon_version` equal to the bridge's and `gui_dispatch.state: healthy`.
3. No Document Recovery dialog is waiting. A dialog blocks the window's thread, and every live tool then times out.

## Which tool

| Job | Tool | Why |
|---|---|---|
| Look at the model | `get_view`, `get_objects`, `get_object` | read-only, fast |
| A small edit while someone watches | `create_object`, `edit_object`, `delete_object` | about 0.1 s |
| A short script on the open document | `execute_code` | the window's thread, shared names, 90 s by default |
| **Build or rebuild a model** | `execute_code_headless` | a `freecadcmd` process of its own, so a crash cannot touch the window. The default for builds |
| Slow pure geometry | `execute_code_async`, then `get_async_status` | returns a job id; touching a document needs its `commit()` (documented) |
| Show a headless result in the open window | `reload_document` | FreeCAD does not read an open file again by itself |
| FEA | `run_fem_analysis` | CalculiX; blocks the window |

`execute_code_headless` shares nothing: the script opens, saves and imports all it needs, and only a saved file
survives.

## Traps

- **A heavy vendor STEP blocks the window for minutes.** One of 21,571 entities ran past 5 minutes and past the 90 s
  budget twice. Read it headless, or model a plain stand-in of its size.
- **A timed-out `execute_code` is not cancelled** (documented). It keeps running and its result is lost. Check
  `get_rpc_status` before trying again.
- **`GUI_DISPATCH_STUCK`** (documented): new live calls are refused until the stuck one returns. Wait for `healthy`; if
  it never comes, the person stops and starts the RPC server from the addon's menu. If that does not help, they close
  FreeCAD with File, Exit, open it, make an empty document and start the server again.
- **Calls that waited run when it wakes up** (seen on 1.1.3). Look for documents that nobody meant to make.
- **An open document may be older than its file.** Reload it, or read the file headless.
- **Old bridges stay behind.** Each session starts a `freecad-mcp` process of its own, and those of closed sessions pile up.
- **`execute_code` sends a picture back every time.** Pass `include_screenshot=False` when there is nothing to see (documented).
- **Never kill someone's FreeCAD or close their documents.** Ask.

## When a call hangs

Take one step at a time; each rules out one cause. Use a separate client for step 4, so it does not queue behind the
stuck call.

| # | Look at | It means |
|---|---|---|
| 1 | the FreeCAD process: alive, answering, CPU | high CPU is still working, not hung |
| 2 | port 9875 accepts a connection | closed: the RPC server was not started |
| 3 | an open dialog | a disabled main window and a second window: answer the dialog |
| 4 | `get_rpc_status` | `healthy` and no operation: idle. A named operation whose time grows: stuck |
| 5 | `ping` answers but a live call hangs | `ping` goes round the window's thread, so it proves nothing about it |

## Checks

```bash
python scripts/check-freecad.py <folder that holds .mcp.json>
```

Port, versions, privacy and one headless build. It must end with `ready`.

## Related

- [mcp/freecad.md](../../mcp/freecad.md): install, update, keep it private
- [cad-freecad-scripting](../cad-freecad-scripting/SKILL.md)
