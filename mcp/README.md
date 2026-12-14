# MCP servers

MCP servers let the agent drive engineering tools instead of only advising. This folder has one
setup guide per server, named after it: `freecad.md`, `konnect.md`.

Each guide says:

1. What the server does and which work it is for.
2. The pinned version and its [source registry](../sources/registry.yaml) entry.
3. How to install it on Windows, Linux and macOS.
4. The config block for `.mcp.json`.
5. A health check, and what to do when it fails.
6. Known traps.

## Config

The servers go in `.mcp.json` in the folder you open in your agent: the wiki's root for a project
inside the wiki, the project's root when the wiki sits inside the project, and the workspace folder
or the project when they sit side by side ([projects/README.md](../projects/README.md)). Claude Code
reads `.mcp.json` only from the folder it was opened in, so one in a subfolder is not read.

- **No `.mcp.json` there yet:** copy [`.mcp.example.json`](../.mcp.example.json) to it.
- **One already there:** add the servers you need to its `mcpServers` and keep the rest. Never
  replace it.

Then fill in the `<…>` placeholders, which are paths on your own machine. The wiki's own
`.mcp.json` is gitignored; another folder's may not be (`git check-ignore .mcp.json` prints nothing
then). Keep your machine paths out of a shared file, for example with Claude Code's
`claude mcp add --scope local`, which keeps a server for you alone.

The FreeCAD and Konnect guides are written in Phase 5, or move here from OrbiBot if it comes in
first.
