# Build with AI

How to do each job of building a robot with an AI agent. Three short pages a job: every way compared and which is better for whom,
the steps with the faults to look for, and what was really built and measured.

<!-- index:start -->
| Job | Best answer today | How to do it, and what was tried | Ways | Tools | Evidence | Verified |
|---|---|---|---|---|---|---|
| [2D Drawing](2d-drawing/README.md) | Never let an AI draw sizes from its head. For a part, let an agent write a script that draws from the 3D model; for a laser, export the flat shape from the same model; for a diagram, let it write text such as Mermaid or a draw.io file. Then look at the result. | [steps](2d-drawing/steps.md), [tests](2d-drawing/tests.md) | 8 | 13 | built | 2026-12-23 |
| [3D CAD](3d-cad/README.md) | An AI agent that writes the part as a script from sizes you measured, in FreeCAD for a whole robot or in build123d or OpenSCAD for a single part, and a small test print before the real one. Mesh generators are for looks only. | [steps](3d-cad/steps.md), [tests](3d-cad/tests.md) | 8 | 18 | researched | 2026-12-23 |
| [PCB Design](pcb-design/README.md) | An AI agent working in KiCad, from a brief with numbers in it, with a person approving the placement and someone else checking the result. EasyEDA Pro is the shorter road to an assembled board. | [steps](pcb-design/steps.md), [tests](pcb-design/tests.md) | 8 | 31 | researched | 2026-12-23 |
| [Simulation](simulation/README.md) | An agent that writes the simulation as a script from the numbers in your CAD or schematic, with the limits written down before the run, a sum by hand beside it, and a second agent that tests it. Then build it and measure. | [steps](simulation/steps.md), [tests](simulation/tests.md) | 8 | 14 | built | 2026-12-23 |
<!-- index:end -->

**The tools for these jobs** and for others, such as ROS 2, robot learning and films, are in one list: the [AI toolbox](ai-toolbox/README.md).

**Next:** firmware. Until that page is written, start with [Choose an MCU and firmware stack](../guides/choose-an-mcu-and-firmware-stack.md)
and the [tools for firmware and debugging](ai-toolbox/README.md#firmware-and-debugging).
For the AI companies' own plugins for hardware, see [Choose AI tools for robot hardware](../guides/choose-ai-tools-for-robot-hardware.md).

## How to read a page

| Page of a job | Answers |
|---|---|
| Short answer | which way is better, and for whom: every way compared, the tools, and when the answer changes |
| Steps | how to do it, what stays your job, and the faults to look for |
| Tests | what was really built, measured or claimed |

Four words say how far a result was proved:

| Word | Means |
|---|---|
| **Measured** | somebody built it and measured it |
| **Made** | it was built, and it worked |
| **Checked** | it passed the software's own checks only |
| **Claimed** | only the maker says so |

## What holds for every job

The tests behind these are on each job's page of tests. The strongest are on [circuit boards](pcb-design/tests.md) and
[simulation](simulation/tests.md).

1. **Let the agent work in the real tool,** so that it uses real parts, rules and checks, and you keep files you can edit.
2. **Write the brief in numbers.** An agent can check "at most 500 mA". It cannot check "low power".
3. **Read back what was saved, and measure it.** A tool can report success and leave the design wrong.
4. **Whoever made it does not check it.** Use another person, or a second agent that starts without the first one's
   conversation. In one study this raised right answers from 78.8 to 88.8 % ([test](simulation/tests.md#benchmarks)).
5. **Passing the software's checks is where checking starts.** They ask if a design is legal, not if it works.
6. **The agent may not relax a limit to pass.**
7. **Only a measurement on the real thing ends the doubt.**

## Rules for these pages

- Templates: [the ways](../../templates/ai-design.md), [the steps](../../templates/ai-steps.md), [the tests](../../templates/ai-tests.md).
  A page is read in a few minutes, with at most 24 sources in its list; links in the tables source their rows.
- What the AI toolbox says about a tool does not stand here again: a page names the tool, says what matters for its job, and links to its row.
- These tools change every month, so the lint asks for a new check after 90 days.
- A maker's result is marked as the maker's. A test by a company that sells the tool, or the boards, says so.
