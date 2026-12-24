---
type: ai-steps
name: "Make 2D drawings with AI: the steps"
summary: How to make a part drawing, a cut file for a laser and a diagram with an AI agent, step by step, with what the AI does, what stays your job, when to go on, and the faults to look for before a sheet leaves your hands.
tags: [ai-agents, freecad]
keywords: [drawing, 2d, dimension, tolerance, dxf, laser-cutting, sheet-metal, bend, layers, pdf, step-file, diagram]
job: 2d-drawing
evidence: built
last_verified: 2026-12-23
---

# Make 2D drawings with AI: the steps

One list for each of the three jobs, then the faults to look for in all of them. Which tool to take is on [the page before](README.md).
Read on 2026-12-23. "Run here" means run for this wiki on that day; others come from a private build and say so.

## A part drawing

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Purpose | asks who will make it, and how | say which sizes matter: fits, hole patterns, outside sizes | each important size is named |
| 2. Draw | writes the script, taking every point from the model | choose sheet and scale | the script runs, and its own checks on holes and thickness pass |
| 3. Look | turns the PDF into a picture and reads it | follow every dimension line to both of its ends | each number measures what its label says |
| 4. Tolerances | lists the sizes that have none | add them where parts fit together | nothing is invented |
| 5. Send | packs PDF and STEP, with the revision in both names | check that both come from the same model | the workshop asks no questions, or you add the answer to the script |

The commands are in the skill [cad-drawings-and-checks](../../../skills/cad-drawings-and-checks/SKILL.md).

## A cut file

1. Export the flat outline from the model, at 1:1 in millimetres.
2. Put outside cuts, inside cuts and bend lines on separate layers, and name them. MABEL's cut list says which to cut and which not [1].
3. Check it with a program: every outline closed, the outside size, the number of holes, nothing narrower than the cut.
4. Write **the material and the thickness** in the file name and in the order.
5. For bends, send the folded STEP too, and ask the shop to confirm the bend allowance.

## A diagram

1. Say who reads it and the one thing they should learn. One diagram, one question.
2. Let the agent write it as text. Keep the text beside the page it explains.
3. Look at the picture at its real size. Shorten labels before you make the letters smaller.
4. Compare every box and arrow with the real files: names, pins, topics.

## Faults to look for

| Look for | What happened |
|---|---|
| a dimension between the wrong points | a true 278.2 mm between two holes nobody asked about (private build); lines one radius beside the centres (run here) |
| a missing thickness | [one plate, three numbers](README.md#pdf-dxf-or-step) [1] |
| a sloped face | drawn shorter than it is; add a note or a view along the slope |
| text on the frame, cut titles | seen in two of the drawings in [the tests](tests.md); nothing warns you |
| an invented tolerance | ask where each one comes from |
| a drawing older than the part | print the revision, and draw again after every change |

## Sources

1. [MABEL: sheet-metal files and cut list, commit bc27966](https://github.com/robotmabel/open_mabel/tree/bc27966/hardware/sheet_metal), 2026-12-18, accessed 2026-12-23
