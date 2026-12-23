---
type: guide
name: Choose an AI PCB design workflow
summary: How to let an AI agent help design a robot's circuit board - which benchmarks say what it can do, how the tool families compare (an MCP server on KiCad, workflow skills, a board language with a proved checker, autorouters, hosted tools), and the gates that catch what it gets wrong.
tags: [pcb, kicad, ai-agent, mcp, copperpour, konnect, kicad-mcp-server, kicad-happy, kipi, openpe, power-integrity, thermal, freerouting, pcbl, drc, erc, netlist, current-density, autorouter, claude-code, codex]
question: How should an AI agent help design my robot's PCB, and which tools and checks does it need?
options: [copperpour, kicad-mcp-server, kicad-pcb-workflow, pcbl, freerouting, hosted-tools]
recommendation: "KiCad with an MCP server and written gates, a person approving the placement before routing, the power and sensitive tracks planned first, and a reviewer that did not draw the board; an autorouter only for the remaining signals; a board language such as PCBL for experiments on small two-layer boards, not yet for a robot's main controller."
evidence: researched
last_verified: 2026-12-23
sources:
  - {url: "https://neurips.cc/virtual/2026/poster/139034", title: "PCBInnoBench (NeurIPS 2026), abstract", accessed: 2026-12-23}
  - {url: "https://neurips.cc/virtual/2026/161602", title: "PCB Gym: Benchmarking Agentic PCB Layout (NeurIPS 2026 workshop), abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2603.18102", title: "HWE-Bench: Can Language Models Perform Board-level Schematic Designs?, abstract", accessed: 2026-12-23}
  - {url: "https://techdrawai.com/blog/ai-pcb-design", title: "TechDraw AI: three AI models on one KiCad board", accessed: 2026-12-23}
  - {url: "https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code", title: "JLCPCB blog: KiCad MCP with Claude Code", accessed: 2026-12-23}
  - {url: "https://github.com/hminhphi/kicad-pcb-workflow", title: "kicad-pcb-workflow at 7d457cc: README, skills, lessons, case study and current_check.py", accessed: 2026-12-23}
  - {url: "https://github.com/dberget/pcbl", title: "PCBL at 5425a3d: README, LANGUAGE, PROOFS, INTENT and conformance docs", accessed: 2026-12-23}
  - {url: "https://github.com/anthropics/rattle", title: "Rattle README", accessed: 2026-12-23}
  - {url: "https://github.com/Copperpour/Copperpour", title: "Copperpour README (0.21.1) and issues 1747 and 1754", accessed: 2026-12-23}
  - {url: "https://github.com/mixelpixx/KiCAD-MCP-Server", title: "KiCAD-MCP-Server README", accessed: 2026-12-23}
  - {url: "https://github.com/aklofas/kicad-happy", title: "kicad-happy README (3.0.3)", accessed: 2026-12-23}
  - {url: "https://github.com/drewsum/KiPI", title: "KiPI README (1.0.3)", accessed: 2026-12-23}
  - {url: "https://github.com/freerouting/freerouting/releases", title: "Freerouting release notes, 2.5.0 and 2.6.0", accessed: 2026-12-23}
  - {url: "https://github.com/haohao-0725/PCB_Layout_with_AGENT_in_KiCAD", title: "kicad-clean-pcb README", accessed: 2026-12-23}
  - {url: "https://github.com/HeyPCB/heypcb-mcp", title: "HeyPCB MCP server README (0.4.0)", accessed: 2026-12-23}
  - {url: "https://github.com/Open-Power-Electronics/OpenPE", title: "OpenPE at 90c4539: README, 0.3.0 release notes and documents on layout, heat, EMC, simulation and file format", accessed: 2026-12-23}
---

# Choose an AI PCB design workflow

How far can an AI agent take a robot's circuit board, and what has to stand around it? For builders
who want an agent such as Claude Code or Codex to help with a motor driver, sensor or controller
board. Nothing on this page was run for it: it rests on the tools' own files and reports, and on
two lessons from a private build, marked as such.

For CAD, simulation and starting the robot, see
[Choose AI tools for robot hardware](choose-ai-tools-for-robot-hardware.md).

## Short answer

- **Let the agent work inside KiCad through an MCP server.** It then uses the library's footprints
  and can run KiCad's own checks. In one small test this passed 4 of 4 times [4].
- **Spend your effort on the gates, not on a cleverer generator.** On hard tasks the best agent
  passes about one in five [1]. The [gates below](#the-gates) catch most of what this page lists.
- **A clean DRC is where checking starts.** DRC does not know what the board is for.
- **Plan the power, sense and bus tracks first,** lock them, and give an autorouter only the rest.
- **Whoever drew the board does not review it.** Use another person, another model, or both.
- **Board languages with a proved checker are promising and young.** [PCBL](#pcbl-a-board-language-with-a-proved-checker)
  is worth reading for its ideas; it cannot yet describe a typical wireless robot controller.

## How good are agents today?

| Test | Task | Result | Read it with care because |
|---|---|---|---|
| PCBInnoBench [1] | 372 expert tasks that change real KiCad projects | best agent 22.0 % with an expert's steps given, 7.3 % without | only the abstract was read |
| PCB Gym [2] | placement and routing, 2 to 12 layers | 32.1 % of attempts routed fully and passed DRC; power rails were often routed like signals | only the abstract was read |
| HWE-Bench [3] | 300 schematics from requirements and datasheets | best model 8.15 % | March 2026, so older models |
| TechDraw AI [4] | a 9-part LED blinker, two layers | Claude Opus 5.5 with a KiCad MCP server 4 of 4, in a plain chat 3 of 4; GPT-6.3 Astra 0 of 4; Gemini 4 Neon 0 of 8 | tiny board, few runs; only Claude was given the MCP server; nothing was built |
| JLCPCB [5] | a 5 A buck converter, 63 × 33 mm | clean ERC and DRC after fixes | one board, not built; the author sells boards |

Three things follow:

- **Guidance matters.** The best agent did three times better when given the steps [1]. A written
  workflow is that guidance.
- **Power copper is a weak spot** [2], and a robot's board carries motor current.
- **No report was found** of an agent-designed robot controller that was built and measured.

## What decides it

- **Layers and speed.** The workflows here were shown on two-layer, low-speed boards. For USB,
  cameras or a four-layer stack, a person must own the stack-up, impedance and return paths.
- **Current.** Where a battery or motors are fed, check the current through the real copper, not only
  track widths.
- **Radio.** An antenna needs an area with no copper on any layer. The tool must be able to hold it.
- **Whether the board already exists.** A board with custom rules and a stack-up should stay in its
  editor. Hosted tools and languages suit a new, small one.
- **What the agent may write.** Prefer one tool that edits the board, and a copy before each step.

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| KiCad with [Copperpour](https://github.com/Copperpour/Copperpour) [9] | free, AGPL-3.0 | open fork of Konnect, which closed its source in October 2026; live edits through KiCad 10's own API with undo; also edits schematics; one program to install | beta; KiCad 10 only; see the trap below | you work in KiCad 10 |
| KiCad with [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) [10] | free, MIT | wide tool set; the server in the 4 of 4 test [4] | mainly through KiCad's older Python interface, which it is moving away from; live editing is experimental | you follow kicad-pcb-workflow |
| [kicad-pcb-workflow](https://github.com/hminhphi/kicad-pcb-workflow) [6] | free, MIT | eight skills and about 40 scripts from spec to Gerbers; gates at each stage; 72 recorded mistakes | tested on one two-layer board; its scripts edit KiCad's files directly | a two-layer servo or motor board; or as a checklist |
| [PCBL](https://github.com/dberget/pcbl) [7] | free, Apache-2.0 | the board is text; rules the layout cannot change; a proved checker | days old; no board made yet; x86-64 Linux only; limits below | small two-layer experiments |
| [Freerouting](https://github.com/freerouting/freerouting) [13] | free, GPL-3.0 | open autorouter with an MCP server; its notes report 91.4 % clean boards for a 2.6.0 candidate, on 1,028 boards | maker's own figures; does not plan power | signals left over after the planned tracks |
| Hosted tools (Flux, Quilter, DeepPCB, HeyPCB and others) | mostly paid, some free tiers | nothing to install; some place and route for you | your design leaves your computer; check how zones, rules and stack-up come back to KiCad | a small new board with nothing private in it |

Helpers that check rather than draw:

| Tool | What it adds |
|---|---|
| [kicad-happy](https://github.com/aklofas/kicad-happy) (MIT) [11] | a review by script: rail voltages from the feedback dividers, filters simulated in SPICE, crystal capacitors, EMC risks |
| [KiPI](https://github.com/drewsum/KiPI) (GPL-3.0) [12] | voltage drop and current density on every copper layer, supply impedance with its capacitors, switcher noise; KiCad 9 and 10 |
| [OpenPE](https://github.com/Open-Power-Electronics/OpenPE) (Apache-2.0) [16] | an open desktop app that opens KiCad 10 projects, with an agent beside you: steady voltage drop and current density for one source and up to 16 loads, board heat on two and four layers, risky layout spots for EMC, circuit simulation. A pre-release, one month old |
| `current_check.py` in kicad-pcb-workflow [6] | current per mm of width, voltage drop and loss, with a picture for each net. **Two-layer boards only:** it reads the outer layers and does not warn when a board has more |
| HeyPCB's local tools (MIT) [15] | checks a saved KiCad project against requirements written apart from the design, with no account or upload |

## The gates

Each one caught, or would have caught, a fault that is on record.

| Stage | Gate | The fault behind it |
|---|---|---|
| Before the schematic | read the reference design against each datasheet | four faults in a common buck module: a pin tied to the wrong net, a regulator and capacitors rated below the input [5] |
| Schematic | ERC at 0, warnings read | a ground pin left open: ERC reported it, the DRC error count was 0 [4] |
| Schematic | compare KiCad's exported netlist with the intended one, pin by pin | two nets joined by mistake; ERC did not stop it [5] |
| Placement | overlap and outline check, then a **1:1 paper print with the real parts on it**, before any track | a blocked USB port, a fuse holder with the wrong pitch, a duplicated terminal [14] |
| Placement | a person approves both sides | a buck 50 mm from the battery, fed by 101 mm of 0.2 mm track; DRC was clean [6] |
| After each write by a tool | compare the placed footprints with the library | an antenna keep-out and solid pad joints were lost without a message; DRC flagged two of four footprints (private build, 2026-11) |
| Routing | DRC with zones refilled, **warnings too** | dangling and doubled vias left by a router [6] |
| Routing | length and via count of every net | a 43.5 mm detour with 4 vias for a short link [6]; a 76.6 mm fan-out that passed DRC (private build, 2026-11) |
| Routing | schematic parity | a schematic and a board that disagreed on the ground pin [4] |
| Power | current through the copper at the worst case | a battery pour narrowed to 1.8 mm; thermal spokes on a 30 A pad [6] |
| Before the order | review from the saved files by someone else | faults the author and DRC both passed |
| After the order | measure the first board | nothing replaces it |

**Two solvers are better than one.** Voltage drop is computed, never measured, so run a supply net through two
separate tools, such as KiPI and OpenPE, and look into any difference. OpenPE leaves out decoupling and AC
impedance, which KiPI covers. Its heat model gives the board's temperature, not the chip's, and has no airflow,
radiation or heatsinks. It also writes KiCad's files, so if another tool edits your board, open only a copy in it [16].

**Trap in Copperpour 0.21.1:** with KiCad closed, moving a footprint leaves its keep-out behind and
reports success. The fix was merged on 2026-12-22, after that release [9].

## A routing order that worked

From the kicad-pcb-workflow case study, a 95 × 60 mm two-layer controller with an ESP32-S3 module,
12 servo outputs and two 15 A rails [6]:

1. Put the regulator beside the battery input, and order the connectors as the controller's pins come,
   so buses do not cross.
2. Pour the power copper. On two layers keep a wide supply pour on one layer, or it cuts the board in two.
   Join high-current pads solid, without thermal spokes.
3. Draw the current-sense pairs, supplies and buses by plan, and lock them.
4. Put temporary keep-outs over the pours, run the autorouter for the rest, then remove them.
5. Finish what is open, join the ground into one piece, and check the current.

The new layout took vias from 102 to 80 and the battery link from 101 mm at 0.2 mm to 27 mm at
1.0 mm. Both versions passed DRC, which is why the owner's review mattered.

**What Freerouting 2.5.0 did without that plan** [6]: 217 tracks and vias through the power pours,
tracks narrowed to 0.10 to 0.15 mm at fine-pitch pins, and 31 to 38 connections left open. With the
planned tracks locked, 13 to 15 were left. More passes did not help. Version 2.6.0 is newer and may do better.

**Two habits for the agent's scripts** [6]: delete a script's old output before it runs, because
one pipeline applied a stale file after a crash; and read the DRC report even when `kicad-cli` ends
with an error code, because it still writes one.

## PCBL: a board language with a proved checker

PCBL describes the parts, nets, rules and layout as text. The compiler places and routes, and a
separate checker, written in Rattle, accepts or refuses the result [7].

| Proved | Tested only | Not checked |
|---|---|---|
| clearance, track width, drill and ring | voltage ranges, logic levels, ratings | signal speed, start-up, short circuits |
| each pin on one net, or unused with a reason | current and heat at the worst case | current through vias |
| each net connected, and to no other | custom rules, spacing of parts and holes | whether the circuit does its job |

The proof covers a list of numbers. Reading the text and writing the KiCad file are tested, not
proved. Rattle's own README calls it a preview for research, neither maintained nor audited [8].

**What rules it out for many robot boards today** [7]: a keep-out does not stop a pour, so an
antenna area cannot be kept clear of ground; one pour per layer; rectangular boards; no differential
pairs or controlled impedance; and voltage limits that must be added by hand to KiCad's parts.

**Ideas to use with any tool:**

- **Keep the rules where the layout cannot change them.** Write the parts, nets, rail currents,
  capacitor distances and no-copper areas in one file. The agent that draws may not edit it.
- **Give every unused pin a written reason.**
- **Test your own checks exactly at the limit and just past it.** PCBL's 251 test boards do this
  for the copper limits, 1 nm beyond.
- **Judge each net at its worst case,** with the tolerances of what drives it and what listens.

## When the answer changes

- **A simple two-layer board:** kicad-pcb-workflow as it is, with its own MCP server.
- **Four layers:** its current check no longer applies; use KiPI or another solver that reads the planes.
- **RF, high-speed, mains or battery charging:** a qualified person designs it; the agent helps to check.
- **No KiCad project yet, and nothing private:** a hosted tool may be quicker. Read its terms first.
- **PCBL gains partial pours and copper keep-outs,** and someone measures a board made with it: look again.

## Sources

1. [PCBInnoBench (NeurIPS 2026), abstract](https://neurips.cc/virtual/2026/poster/139034), accessed 2026-12-23
2. [PCB Gym: Benchmarking Agentic PCB Layout (NeurIPS 2026 workshop), abstract](https://neurips.cc/virtual/2026/161602), accessed 2026-12-23
3. [HWE-Bench: Can Language Models Perform Board-level Schematic Designs?, abstract](https://arxiv.org/abs/2603.18102), accessed 2026-12-23
4. [TechDraw AI: three AI models on one KiCad board](https://techdrawai.com/blog/ai-pcb-design), 2026-12-15, accessed 2026-12-23
5. [JLCPCB blog: KiCad MCP with Claude Code](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code), updated 2026-12-18, accessed 2026-12-23
6. [kicad-pcb-workflow at 7d457cc](https://github.com/hminhphi/kicad-pcb-workflow): README, skills, lessons, case study and `current_check.py`, accessed 2026-12-23. Its currents are computed
7. [PCBL at 5425a3d](https://github.com/dberget/pcbl): README, LANGUAGE, PROOFS, INTENT and conformance docs, accessed 2026-12-23
8. [Rattle README](https://github.com/anthropics/rattle), accessed 2026-12-23
9. [Copperpour README (0.21.1)](https://github.com/Copperpour/Copperpour) and its [issue 1754](https://github.com/Copperpour/Copperpour/issues/1754), accessed 2026-12-23
10. [KiCAD-MCP-Server README](https://github.com/mixelpixx/KiCAD-MCP-Server), accessed 2026-12-23
11. [kicad-happy README (3.0.3)](https://github.com/aklofas/kicad-happy), accessed 2026-12-23
12. [KiPI README (1.0.3)](https://github.com/drewsum/KiPI), accessed 2026-12-23
13. [Freerouting release notes](https://github.com/freerouting/freerouting/releases), 2.5.0 and 2.6.0, accessed 2026-12-23
14. [kicad-clean-pcb README](https://github.com/haohao-0725/PCB_Layout_with_AGENT_in_KiCAD), accessed 2026-12-23
15. [HeyPCB MCP server README (0.4.0)](https://github.com/HeyPCB/heypcb-mcp), accessed 2026-12-23
16. [OpenPE at 90c4539](https://github.com/Open-Power-Electronics/OpenPE): README, 0.3.0 release notes, and in part its documents on layout, heat, EMC, simulation and file format, accessed 2026-12-23
