"""Do the recipes still hold on the installed FreeCAD? Run it after every FreeCAD update.

    python run-recipes.py "C:/Program Files/FreeCAD 26.3/bin/freecadcmd.exe" [recipe number ...]

Takes each Python block out of references/recipes.md, runs it in a freecadcmd process of its own,
four at a time, and prints one line a recipe. Exit code 1 if one fails. Standard library only.
"""
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
RECIPES = os.path.join(HERE, "..", "references", "recipes.md")
# freecadcmd hides an exception's text, exits 0 and runs the file again, so the recipe runs inside this
GUARD = """import os, sys, traceback
try:
    exec(compile(open({recipe!r}, encoding="utf-8").read(), "recipe", "exec"), {{"__name__": "recipe"}})
    print("RECIPE PASSED")
except BaseException:
    print("RECIPE FAILED: " + traceback.format_exc())
sys.stdout.flush()
"""
STEP = "import Part; Part.makeBox(30, 20, 10).cut(Part.makeCylinder(3, 10)).exportStep(r'%s')"


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    freecadcmd, wanted = sys.argv[1], set(sys.argv[2:])
    text = open(RECIPES, encoding="utf-8").read()
    found = re.findall(r"^## (\d+)\. ([^\n]+)\n.*?```python\n(.*?)```", text, re.M | re.S)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        sample = os.path.join(tmp, "sample.step").replace("\\", "/")      # recipe 12 reads a STEP file
        subprocess.run([freecadcmd, "-c", STEP % sample], capture_output=True, timeout=120)

        def run(item):
            number, title, code = item
            recipe, guard = (os.path.join(tmp, "%s-%s.py" % (kind, number)) for kind in ("recipe", "guard"))
            with open(recipe, "w", encoding="utf-8") as f:
                f.write(code)
            with open(guard, "w", encoding="utf-8") as f:
                f.write(GUARD.format(recipe=recipe))
            out = subprocess.run([freecadcmd, guard], capture_output=True, text=True, encoding="utf-8", errors="replace",
                                 timeout=300, env=dict(os.environ, FC_STEP=sample)).stdout
            return number, title, "RECIPE PASSED" in out, out

        todo = [i for i in found if not wanted or i[0] in wanted]
        with ThreadPoolExecutor(4) as pool:
            results = list(pool.map(run, todo))
    failed = [r for r in results if not r[2]]
    for number, title, ok, out in results:
        print("%s %2s. %s" % ("ok   " if ok else "WRONG", number, title))
        if not ok:
            print("      " + out[out.find("RECIPE FAILED"):].strip().replace("\n", "\n      ")[:1500])
    print("%d recipe(s), %d failed" % (len(results), len(failed)))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
