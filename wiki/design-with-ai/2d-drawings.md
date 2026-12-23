---
type: ai-design
name: Make 2D drawings with AI
summary: Every way to make a 2D drawing with AI in December 2026 - part drawings with sizes, cut files for a laser, and diagrams of blocks, wiring and steps - plus how to give an AI a drawing to read; what each way has really shown, which is better for whom, and the steps from a 3D model to a sheet a workshop can use.
tags: [drawing, 2d, engineering-drawing, dimension, dxf, laser-cutting, sheet-metal, pdf, diagram, wiring-diagram, mermaid, drawio, d2, wireviz, ezdxf, techdraw, freecad, fusion, autocad, solidworks, text-to-cad, mcp, claude-code, codex]
job: 2d-drawing
answer: Never let an AI draw sizes from its head. For a part, let an agent write a script that draws from the 3D model; for a laser, export the flat shape from the same model; for a diagram, let it write text such as Mermaid or a draw.io file. Then look at the result.
ways: 8
tools: 13
evidence: built
last_verified: 2026-12-23
sources:
  - {url: "https://github.com/earthtojake/text-to-cad/tree/main/skills/engineering-drawing", title: "text-to-cad: the engineering-drawing skill (cad 0.11.30)", accessed: 2026-12-23}
  - {url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Drawing/files/DWG-REF-AUTO-PREFERENCES.htm", title: "Autodesk Fusion help: automation preferences for drawings", accessed: 2026-12-23}
  - {url: "https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-AutoCADCivil3DMcp/files/ADSKMCP_AutoCADCivil3DMcp_autodesk_autocad_civil_3d_mcp_html.html", title: "Autodesk: AutoCAD and Civil 3D MCP server", accessed: 2026-12-23}
  - {url: "https://www.solidworks.com/product/solidworks-design/ai-virtual-companions", title: "SolidWorks: AI Virtual Companions", accessed: 2026-12-23}
  - {url: "https://www.drawio.com/docs/manual/generate/drawio-mcp-server/", title: "draw.io: MCP server and plugins for AI assistants", accessed: 2026-12-23}
  - {url: "https://github.com/robotmabel/open_mabel/tree/bc27966/hardware/sheet_metal", title: "MABEL: sheet-metal files and cut list, commit bc27966 (2026-12-18)", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2611.02659", title: "Parametric CAD Bench v3, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2612.06015", title: "CADAgentBench, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2605.30794", title: "MechVQA: questions about mechanical drawings, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2612.16158", title: "AutoMind-DCAD: geometric questions answered from DXF files, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2602.18296", title: "Mapping drawing notes to 3D CAD features with LLM-assisted reasoning, abstract", accessed: 2026-12-23}
---

# Make 2D drawings with AI

For anyone who needs a drawing for a workshop, a file for a laser cutter, or a picture of how a robot is wired. These are three
different jobs, so each has its own best way. Everything was read on 2026-12-23. The results marked "run here" were run for this wiki
on that day, and can be [run again](../../skills/cad-drawings-and-checks/SKILL.md#checks); others come from private builds and say so.

## Short answer

- **A part drawing with sizes: draw it from the 3D model.** An agent writes a short script that takes every size from the model. If
  you use Fusion or SolidWorks, start with the drawing they make by themselves.
- **A file for a laser cutter (DXF): export the flat shape from the same model.** Never let an AI redraw it, and say the thickness in
  words, because the file does not hold it.
- **A diagram of blocks, wiring or steps: let the agent write it as text,** in Mermaid for a page on GitHub, or as a draw.io file if a
  person will move the boxes.
- **Never use a picture generator or plain chat for sizes.** There is no model behind the numbers.
- **To let an AI read a drawing, give it the DXF or the 3D file, not a photo.** Models still misread dense drawings [8][9].
- **Always look at the finished sheet.** A true number can measure the wrong thing. It happened twice in the tests below.

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. A script that draws from the 3D model** | the agent writes it once; it runs again after every change | the script and a PDF | **Checked:** three parts drawn, with every size right after the points were corrected (one run here, two in a private build) | a workshop needs sizes on paper |
| **2. The automatic drawing in your CAD program** | it lays out views, sizes and a parts list | a drawing linked to the model | **Claimed** by the makers [2][4] | you already use Fusion or SolidWorks |
| **3. An agent in a 2D program** | it reads or changes the open drawing by tool calls | your DWG or DXF | **Claimed** by the makers | many old drawings to check or tidy |
| **4. A cut file by code** | a script exports the flat outline as DXF | the script and the DXF | **Checked:** two cut files came out the same, byte for byte, on two versions of FreeCAD (private build, 2026-12) | laser, waterjet, router |
| **5. A diagram as text** | the agent writes Mermaid, D2, Graphviz or WireViz | text in git, easy to compare | not tested here; GitHub draws Mermaid inside a page | the picture changes with the work |
| **6. A diagram in an editor** | it writes a draw.io or Excalidraw file | a file you can move by hand | **Claimed** by the makers | a person will finish it |
| **7. The way back: reading a drawing** | an AI reads a drawing and answers, or rebuilds the part | the answer or the model | **Checked:** 82 % right with the DXF [10]; 84.66 % of the points when rebuilding parts [7] | you have only the drawing |
| **8. Plain chat or a picture generator** | you ask for a drawing | a picture | not tested; its sizes come from no model | an idea, never a size |

**Checked:** it passed the software's own checks, or was compared with the model. **Claimed:** only the maker says so. No test was
found in which a workshop made parts from AI-made drawings.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A printed or milled part for somebody else to make | way 1, and send the STEP file with it | the STEP is the shape, and the drawing says what matters |
| Sheet metal or a flat plate | way 4 for the cut, way 1 for the bends and the thickness | the cutter reads the DXF, the person reads the PDF |
| You work in Fusion or SolidWorks | way 2, then correct it | it follows the model, and you know the program |
| A diagram in a README | Mermaid | GitHub draws it, and a change shows as text |
| A diagram for a slide or a paper | draw.io, or the wiki's [diagram skill](../../skills/diagram-figures/SKILL.md) | you can place every box |
| A cable or a harness | WireViz | wires, colours and pins become a drawing and a parts list |
| An old paper drawing | measure the part too | an AI's reading of a dense drawing is not reliable enough alone |

### PDF, DXF or STEP?

| File | It is | It does not say |
|---|---|---|
| STEP | the exact 3D shape | tolerance, material, which sizes matter |
| DXF | the outline to cut | **the thickness,** the material, which way a bend goes |
| PDF | sizes, notes and tolerances for a person | anything a machine can cut |

Send all three for a bent part. The open robot MABEL shows why. Its CAD drew one base plate 6.0 mm thick, its first quotes were for
2.0 mm sheet, and the makers later published that it is cut from 3.175 mm [6]. Only their cut list settles it.

## The tools

The numbers are those of the ways above. Versions are the newest found on 2026-12-23.

### 1. A script that draws from the model

| Tool | Licence | Know before you start |
|---|---|---|
| [text-to-cad](https://github.com/earthtojake/text-to-cad) `cad` 0.11.30 | MIT | reads a STEP from any program and writes a PDF with views, sizes, hole notes and a title block. Straight views only: no sections, no details [1]. [Tested recipe](../../skills/cad-drawings-and-checks/SKILL.md) with 0.11.16 |
| [FreeCAD](https://github.com/FreeCAD/FreeCAD)'s TechDraw | LGPL-2.1-or-later | drawings linked to the model, with sections; can be scripted. Not tried here |

### 2. Automatic drawings in CAD programs

| Program | What its maker says |
|---|---|
| Autodesk Fusion | makes sheets for the assembly, each part and each flat pattern, with a parts list, a bend table and one of eight ways to place sizes [2] |
| SolidWorks | its AI companions add sizes and tolerances by manufacturing standards [4]. A tolerance is a decision: check each one |
| [Adam](https://adam.new/) | makes drawings from models in Fusion, Onshape, SolidWorks and others |

### 3. An agent in a 2D program

Autodesk's own server works inside AutoCAD, for its own assistant, and in plain AutoCAD it only reads and analyses [3]. Many people have
published other AutoCAD servers; none was tried here.

### 4. Cut files

| Tool | Licence | Know before you start |
|---|---|---|
| [FreeCAD by script](../../skills/cad-freecad-scripting/SKILL.md) | LGPL-2.1-or-later | exports the flat face of the model you already have |
| [ezdxf](https://github.com/mozman/ezdxf) | MIT | Python that writes and reads DXF; the usual choice for an agent, and good for checking a file: layers, closed outlines, size |
| `cad dxf dfm` in [text-to-cad](../../skills/cad-drawings-and-checks/SKILL.md) | MIT | finds slots narrower than the cut and thin webs. It refused a 0.1 mm slot, as it must (run here) |

### 5 and 6. Diagrams

| Tool | Licence | Best for |
|---|---|---|
| [Mermaid](https://github.com/mermaid-js/mermaid) | MIT | flow, sequence and state diagrams inside Markdown |
| [D2](https://github.com/terrastruct/d2) | MPL-2.0 | larger block diagrams from text |
| [WireViz](https://github.com/wireviz/WireViz) 0.4 | GPL-3.0 | cables and harnesses from a short text file |
| [draw.io's server and plugin](https://www.drawio.com/docs/manual/generate/drawio-mcp-server/) | see its page | made by draw.io: diagrams inside Claude or ChatGPT, or `.drawio` files from Claude Code and Codex. The hosted one needs no account and says it stores nothing [5] |
| Excalidraw servers | several, by volunteers | hand-drawn looks; not compared here |

## What tests show

### Drawings and cut files

| Drawing | Tool | Result | What a person did |
|---|---|---|---|
| Test plate, 120 × 80 × 6 mm, four holes (run here) | an agent's script with `cad` | **Checked.** All sizes right. In the first run the lines of the "100" stood on the holes' edges, not on their centres | looked at the picture |
| Aluminium base plate, 430 × 432 mm, ten holes (private build, 2026-11) | the same | **Checked.** The first try joined the wrong pair of holes and printed a true but useless 278.2 mm | compared each size with the model |
| Printed camera holder, 34 × 69 × 37 mm (private build, 2026-11) | the same | **Checked.** All sizes right; a sloped face looks shorter than it is, as in any straight view | the same |
| Two laser files (private build, 2026-12) | FreeCAD by script | **Checked.** The same byte for byte on FreeCAD 1.1 and 26.3 | nothing |

### Reading drawings

Only the abstracts were read.

| Test | Task | Result |
|---|---|---|
| Parametric CAD Bench v3 [7] | rebuild 40 parts from their drawings, in FreeCAD | the best system got 84.66 % of the points |
| CADAgentBench [8] | the same kind of work with real industrial parts | "dense drawings remain hard", even with a 3D view |
| MechVQA [9] | 21,000 questions about 3,300 drawings | general models are "brittle": they miss small signs and mix up views |
| AutoMind-DCAD [10] | 290 questions about sizes in real drawings | 82.1 % for a trained model that read the DXF, 79.0 % for one that read the DXF as plain text, 67.2 % for a general model |
| Notes to features [11] | link each note of a drawing to the 3D feature it means, on 20 real pairs | 83.67 % of its links were right, and it found 90.46 % of them |

### What they agree on

1. **Sizes must come from a model,** never from the AI's picture of the part.
2. **The number can be right and the drawing wrong.** Look at where each line starts and ends.
3. **A file beats a picture.** An AI that can read the DXF or the STEP does not have to guess.
4. **A person signs a tolerance.** No tool here knows which fit your part needs.

## Step by step

### A part drawing

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Purpose | asks who will make it, and how | say which sizes matter: fits, hole patterns, outside sizes | each important size is named |
| 2. Draw | writes the script, taking every point from the model | choose sheet and scale | the script runs, and its own checks on holes and thickness pass |
| 3. Look | turns the PDF into a picture and reads it | follow every dimension line to both of its ends | each number measures what its label says |
| 4. Tolerances | lists the sizes that have none | add them where parts fit together | nothing is invented |
| 5. Send | packs PDF and STEP, with the revision in both names | check that both come from the same model | the workshop asks no questions, or you add the answer to the script |

### A cut file

1. Export the flat outline from the model, at 1:1 in millimetres.
2. Put outside cuts, inside cuts and bend lines on separate layers, and name them. MABEL's cut list says which to cut and which not [6].
3. Check it with a program: every outline closed, the outside size, the number of holes, nothing narrower than the cut.
4. Write **the material and the thickness** in the file name and in the order.
5. For bends, send the folded STEP too, and ask the shop to confirm the bend allowance.

### A diagram

1. Say who reads it and the one thing they should learn. One diagram, one question.
2. Let the agent write it as text. Keep the text beside the page it explains.
3. Look at the picture at its real size. Shorten labels before you make the letters smaller.
4. Compare every box and arrow with the real files: names, pins, topics.

## Faults to look for

| Look for | What happened |
|---|---|
| a dimension between the wrong points | a true 278.2 mm between two holes nobody asked about (private build); lines one radius beside the centres (run here) |
| a missing thickness | one plate, three numbers: 6.0, 2.0 and 3.175 mm [6] |
| a sloped face | drawn shorter than it is; add a note or a view along the slope |
| text on the frame, cut titles | seen in two of the drawings above; nothing warns you |
| an invented tolerance | ask where each one comes from |
| a drawing older than the part | print the revision, and draw again after every change |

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
11. [Mapping drawing notes to 3D CAD features, abstract](https://arxiv.org/abs/2602.18296), accessed 2026-12-23
