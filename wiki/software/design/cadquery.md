---
type: tool
name: CadQuery
summary: A free Python library for exact CAD parts and assemblies, older than build123d and with more examples; most research tests of AI that writes CAD use it.
tags: [ai-agents, python, benchmark]
keywords: [cad, code-cad, cad-as-code, step, stl, dxf, 3mf, opencascade, cq-editor, assembly, parametric, ocp]
kind: library
area: cad
support: documented
license: Apache-2.0
links: {repo: "https://github.com/CadQuery/cadquery", docs: "https://cadquery.readthedocs.io/", site: }
version: {tested: , latest: 2.8.0, as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# CadQuery

Python scripts that describe a part much as you would tell it to a person: a plate, holes in its corners, the edges rounded [1]. The kernel is Open
Cascade, as in [build123d](build123d.md) and [FreeCAD](freecad.md).

## When to use it

- **Your agent already knows it.** It is older than build123d, so more code of it is on the web, and most
  [tests of AI and CAD](../../build-with-ai/3d-cad/tests.md#benchmarks) were made with it.
- **You need assemblies:** parts can be put together from other parts and assemblies [1].
- **A new project without old code:** look at build123d first. Its scripts read more like normal Python.

## Setup

`pip install cadquery` or conda, which its makers support better [1]. 2.8.0 is from 2026-06-20 and asks for Python 3.11 or newer [2]. CQ-editor is a
small window that shows the part beside the script [1].

## Files for a robot

STEP and DXF without loss; STL, 3MF, AMF and VRML as meshes [1].

## How an agent works with it

It writes a script, runs it, and measures the solid, as with build123d. No server is needed. **Not tried here.** What agents get wrong with it:
[the tests](../../build-with-ai/3d-cad/tests.md#what-they-agree-on).

## Traps

- **Its README and its package do not agree on Python:** the README still says 3.9 to 3.12 [1], the package asks for 3.11 or newer [2]. Believe the package.
- **Chosen edges move.** A script picks edges by rules such as "the highest". After a change the rule may pick another edge, without an error. Measure the part
  again.
- **Do not mix it with build123d in one script.** The objects of one are not those of the other. Pass a STEP between them.

## Alternatives

[build123d](build123d.md) and [OpenSCAD](openscad.md), or FreeCAD's own Python.

## Sources

1. [CadQuery repository: README and LICENSE](https://github.com/CadQuery/cadquery), accessed 2026-12-25
2. [CadQuery on PyPI](https://pypi.org/project/cadquery/), accessed 2026-12-25
