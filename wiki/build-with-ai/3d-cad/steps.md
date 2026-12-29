---
type: ai-steps
name: "Model parts in 3D with AI: the steps"
summary: How to get from a caliper to a part that fits with an AI agent, in seven steps, with what the AI does, what stays your job, when to go on, the rules to give the agent and the faults to look for.
tags: [ai-agents, freecad, 3d-printed]
keywords: [cad, 3d-model, caliper, measure, tolerance, test-print, 3d-printing, clearance, overlap, parametric]
job: 3d-model
evidence: researched
last_verified: 2026-12-23
---

# Model parts in 3D with AI: the steps

From a caliper to a part that fits. Which tool to take is on [the page before](README.md). Read on 2026-12-23.

## Seven steps

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Measure | asks for what is missing | measure every mating size with a caliper; say what the part does, what it touches, and how it will be made | each size is a number |
| 2. One file of sizes | gives every size a name in one place | read the list | no size is typed twice |
| 3. One part at a time | writes it, builds it, measures it back | look at pictures from several sides | it is one closed solid with the right outside sizes |
| 4. Together | places the parts and tests every pair for overlap and contact | ask how each part goes in, and with which tool | nothing overlaps, each part touches what holds it, and a screwdriver reaches each screw |
| 5. For the printer or the laser | checks walls, overhangs and the bed | choose the direction it is printed in | no wall is thinner than your printer can make |
| 6. A test piece | cuts out only the pocket or the hole, in the same direction | try the real part in it | it fits |
| 7. Print, measure, correct | puts the difference back into the file of sizes | measure the print | the next one fits without a drill |

**A bought board or motor in it?** Its maker often has the STEP file: [CAD files of components](../../components/cad/README.md), with the holes of many boards as
numbers. It saves the drawing, not step 1: the file can differ from the part in your hand.

The wiki's skills cover these steps: [FreeCAD by script](../../../skills/cad-freecad-scripting/SKILL.md),
[a whole robot in scripts](../../../skills/cad-freecad-parametric/SKILL.md), [design checks](../../../skills/cad-design-checks/SKILL.md),
[design for printing](../../../skills/cad-design-for-printing/SKILL.md) and
[FreeCAD through its server](../../../skills/cad-freecad-mcp/SKILL.md).

## Rules to give the agent

- Every size comes from the one file. The script is the source; STEP and STL are only its products.
- It measures the file it saved, not what it meant to draw.
- It may not change a limit so that a check passes.
- After any local fix, it runs all the checks again.

## Faults to look for

| Look for | What happened |
|---|---|
| a surface instead of a solid | the first version of [a lamp](tests.md#parts-made-with-ai) had no thickness at all [3] |
| holes that are too small | a 4.8 mm rod did not go into a 4.9 mm hole, only into a 5.0 mm one [2] |
| a shape copied from photos | it looked nothing like the real hook [2] |
| details swapped for simpler ones | sweeps and twists became plain extrusions [1] |
| a check that passes because a part is missing | a part that is not there overlaps nothing, so [test for contact too](../../../skills/cad-design-checks/SKILL.md) (private build) |
| a fix that breaks something else | a wider propeller guard cut into a power lead, and only a check of the whole assembly showed it [4] |
| a script that fails in silence | FreeCAD's console can report success after a script has failed ([traps](../../../skills/cad-freecad-scripting/references/traps.md)) |

## Sources

1. [BenchCAD, abstract](https://arxiv.org/abs/2605.10865), accessed 2026-12-23
2. [Classmethod: a printed hook with Claude Code and OpenSCAD](https://dev.classmethod.jp/en/articles/summer-project-2026-claude-code-openscad-3dprint/), August 2026, accessed 2026-12-23
3. [Vibehackers: from prompt to plastic](https://vibehackers.io/blog/vibe-3d-printing), accessed 2026-12-23
4. [OpenAI community-plugins at a90599f](https://github.com/openai/community-plugins): Physical Engineering 0.5.0-preview.3, with its drone example, accessed 2026-12-23
