---
type: ai-tests
name: "Model parts in 3D with AI: the tests"
summary: What 3D parts made with AI have really shown by December 2026 - a printed hook, a desktop device, a lamp and three robots kept as scripts, with the help a person gave - and the scores of AI agents in six benchmarks.
tags: [ai-agents, freecad, benchmark, 3d-printed]
keywords: [cad, 3d-model, cad-bench, cadagentbench, text2cad, benchcad, p3d-bench, cadtests, openscad, build123d]
job: 3d-model
evidence: researched
last_verified: 2026-12-23
---

# Model parts in 3D with AI: the tests

Two things were made, a hook and a small batch of a device; the others passed only checks on a computer. The words in bold are explained
[here](../README.md#how-to-read-a-page).

## Parts made with AI

| Part | AI and tools | Result | What a person did |
|---|---|---|---|
| Hook for a shelf, printed in PETG [7] | Claude Code, OpenSCAD | **Made.** From photos it failed and was thrown away. From measured sizes it was right, but its screw holes were too tight, twice | measured with a caliper, judged the pictures, drilled the holes out |
| Desktop device: case, board and firmware [8] | OpenAI's model | **Made** (maker), in a small batch. It took several rounds, because production limits, tolerances and assembly were not reliably respected | two people worked on it for under a week |
| Gyroid lamp, 90 mm [9] | Claude Code, build123d | **Checked.** The first version was a surface; the agent read the error and gave it a 1.5 mm wall | asked for it |
| Three robots as FreeCAD scripts (private build, 2026-12) | Claude Code | **Checked.** Over 200 checks pass, on two FreeCAD versions, with the same numbers | set the sizes and limits |

## Benchmarks

Only the abstracts were read.

| Test | Task | Result |
|---|---|---|
| Parametric CAD Bench v3 [1] | 100 tasks in FreeCAD: make a part, change it, rebuild it from a drawing | the best of 13 systems, Claude Code with Claude Opus 5.5, got 61.03 % of the points |
| CADAgentBench [2] | 200 tasks: rebuild real parts, and design parts that carry a load | the best of 11 agents got 75.0 % |
| Text2CAD-Bench [3] | 600 parts in three levels | general models failed to give a valid part in 4 to 20 % of the basic tasks, and all systems in 35 to 89 % of the advanced ones |
| BenchCAD [4] | 106 families of industrial parts | the outside is often right; fine structure is missing |
| P3D-Bench [5] | single parts and assemblies | assemblies are much harder: the parts do not come together |
| CADTests [6] | tests written for each request | a simple method that was guided by the tests beat the text-to-CAD methods of the day |

## What they agree on

1. **The shape is easy, the details are not.** Fillets, shells, lofts and sweeps fail or are swapped for plain extrusions [3][4].
2. **A valid part is not the right part.** Compare its sizes with your list, not only its picture.
3. **Checks help, and agents learn to please them.** In one test, designs passed the agent's own checks and then failed the judge's hidden
   ones [2]. Keep a few checks that the agent does not see.
4. **The printer has the last word.** Holes came out 0.2 mm too small, and a hole printed on its side needed still more room [7].

## Sources

1. [Parametric CAD Bench v3, abstract](https://arxiv.org/abs/2611.02659), accessed 2026-12-23
2. [CADAgentBench, abstract](https://arxiv.org/abs/2612.06015), accessed 2026-12-23
3. [Text2CAD-Bench, abstract](https://arxiv.org/abs/2605.18430), accessed 2026-12-23
4. [BenchCAD, abstract](https://arxiv.org/abs/2605.10865), accessed 2026-12-23
5. [P3D-Bench, abstract](https://arxiv.org/abs/2606.11152), accessed 2026-12-23
6. [Text-to-CAD Evaluation with CADTests, abstract](https://arxiv.org/abs/2605.07807), accessed 2026-12-23
7. [Classmethod: a printed hook with Claude Code and OpenSCAD](https://dev.classmethod.jp/en/articles/summer-project-2026-claude-code-openscad-3dprint/), August 2026, accessed 2026-12-23
8. [OpenAI: Accelerating engineering for the physical world](https://openai.com/index/accelerating-engineering-for-the-physical-world/), 2026-11-03, accessed 2026-12-23
9. [Vibehackers: from prompt to plastic](https://vibehackers.io/blog/vibe-3d-printing), accessed 2026-12-23
