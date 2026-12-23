"""Install the FreeCAD MCP addon into FreeCAD's user Mod folder, from a clone of its repository.

    git clone --depth 1 --branch v0.1.28 https://github.com/neka-nat/freecad-mcp CLONE
    python install-freecad-addon.py CLONE            show what would change
    python install-freecad-addon.py CLONE --apply    do it
    python install-freecad-addon.py CLONE --dest DIR use another Mod folder

Take the tag that matches the bridge's version in .mcp.json. An existing different copy is backed up
OUTSIDE Mod/ first, because FreeCAD loads every folder in Mod/ as a workbench. Close FreeCAD before
applying, then start it again and start the RPC server. The user folder is Windows'; on Linux and
macOS pass --dest (App.getUserAppDataDir() in FreeCAD's Python console, then Mod).
"""
import argparse
import filecmp
import os
import shutil
import sys
import time

DEFAULT_MOD = os.path.join(os.environ.get("APPDATA", ""), "FreeCAD", "v1-1", "Mod")     # 26.3.0 uses v1-1 too


def differences(source, target):
    """Relative paths that are missing or different in target. Ignores caches."""
    out = []
    for root, dirs, files in os.walk(source):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for name in files:
            rel = os.path.relpath(os.path.join(root, name), source)
            other = os.path.join(target, rel)
            if not os.path.isfile(other):
                out.append("missing  " + rel)
            elif not filecmp.cmp(os.path.join(root, name), other, shallow=False):
                out.append("differs  " + rel)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clone", help="a clone of neka-nat/freecad-mcp at the bridge's version")
    ap.add_argument("--dest", default=DEFAULT_MOD, help="FreeCAD's Mod folder")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    source = os.path.join(args.clone, "addon", "FreeCADMCP")
    if not os.path.isdir(source):
        sys.exit("no addon/FreeCADMCP in " + args.clone)
    if not args.dest or not os.path.isdir(os.path.dirname(args.dest)):
        sys.exit("FreeCAD's user folder not found; pass --dest <Mod folder>: " + str(args.dest))
    target = os.path.join(args.dest, "FreeCADMCP")

    changes = differences(source, target) if os.path.isdir(target) else ["not installed"]
    if not changes:
        print("up to date: %s matches the clone" % target)
        return
    print("%d change(s) for %s" % (len(changes), target))
    for c in changes[:20]:
        print("  " + c)
    if not args.apply:
        print("dry run; add --apply to install")
        return

    if os.path.isdir(target):
        backup = os.path.join(os.path.dirname(args.dest), "backups", "FreeCADMCP-" + time.strftime("%Y%m%d-%H%M%S"))
        shutil.copytree(target, backup)
        shutil.rmtree(target)
        print("old copy saved to " + backup)
    shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__"))
    left = differences(source, target)
    print("installed; verification:", "identical" if not left else left)
    print("start FreeCAD, then the RPC server (FreeCAD MCP toolbar)")


if __name__ == "__main__":
    main()
