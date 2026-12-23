# Design with AI

How to do each job of building a robot with an AI agent. One page a job: every way to do it, what each way has
really shown, which is better for whom, the steps to follow, and the faults to look for.

## Pages

<!-- index:start -->
| Job | Best answer today | Ways | Tools | Evidence | Verified |
|---|---|---|---|---|---|
| [Make a circuit board with AI](circuit-boards.md) | An AI agent working in KiCad, from a brief with numbers in it, with a person approving the placement and someone else checking the result. EasyEDA Pro is the shorter road to an assembled board. | 8 | 31 | researched | 2026-12-23 |
| [Model parts in 3D with AI](3d-models.md) | An AI agent that writes the part as a script from sizes you measured, in FreeCAD for a whole robot or in build123d or OpenSCAD for a single part, and a small test print before the real one. Mesh generators are for looks only. | 8 | 18 | researched | 2026-12-23 |
<!-- index:end -->

**Next, in this order.** Until a page is written, start here:

| Job | Read now |
|---|---|
| 2D drawings: part drawings, laser-cut files and diagrams | the skill for [diagrams and figures](../../skills/diagram-figures/SKILL.md) |
| Simulation | [Choose a robot simulator](../guides/choose-a-simulator.md) and the skill for [MuJoCo](../../skills/sim-mujoco/SKILL.md) |

## How to read a page

Every page answers the same questions in the same order: the short answer, every way compared, which is better for
you, the tools, what tests show, step by step, faults to look for, and when the answer changes.

Four words say how far a result was proved:

| Word | Means |
|---|---|
| **Measured** | somebody built it and measured it |
| **Made** | it was built, and it worked |
| **Checked** | it passed the software's own checks only |
| **Claimed** | only the maker says so |

## What holds for every job

The tests behind these are on the pages for [circuit boards](circuit-boards.md#what-tests-show) and
[3D models](3d-models.md#what-tests-show).

1. **Let the agent work in the real tool,** so that it uses real parts, rules and checks, and you keep files you can edit.
2. **Write the brief in numbers.** An agent can check "at most 500 mA". It cannot check "low power".
3. **Read back what was saved, and measure it.** A tool can report success and leave the design wrong.
4. **Whoever made it does not check it.** Use another person, or a second agent that starts without the first one's
   conversation.
5. **Passing the software's checks is where checking starts.** They ask if a design is legal, not if it works.
6. **The agent may not relax a limit to pass.**
7. **Only a measurement on the real thing ends the doubt.**

## Rules for these pages

- Template: [templates/ai-design.md](../../templates/ai-design.md). A page is at most 320 lines, with 24 sources in its
  header; links in the tables source their rows.
- These tools change every month, so the lint asks for a new check after 90 days.
- A maker's result is marked as the maker's. A test by a company that sells the tool, or the boards, says so.
