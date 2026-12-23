"""Is KiCad ready for its MCP server, Copperpour or Konnect?

    python check-kicad.py [the folder that holds .mcp.json; default: the current one]

The schematic tools read files and work with KiCad closed; the PCB tools talk to KiCad through
the IPC API, which needs three things at once:
  1. KiCad > Preferences > Plugins > "Enable KiCad API" is on (kicad_common.json)
  2. KiCad was started AFTER that, because the socket is opened at startup
  3. KICAD_API_SOCKET in .mcp.json names that socket; KiCad sets it only for plugins it
     launches, and Claude Code launches the server, so it must be written there

Checks: kicad-cli, the server binary, the API setting, the socket KiCad opened, and that
the socket matches .mcp.json. Standard library only; Windows paths.
"""
import json
import os
import subprocess
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
failed = 0


def report(ok, label, detail=""):
    global failed
    failed += not ok
    print("%-4s %s%s" % ("PASS" if ok else "FAIL", label, "  " + detail if detail else ""))
    return ok


def kicad_pipes():
    try:
        return [n for n in os.listdir("\\\\.\\pipe\\") if "kicad" in n.lower()]
    except OSError:
        return []


with open(os.path.join(ROOT, ".mcp.json"), encoding="utf-8") as f:
    servers = json.load(f)["mcpServers"]
server = next(servers[name] for name in ("copperpour", "konnect") if name in servers)
# Claude Code expands ${VAR} in .mcp.json, so do the same.
binary = os.path.expandvars(server["command"])
configured = server.get("env", {}).get("KICAD_API_SOCKET", "")

report(os.path.isfile(binary), "1 server binary", binary)

kicad_cli = r"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe"
try:
    version = subprocess.run([kicad_cli, "version"], capture_output=True, text=True, timeout=30).stdout.strip()
    report(bool(version), "2 kicad-cli", version)
except OSError as e:
    report(False, "2 kicad-cli", "%s: %s" % (kicad_cli, e))

settings = os.path.join(os.environ.get("APPDATA", ""), "kicad", "10.0", "kicad_common.json")
try:
    with open(settings, encoding="utf-8") as f:
        enabled = bool(json.load(f).get("api", {}).get("enable_server"))
except (OSError, ValueError):
    enabled = False
report(enabled, "3 KiCad API enabled", "" if enabled else "Preferences > Plugins > Enable KiCad API, then restart KiCad")

pipes = kicad_pipes()
report(bool(pipes), "4 KiCad opened its API socket", pipes[0] if pipes else "start KiCad (after enabling the API)")

if pipes:
    expected = "ipc://" + pipes[0].replace("\\\\.\\pipe\\", "")
    same = configured.lower().replace("/", "\\") == expected.lower().replace("/", "\\")
    report(same, "5 .mcp.json KICAD_API_SOCKET matches", "" if same else
           "configured %s, KiCad has %s (the 8.3 user-folder name is machine-specific)" % (configured, expected))

print("\n%s" % ("ready" if not failed else "%d check(s) failed" % failed))
sys.exit(1 if failed else 0)
