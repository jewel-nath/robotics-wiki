---
type: guide
name: Choose AI tools for robot hardware
summary: Which AI agent tools help design, simulate, print and start up a robot - Google DeepMind's robotics plugins, OpenAI's Physical Engineering plugin and Claude 3D Builds - what each really does, what to take from it with any agent, and the checks to run before printing, before power and before the first move.
tags: [ai-agent, agent-skills, cad, 3d-printing, mujoco, sim-to-real, system-identification, so-101, xlerobot, bring-up, safety, antigravity, codex, claude, 3d-builds, step, build123d]
question: Which AI agent tools should I use to design, simulate and start up my robot's hardware, and what must I still check myself?
options: [robotics-antigravity-plugin, openai-physical-engineering, claude-3d-builds, own-skills]
recommendation: "Google DeepMind's robotics plugins first, for MuJoCo work, printed parts and starting a supported arm such as the SO-101; OpenAI's Physical Engineering plugin for its way of tracing a change through CAD, board and simulation; Claude 3D Builds for jigs and quick shapes, with your parametric CAD kept as the master; and with all of them, your own checks before printing, power and motion."
evidence: researched
last_verified: 2026-12-23
sources:
  - {url: "https://github.com/google-deepmind/robotics-antigravity-plugin", title: "robotics-antigravity-plugin 0.2.0 at d4a1de7: README, safety rules, skills and scripts", accessed: 2026-12-23}
  - {url: "https://github.com/openai/community-plugins", title: "OpenAI community-plugins at a90599f: Physical Engineering 0.5.0-preview.3, PCBA Engineering and Autodesk Fusion", accessed: 2026-12-23}
  - {url: "https://openai.com/index/accelerating-engineering-for-the-physical-world/", title: "OpenAI: Accelerating engineering for the physical world (2026-11-03)", accessed: 2026-12-23}
  - {url: "https://claude.com/resources/articles/claude-3d-builds", title: "Anthropic: Claude 3D Builds (2026-12-21)", accessed: 2026-12-23}
  - {url: "https://support.claude.com/en/articles/19151300", title: "Claude Help Center: Get started with Claude 3D Builds", accessed: 2026-12-23}
---

# Choose AI tools for robot hardware

AI companies now publish tools that let an agent design a part, test it in simulation and help start a
real arm. Which are worth a robot builder's time, and what do they leave to you? For the circuit board,
see [Choose an AI PCB design workflow](choose-an-ai-pcb-design-workflow.md).

This page rests on the makers' own files and articles. Nothing was installed or run for it, and every
success story below is the maker's own.

## Short answer

- **Working with MuJoCo, printed parts or an SO-101-class arm:** start with
  [Google DeepMind's robotics plugins](https://github.com/google-deepmind/robotics-antigravity-plugin) [1].
  They were written for Google's Antigravity agent, but each skill is a plain folder with a `SKILL.md`.
- **Several tools and many revisions:** read OpenAI's
  [Physical Engineering plugin](https://github.com/openai/community-plugins/blob/main/plugins/physical-engineering/README.md)
  for how it traces a change [2]. It is a preview.
- **A jig, a bracket or a shape to discuss:** [Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds)
  [4][5]. Keep your parametric CAD as the master.
- **With any of them, keep the checks below.** A simulated pass is a reason to test, not a result.

## What decides it

- **Where the design lives.** A tool that returns only STEP or STL gives a shape without its feature
  history. That suits a one-off part and not a robot that will be revised.
- **Which agent you use.** Two of the three are plugins for one agent. Their written procedures carry
  over; their side panels, rules and installers may not.
- **What may leave your computer.** Claude 3D Builds is hosted. Some of Google's skills send images to the
  Gemini API and need a key.
- **Your system.** The Physical Engineering plugin was tested on macOS with Apple chips. Part of Google's
  simulation test tool needs Linux or macOS.
- **Whether a robot will move.** Then the start-up procedure and the safety rules matter more than the CAD.

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| Google DeepMind's robotics plugins, 0.2.0 [1] | free, Apache-2.0 | 28 skills in five plugins: MuJoCo model checks, fair controller tests, fitting a model to a real arm, printed parts, start-up of SO-101, XLeRobot, I2RT YAM and Franka FR3 Duo; clear safety rules | made for Antigravity; its limits are rules of thumb; arm scripts fit the named arms | you simulate in MuJoCo, print parts or start a supported arm |
| OpenAI's Physical Engineering, 0.5.0-preview.3 [2] | free, Apache-2.0; needs Codex | Python CAD, fit measured on STEP files, KiCad and simulation checks; links each result to its inputs; worked examples that show the failures | preview; tested on macOS; KiCad checks ran on 9.0.2 | parts, board and simulation change together |
| Claude 3D Builds [4][5] | part of the Pro, Max and Ultra plans; beta | a model from a description, photo or sketch; physics scene; stress estimate; print file and steps | hosted; STEP without feature history; stress test takes one part at a time and leaves out joints, tipping and impacts | a jig, a stand, a first shape |
| Your own skills and scripts | your time | fit your parts, limits and tools; you know what each check measures | you must write and test them | the robot will live through many revisions |

## How far do agents get with real hardware?

OpenAI reports a small desktop device whose case, board and firmware were designed by its model without
direct human edits. Two people took under a week, and a contract manufacturer built a small batch in under
a month. It still needed several rounds of review, because the model did not reliably respect production
limits, tolerances and assembly details [3]. No measurements of the device are given.

The plugin's drone example shows a second habit to expect. The agent widened a propeller guard, which
fixed the blade's clearance and made the guard cut into a power lead. Only a check of the whole assembly
showed it [2]. **After a local fix, check everything again.**

## Checks to keep, whichever tool you use

The numbers are the plugins' rules of thumb, not measurements. Set your own from your printer and parts.

**Before printing** [1]

| Check | Rule of thumb |
|---|---|
| Each part is one closed solid, and no two parts overlap at any joint angle | overlap 0 |
| Wall left around a hole | 2.0 mm or more |
| A screwdriver reaches every screw at the moment that screw goes in | a clear cylinder, 8 mm wide and 55 mm long |
| Each part can slide into place, in assembly order, with its plugs and cables | nothing in the path |
| Overhangs in the printing position, without supports | under about 5 % of the surface steeper than 45° |
| A small test print: one servo pocket, one horn, one screw hole | dry-fit before any full print |

**Before the first power** [1]

- Photograph every servo label and the supply's label, and compare the voltages. Look-alike servos with
  different voltages are an easy mistake.
- With a meter: no short between supply and ground, the right voltage, the right polarity.
- Give each servo its bus number one at a time, and centre it before its horn is screwed on.
- First run with the robot held in the air, then a five-minute heat check. The plugin stops at a servo case of
  55 to 60 °C.

**Before and while an arm moves** [1]

- Read the servos with torque off first. **LeRobot's `SO101Follower.connect()` turns torque on at once,** so use
  a read-only connection while someone holds the arm.
- For an arm you do not know, start at 0.5 rad/s or less, and ramp every move.
- **Never cut torque while the arm is raised: it falls.** Park it first, on an error and on Ctrl-C too. If your
  emergency stop cuts servo power, plan how the arm is caught.
- One program owns the motor bus, and it never waits on something slow such as a call to an AI model.
- Do not leave a gripper pressed against a hard stop: the motor overheats.
- A person stands by with a way to cut power.

The wiki's own procedures: [arch-safety](../../skills/arch-safety/SKILL.md) for stopping safely and
[ops-bringup](../../skills/ops-bringup/SKILL.md) for a ROS 2 robot's first start.

## Checks for the simulation

- **Hollow parts close up.** [MuJoCo](../tools/mujoco.md) wraps each collision mesh in one convex shell, so a
  tray, a slot or a gripper becomes solid. Split the mesh, then test that a probe still fits in every
  opening [1].
- **Plant a fault the simulation must catch,** such as two motors swapped [2]. A test that cannot fail proves
  nothing.
- **Compare two controllers on the same random disturbances,** and allow the answer "cannot tell" [1].
- **Fit the model to the real arm** with safe test moves, and hold some runs back to check the fit [1]. The
  method is in [sim-to-real](../../skills/sim-to-real/references/system-identification.md).
- **Two engines that agree are still not a measurement** [2].

## Trace a change

The most useful idea in OpenAI's plugin works with any tools [2]:

1. When a result is made (a mass, a clearance, a simulation, a report), store the names and hashes of the files
   it came from.
2. When a file changes, follow the records forward. A new thickness makes the old mesh doubtful, and the mesh
   makes the old strength report doubtful, even though neither file has changed yet.
3. Run those checks again, or write down why the old result still holds.

A matching hash shows that a file is the same. It does not show that the result was right.

## When the answer changes

- **An [SO-101](../robots/so-101.md) with LeRobot already installed:** the plugin's start-up skill uses LeRobot's
  own calibration and adds a read-only check and a slow first wave.
- **An arm none of them names:** take the safety rules and the order of steps, and write the driver yourself.
- **A part that holds weight or protects a person:** a qualified person reviews it, and you test it physically.
  Anthropic's help page asks for the same [5].
- **Autodesk Fusion or Siemens NX users:** OpenAI's repository has a plugin for each. The Fusion one is a preview
  that keeps its writing functions off until they are qualified [2].
- **Independent tests appear:** none was looked for here, so look before you rely on a maker's claim.

## Sources

1. [robotics-antigravity-plugin 0.2.0 at d4a1de7](https://github.com/google-deepmind/robotics-antigravity-plugin): README, safety rules, skills and scripts, some in part, accessed 2026-12-23
2. [OpenAI community-plugins at a90599f](https://github.com/openai/community-plugins): Physical Engineering 0.5.0-preview.3, with the READMEs of PCBA Engineering and Autodesk Fusion, accessed 2026-12-23
3. [OpenAI: Accelerating engineering for the physical world](https://openai.com/index/accelerating-engineering-for-the-physical-world/), 2026-11-03, accessed 2026-12-23
4. [Anthropic: Claude 3D Builds](https://claude.com/resources/articles/claude-3d-builds), 2026-12-21, accessed 2026-12-23
5. [Claude Help Center: Get started with Claude 3D Builds](https://support.claude.com/en/articles/19151300), accessed 2026-12-23
