---
type: ai-tests
name: "Make 2D drawings with AI: the tests"
summary: What AI has really shown with 2D drawings by December 2026 - three part drawings and two cut files made by an agent and compared with their models, and five studies of how well AI models read a drawing.
tags: [ai-agents, freecad, benchmark]
keywords: [drawing, dimension, dxf, cad-bench, mechvqa, cadagentbench, drawing-reading]
job: 2d-drawing
evidence: built
last_verified: 2026-12-23
---

# Make 2D drawings with AI: the tests

Every drawing below was compared with its 3D model on a computer. None was made into a part and measured. "Run here" means run for this
wiki on 2026-12-23, and can be [run again](../../../skills/cad-drawings-and-checks/SKILL.md#checks). The words in bold are explained
[here](../README.md#how-to-read-a-page).

## Drawings and cut files

| Drawing | Tool | Result | What a person did |
|---|---|---|---|
| Test plate, 120 × 80 × 6 mm, four holes (run here) | an agent's script with `cad` | **Checked.** All sizes right. In the first run the lines of the "100" stood on the holes' edges, not on their centres | looked at the picture |
| Aluminium base plate, 430 × 432 mm, ten holes (private build, 2026-11) | the same | **Checked.** The first try joined the wrong pair of holes and printed a true but useless number | compared each size with the model |
| Printed camera holder, 34 × 69 × 37 mm (private build, 2026-11) | the same | **Checked.** All sizes right; a sloped face looks shorter than it is, as in any straight view | the same |
| Two laser files (private build, 2026-12) | FreeCAD by script | **Checked.** The same byte for byte on FreeCAD 1.1 and 26.3 | nothing |

`cad`'s check of a cut file refused a slot of 0.1 mm, as it must (run here).

## Reading drawings

Only the abstracts were read.

| Test | Task | Result |
|---|---|---|
| Parametric CAD Bench v3 [1] | rebuild 40 parts from their drawings, in FreeCAD | the best system got 84.66 % of the points |
| CADAgentBench [2] | the same kind of work with real industrial parts | "dense drawings remain hard", even with a 3D view |
| MechVQA [3] | 21,000 questions about 3,300 drawings | general models are "brittle": they miss small signs and mix up views |
| AutoMind-DCAD [4] | 290 questions about sizes in real drawings | 82.1 % for a trained model that read the DXF, 79.0 % for one that read the DXF as plain text, 67.2 % for a general model |
| Notes to features [5] | link each note of a drawing to the 3D feature it means, on 20 real pairs | 83.67 % of its links were right, and it found 90.46 % of them |

## What they agree on

1. **Sizes must come from a model,** never from the AI's picture of the part.
2. **The number can be right and the drawing wrong.** Look at where each line starts and ends.
3. **A file beats a picture.** An AI that can read the DXF or the STEP does not have to guess.
4. **A person signs a tolerance.** No tool here knows which fit your part needs.

## Sources

1. [Parametric CAD Bench v3, abstract](https://arxiv.org/abs/2611.02659), accessed 2026-12-23
2. [CADAgentBench, abstract](https://arxiv.org/abs/2612.06015), accessed 2026-12-23
3. [MechVQA, abstract](https://arxiv.org/abs/2605.30794), accessed 2026-12-23
4. [AutoMind-DCAD, abstract](https://arxiv.org/abs/2612.16158), accessed 2026-12-23
5. [Mapping drawing notes to 3D CAD features, abstract](https://arxiv.org/abs/2602.18296), accessed 2026-12-23
