"""Is FreeCAD ready for its MCP server?

    python check-freecad.py [the folder that holds .mcp.json; default: the current one]

Checks, in order, each failing for a different reason:
  1. the RPC port accepts a connection
  2. get_rpc_status: GUI dispatch healthy, addon version equal to the pinned bridge
  3. the server is bound to localhost only (the LAN address must refuse)
  4. a headless build in a separate freecadcmd process produces the right volume

Standard library only; it never calls execute_code and creates no document in the window. The
freecadcmd path and the version are read from .mcp.json, so there is one place to change them.
"""
import json
import os
import socket
import subprocess
import sys
import tempfile
import xmlrpc.client

FOLDER = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
PORT = 9875
failed = 0


def report(ok, label, detail=""):
    global failed
    failed += not ok
    print("%-4s %s%s" % ("PASS" if ok else "FAIL", label, "  " + detail if detail else ""))
    return ok


def port_open(host):
    s = socket.socket()
    s.settimeout(3)
    try:
        s.connect((host, PORT))
        return True
    except OSError:
        return False
    finally:
        s.close()


def mcp_config():
    with open(os.path.join(FOLDER, ".mcp.json"), encoding="utf-8") as f:
        servers = json.load(f)["mcpServers"]
    args = next(servers[name]["args"] for name in ("freecad", "freecad-mcp") if name in servers)
    return args[0].split("@")[1], args[args.index("--freecadcmd") + 1].strip('"')


def lan_address():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except OSError:
        return None
    finally:
        s.close()


version, freecadcmd = mcp_config()
running = port_open("127.0.0.1")
if report(running, "1 RPC port %d on 127.0.0.1" % PORT, "" if running
          else "start FreeCAD and the RPC server (FreeCAD MCP toolbar)"):
    socket.setdefaulttimeout(10)
    status = xmlrpc.client.ServerProxy("http://127.0.0.1:%d" % PORT).get_rpc_status()
    state = status.get("gui_dispatch", {}).get("state")
    report(state == "healthy", "2a GUI dispatch", str(state))
    got = status.get("addon_version")
    report(got == version, "2b addon version", "addon %s, bridge pinned %s" % (got, version)
           + ("" if got == version else "  -> install-freecad-addon.py --apply"))
    lan = lan_address()
    if lan and not lan.startswith("127."):
        shut = not port_open(lan)
        report(shut, "3 not reachable on LAN address %s" % lan,
               "" if shut else "turn Remote Connections off, restart the RPC server")
    else:
        print("SKIP 3 no LAN address found")

script = ("import FreeCAD, Part\nd = FreeCAD.newDocument('c')\nb = d.addObject('Part::Box', 'B')\n"
          "b.Length, b.Width, b.Height = 30, 20, 10\nd.recompute()\nprint('VOLUME', b.Shape.Volume)\n")
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    path = os.path.join(tmp, "probe.py")
    with open(path, "w") as f:
        f.write(script)
    try:
        out = subprocess.run([freecadcmd, path], capture_output=True, text=True, timeout=120).stdout
        report("VOLUME 6000" in out, "4 headless build (30x20x10 box)", freecadcmd)
    except (OSError, subprocess.TimeoutExpired) as e:
        report(False, "4 headless build", "%s: %s" % (freecadcmd, e))

print("\n%s" % ("ready" if not failed else "%d check(s) failed" % failed))
sys.exit(1 if failed else 0)
