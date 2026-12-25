---
type: ai-design
name: Make 2D drawings with AI
summary: Every way to make a 2D drawing with AI in December 2026 - part drawings with sizes, cut files for a laser, and diagrams of blocks, wiring and steps - plus how to give an AI a drawing to read, compared, and which is better for whom.
tags: [ai-agents, freecad]
keywords: [drawing, 2d, engineering-drawing, dimension, dxf, laser-cutting, sheet-metal, pdf, diagram, wiring-diagram, mermaid, drawio, d2, wireviz, ezdxf, techdraw, fusion, autocad, solidworks, text-to-cad, mcp, claude-code, codex]
job: 2d-drawing
answer: Never let an AI draw sizes from its head. For a part, let an agent write a script that draws from the 3D model; for a laser, export the flat shape from the same model; for a diagram, let it write text such as Mermaid or a draw.io file. Then look at the result.
ways: 8
tools: 13
evidence: built
last_verified: 2026-12-23
---

# Make 2D drawings with AI

For anyone who needs a drawing for a workshop, a file for a laser cutter, or a picture of how a robot is wired. These are three different
jobs, so each has its own best way. How to do each is in [the steps](steps.md), and what was tried is in [the tests](tests.md). Everything
was read on 2026-12-23.

## Short answer

- **A part drawing with sizes: draw it from the 3D model.** An agent writes a short script that takes every size from the model. If you
  use Fusion or SolidWorks, start with the drawing they make by themselves.
- **A file for a laser cutter (DXF): export the flat shape from the same model.** Never let an AI redraw it, and say the thickness in
  words, because the file does not hold it.
- **A diagram of blocks, wiring or steps: let the agent write it as text,** in Mermaid for a page on GitHub, or as a draw.io file if a
  person will move the boxes.
- **Never use a picture generator or plain chat for sizes.** There is no model behind the numbers.
- **To let an AI read a drawing, give it the DXF or the 3D file, not a photo.** Models still misread dense drawings [8][9].
- **Always look at the finished sheet.** A true number can measure the wrong thing: it happened twice in [the tests](tests.md).

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. A script that draws from the 3D model** | the agent writes it once; it runs again after every change | the script and a PDF | **Checked:** three parts drawn, with every size right after the points were corrected | a workshop needs sizes on paper |
| **2. The automatic drawing in your CAD program** | it lays out views, sizes and a parts list | a drawing linked to the model | **Claimed** by the makers [2][4] | you already use Fusion or SolidWorks |
| **3. An agent in a 2D program** | it reads or changes the open drawing by tool calls | your DWG or DXF | **Claimed** by the makers | many old drawings to check or tidy |
| **4. A cut file by code** | a script exports the flat outline as DXF | the script and the DXF | **Checked:** two cut files came out the same on two versions of FreeCAD | laser, waterjet, router |
| **5. A diagram as text** | the agent writes Mermaid, D2, Graphviz or WireViz | text in git, easy to compare | **Checked:** a cable in WireViz; the others were not tested here. GitHub draws Mermaid inside a page | the picture changes with the work |
| **6. A diagram in an editor** | it writes a draw.io or Excalidraw file | a file you can move by hand | **Claimed** by the makers | a person will finish it |
| **7. The way back: reading a drawing** | an AI reads a drawing and answers, or rebuilds the part | the answer or the model | **Checked:** 82 % right with the DXF [10]; 84.66 % of the points when rebuilding parts [7] | you have only the drawing |
| **8. Plain chat or a picture generator** | you ask for a drawing | a picture | not tested; its sizes come from no model | an idea, never a size |

Checked and claimed are two of [the four words of these pages](../README.md#how-to-read-a-page) for how far a result was proved. No test
was found in which a workshop made parts from AI-made drawings.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A printed or milled part for somebody else to make | way 1, and send the STEP file with it | the STEP is the shape, and the drawing says what matters |
| Sheet metal or a flat plate | way 4 for the cut, way 1 for the bends and the thickness | the cutter reads the DXF, the person reads the PDF |
| You work in Fusion or SolidWorks | way 2, then correct it | it follows the model, and you know the program |
| A diagram in a README | Mermaid | GitHub draws it, and a change shows as text |
| A diagram for a slide or a paper | draw.io, or the wiki's [diagram skill](../../../skills/diagram-figures/SKILL.md) | you can place every box |
| A cable or a harness | WireViz | wires, colours and pins become a drawing and a parts list |
| An old paper drawing | measure the part too | an AI's reading of a dense drawing is not reliable enough alone |

### PDF, DXF or STEP?

| File | It is | It does not say |
|---|---|---|
| STEP | the exact 3D shape | tolerance, material, which sizes matter |
| DXF | the outline to cut | **the thickness,** the material, which way a bend goes |
| PDF | sizes, notes and tolerances for a person | anything a machine can cut |

Send all three for a bent part. The open robot MABEL shows why. Its CAD drew one base plate 6.0 mm thick, its first quotes were for 2.0 mm
sheet, and the makers later published that it is cut from 3.175 mm [6]. Only their cut list settles it.

## The tools

A name leads to its row in the [AI toolbox](../ai-toolbox/README.md#cad-and-drawings), with what it does, its price, licence and last
check. Here stands what matters for a drawing. A program that is no AI tool has its own link and licence here. The numbers are those of the
ways above, and versions are the newest found on 2026-12-23.

### 1. A script that draws from the model

| Tool | Know before you start |
|---|---|
| [text-to-cad](../ai-toolbox/README.md#text-to-cad) `cad` 0.11.30 | reads a STEP from any program and writes a PDF with views, sizes, hole notes and a title block. Straight views only: no sections, no details [1]. [Tested recipe](../../../skills/cad-drawings-and-checks/SKILL.md) with 0.11.16 |
| [FreeCAD](https://github.com/FreeCAD/FreeCAD)'s TechDraw (LGPL-2.1-or-later) | drawings linked to the model, with sections; can be scripted. Not tried here |

### 2. Automatic drawings in CAD programs

| Program | What its maker says |
|---|---|
| Autodesk Fusion | makes sheets for the assembly, each part and each flat pattern, with a parts list, a bend table and one of eight ways to place sizes [2] |
| [SolidWorks](../ai-toolbox/README.md#solidworks-ai-companions) | its AI companions add sizes and tolerances by manufacturing standards [4]. A tolerance is a decision: check each one |
| [Adam](../ai-toolbox/README.md#adam) | makes drawings from models in Fusion, Onshape, SolidWorks and others |

### 3. An agent in a 2D program

[Autodesk's own server](../ai-toolbox/README.md#autocad-mcp) works inside AutoCAD, for its own assistant, and in plain AutoCAD it only reads
and analyses [3]. Many people have published other AutoCAD servers; none was tried here.

### 4. Cut files

| Tool | Know before you start |
|---|---|
| [FreeCAD by script](../../../skills/cad-freecad-scripting/SKILL.md) | exports the flat face of the model you already have |
| [ezdxf](https://github.com/mozman/ezdxf) (MIT) | Python that writes and reads DXF; the usual choice for an agent, and good for checking a file: layers, closed outlines, size |
| `cad dxf dfm` in [text-to-cad](../../../skills/cad-drawings-and-checks/SKILL.md) | finds slots narrower than the cut and thin webs. For a bent part, `cad step dfm --process sheet` checks the STEP and gives the size of the flat piece |

### 5 and 6. Diagrams

| Tool | Best for |
|---|---|
| [Mermaid](https://github.com/mermaid-js/mermaid) (MIT) | flow, sequence and state diagrams inside Markdown |
| [D2](https://github.com/terrastruct/d2) (MPL-2.0) | larger block diagrams from text |
| [WireViz](https://github.com/wireviz/WireViz) 0.4.1 (GPL-3.0) | cables and harnesses from a short text file. Run on 2026-12-25: eight lines gave a CAN cable as picture, web page and parts list. Needs Graphviz's `dot`, which FreeCAD brings along in its `bin` folder. No release since July 2024, but still worked on |
| [draw.io's server and plugin](../ai-toolbox/README.md#drawio-mcp) | diagrams inside Claude or ChatGPT, or `.drawio` files from Claude Code and Codex. The hosted one needs no account and says it stores nothing [5] |
| Excalidraw servers | hand-drawn looks. [mcp_excalidraw](../ai-toolbox/README.md#mcp-excalidraw), by a volunteer, is kept up (2026-12-24). [Excalidraw's own](https://github.com/excalidraw/excalidraw-mcp) has no licence file and no change since March 2026. Not compared here |

## When the answer changes

- **Somebody has parts made from AI-made drawings and measures them:** this page can then say "made" or "measured".
- **`cad` learns sections and details,** or a tested FreeCAD recipe for them appears here: use it for parts with inside shapes.
- **Fusion's or SolidWorks's automatic drawings get an independent test.**

## Looked at and left out

| Tool | Why |
|---|---|
| Picture generators | the shapes look right and the sizes mean nothing |
| Community AutoCAD servers | many, by single authors; none was tried |
| LibreCAD, QCAD | good 2D programs for a person; no agent link was looked for |

## Sources

1. [text-to-cad: the engineering-drawing skill](https://github.com/earthtojake/text-to-cad/tree/main/skills/engineering-drawing), written for cad 0.11.30, accessed 2026-12-23
2. [Autodesk Fusion help: automation preferences for drawings](https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-REF-AUTO-PREFERENCES.htm), accessed 2026-12-23
3. [Autodesk: AutoCAD and Civil 3D MCP server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-AutoCADCivil3DMcp/files/ADSKMCP_AutoCADCivil3DMcp_autodesk_autocad_civil_3d_mcp_html.html), accessed 2026-12-23
4. [SolidWorks: AI Virtual Companions](https://www.solidworks.com/product/solidworks-design/ai-virtual-companions), accessed 2026-12-23
5. [draw.io: MCP server and plugins for AI assistants](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/), accessed 2026-12-23
6. [MABEL: sheet-metal files and cut list, commit bc27966](https://github.com/robotmabel/open_mabel/tree/bc27966/hardware/sheet_metal), 2026-12-18, accessed 2026-12-23
7. [Parametric CAD Bench v3, abstract](https://arxiv.org/abs/2611.02659), accessed 2026-12-23
8. [CADAgentBench, abstract](https://arxiv.org/abs/2612.06015), accessed 2026-12-23
9. [MechVQA, abstract](https://arxiv.org/abs/2605.30794), accessed 2026-12-23
10. [AutoMind-DCAD, abstract](https://arxiv.org/abs/2612.16158), accessed 2026-12-23
