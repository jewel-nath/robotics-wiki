---
type: ai-design
name: Make a circuit board with AI
summary: Every way to make a schematic and a circuit board with AI in December 2026 - agents inside KiCad, EasyEDA and Altium, boards written as code, hosted designers, AI layout engines, reviewers and plain chat - compared, and which is better for whom.
tags: [ai-agents, kicad, benchmark]
keywords: [pcb, circuit, schematic, easyeda, altium, mcp, claude-code, codex, copperpour, kicad-mcp-server, kicad-mcp-pro, eda-agent, tscircuit, skidl, atopile, pcbl, flux, quilter, deeppcb, freerouting, kicad-happy, kipi, openpe, drc, erc]
job: circuit-board
answer: An AI agent working in KiCad, from a brief with numbers in it, with a person approving the placement and someone else checking the result. EasyEDA Pro is the shorter road to an assembled board.
ways: 8
tools: 32
evidence: researched
last_verified: 2026-12-23
---

# Make a circuit board with AI

For anyone who wants AI to help with a schematic and a circuit board: a motor driver, a sensor board, a robot's controller. This page
compares the ways. How to do it, up to the order, is in [the steps](steps.md), and what was really built is in [the tests](tests.md).
Everything was read on 2026-12-23. Nothing was installed or run for it, except SKiDL on 2026-12-25.

## Short answer

- **Best for most people: an AI agent working in KiCad.** Claude Code, Codex or another agent draws, places, routes and runs the
  checks, and you keep a normal, open project. It also has the best proof: an audio board with 377 parts that worked without a change
  to its circuit, and [measured as simulated](tests.md#boards-made-with-ai) [5].
- **Shortest road to an assembled board: the same kind of agent in EasyEDA Pro.** It checks the assembler's live stock while it
  draws [8].
- **You have a schematic and want only the layout:** an AI layout engine such as Quilter, after you have placed the connectors
  yourself.
- **Not yet: one sentence in, a finished board out.** On hard tasks the best agents pass between 1 in 20 and 1 in 5 [1][3].
- **Spend your own time on three things:** a brief with numbers in it, the placement, and a check by someone who did not draw the
  board.

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent in a PCB editor** | it works in KiCad, EasyEDA Pro or Altium, by tool calls or by scripts | a normal project you can edit | **Measured:** the 377-part board [5] | you want a board you can keep improving |
| **2. The board as code** | the agent writes a program; a compiler makes the KiCad or factory files | the source, in git | **Made:** a motor controller in tscircuit's showcase (maker) | you program, or need many similar boards |
| **3. A hosted AI designer** | you describe the board on a website and it designs it | what its export gives you | **Claimed** by the makers | a small new board with nothing private in it |
| **4. An AI layout engine** | you bring a finished schematic; it places and routes | your schematic and rules | **Made:** an eight-layer Linux computer (maker) [12] | layout is your slow step |
| **5. AI in the big suites** | features beside Allegro, Altium or Xpedition | your suite's files | **Claimed** by the makers | your company already pays for the suite |
| **6. An AI reviewer** | it reads datasheets and checks a finished design | your design, unchanged | **Made:** it caught faults DRC missed [6] | always, whichever way drew the board |
| **7. Plain chat** | you ask for a circuit and draw it yourself | everything | **Checked:** a 9-part board, 3 of 4 by Claude, 0 of 12 by GPT and Gemini [4] | learning, choosing parts, reading a datasheet |
| **8. Have it made** | a company designs with AI, builds and ships | the files you agree on | not looked into | you have money and no time |

Measured, made, checked and claimed are [the four words of these pages](../README.md#how-to-read-a-page) for how far a result was proved.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A robot's controller or motor board | KiCad with an agent, and [the steps](steps.md) | open files, the most independent checkers, ground copper that refills after an edit |
| A first board, made and assembled cheaply | EasyEDA Pro with an agent | the editor is [free](https://jlcpcb.com/blog/ai-tools-for-pcb-design), and parts, stock and ordering are in one place |
| You work in Altium | an MCP server for the libraries and the schematic; place by hand | in the one full test, every part had to be placed again by hand [9] |
| You are a programmer with many variants | tscircuit (TypeScript) or SKiDL (Python) | a board you can compare and test like code; both are still developed |
| A finished schematic and little time | Quilter or DeepPCB; Freerouting if it must be free | they work around what you place and lock |
| Four layers, USB, a camera or a radio | KiCad with an agent, a person who owns the layer stack, and a power solver | agents often route power like a signal [2], and most boards in the tests have two layers |
| Mains voltage, battery charging, safety | a qualified person | AI may help to check, not to decide |

### KiCad or EasyEDA Pro?

One AI made the same amplifier in both [7]. In KiCad the ground copper stayed as zones that refill after an edit. In EasyEDA Pro it
arrived as 28 fixed shapes, because the board was imported from a file, and it must be made again after each change. The EasyEDA copy
also used about 1.5 times as many tokens. EasyEDA was the easier place to find parts and to order. **So: KiCad for a board that will
change, EasyEDA Pro for a board to order soon.** Licence, files and traps of each: [KiCad](../../software/design/kicad.md), [EasyEDA](../../software/design/easyeda.md).

## The tools

A name leads to its row in the [AI toolbox](../ai-toolbox/README.md#pcb-design), with what it does, its price, licence and last check.
Here stands what matters for a board. Tools that find parts are [there too](../ai-toolbox/README.md#parts-and-datasheets). A program that
is no AI tool has its own link and licence here. The numbers are those of the ways above (way 7, plain chat, needs none), and versions are the newest found on 2026-12-23.

### 1. For an agent in an editor

It works by tool calls or by scripts: [which is better](steps.md#tool-calls-or-scripts) is on the page of the steps.

| Tool | Editor | Know before you start |
|---|---|---|
| [Copperpour](../ai-toolbox/README.md#copperpour) 0.21.1 | KiCad 10 | beta. Changes the board live, with undo. Keep the board open while parts move: [why](steps.md#faults-to-look-for). [Set-up](../../../mcp/copperpour.md) |
| [KiCAD MCP Server](../ai-toolbox/README.md#kicad-mcp-server) 2.10.0 | KiCad | the widest feature set. Claude passed 4 of 4 with it in the test of way 7 [4]. It can write from the start [10], mostly through KiCad's older Python interface |
| [KiCad MCP Pro](../ai-toolbox/README.md#kicad-mcp-pro) 4.35 | KiCad | read-only until you choose a profile that writes. Used in the converter test [10] |
| [kicad-pcb-workflow](../ai-toolbox/README.md#kicad-pcb-workflow) | KiCad | two layers only; its scripts edit KiCad's files directly [13] |
| [Backplane](../ai-toolbox/README.md#backplane) 0.17 | KiCad and FreeCAD, in its own app | keeps history and comments. It saves a KiCad format that stable KiCad 10 [cannot open](https://github.com/BackplaneWorks/Backplane/issues/2411) |
| [EasyEDA API skill](../ai-toolbox/README.md#easyeda-api-skill) 1.1 | EasyEDA Pro | the editor's interface has no autorouter, and parts can lose their data without a warning [8] |
| [EasyEDA CLI skill](../ai-toolbox/README.md#easyeda-cli-skill) | EasyEDA Pro, desktop only | by EasyEDA, which now recommends this way for AI ([source](../../software/design/easyeda.md#how-an-agent-works-with-it), 2026-12-25). No test of it was found |
| [easyeda-agent](../ai-toolbox/README.md#easyeda-agent) 1.27 | EasyEDA Pro | its showcase gives the time, the help and the faults of five boards; none was made [11] |
| [eda-agent](../ai-toolbox/README.md#eda-agent) 0.8 | Altium; KiCad and EasyEDA Pro too | experimental: some calls can crash Altium's script engine [9] |

### 2. For the board as code

| Tool | You write | State |
|---|---|---|
| [tscircuit](https://github.com/tscircuit/tscircuit) (MIT) | TypeScript with React | active. Runs in a browser; gives the schematic, the board, a 3D view and factory files |
| [SKiDL](https://github.com/devbisme/skidl) 3.1.0 (MIT) | Python | active. Gives a netlist and an editable KiCad schematic; the layout is done elsewhere. Run here with three parts: KiCad 10.0.8 opened the schematic and read back the same nets. Name the pins that bring in power yourself, or ERC says that nothing drives them |
| [atopile](https://github.com/atopile/atopile) 0.12 (MIT) | its own language | chooses parts from equations; layout in KiCad. No public commit since 2026-03-11 |
| [circuit-synth](https://github.com/circuit-synth/circuit-synth) 0.12 (MIT) | Python | KiCad projects. No public commit since 2026-03-08 |
| [PCBL](../ai-toolbox/README.md#pcbl) | its own language | days old. Its checker has machine-checked proofs and refuses a bad layout. No antenna area, two layers, rectangular boards, and none made yet [14] |
| [JITX](../ai-toolbox/README.md#jitx) | Python | for high-speed boards. [Free for open designs](https://jlcpcb.com/blog/ai-tools-for-pcb-design) |

### 3. Hosted designers

| Tool | Price | Your files |
|---|---|---|
| [Flux](../ai-toolbox/README.md#flux) | [from $100 a month](https://www.flux.ai/pricing) after a 7-day trial (2026-12-24); you need a plan to edit private projects, export or use the AI | imports KiCad; no way back to KiCad was found |
| [HeyPCB](../ai-toolbox/README.md#heypcb-mcp) | free plan, then [$18, $54 or $180 a month](https://heypcb.ai/pricing) when you pay by the year (2026-12-24) | imports KiCad, Altium, EAGLE and EasyEDA. Its checks run on your computer, are open and need no account |
| [Cuprio](../ai-toolbox/README.md#cuprio) | first board free with your own AI, one more $12; from $19 a board with Cuprio's AI (2026-12-24) | imports KiCad, Altium and EAGLE; exports a KiCad project |

Ask before you upload: who owns the design, is it used for training, and what comes back.

### 4. Layout engines

| Tool | Price | Know before you start |
|---|---|---|
| [Quilter](../ai-toolbox/README.md#quilter) | [free](https://www.quilter.ai/pricing) for personal, academic and small-team use, but then [your boards help to train its engine](https://www.quilter.ai/free-ai-pcb-design) (2026-12-24); else by the number of open pins | gives back the kind of file that you brought |
| [DeepPCB](../ai-toolbox/README.md#deeppcb) | [30 minutes free, then $30 an hour](https://deeppcb.com/pricing) | only routes: you place the parts. Has a KiCad plugin |
| [Freerouting](https://github.com/freerouting/freerouting) 2.6.0 | free, GPL-3.0 | a classic autorouter without AI, used in three of [the tests](tests.md). It does not plan power [18]: [how to use it](steps.md#using-an-autorouter) |

### 5. In the big suites

Cadence has Allegro X AI for placement and routing, and in 2026 announced the AuraStack agent, paid by use
[on top of Allegro licences](https://futurumgroup.com/insights/cadence-aurastack-extends-agentic-leadership-toward-advanced-packaging-design/).
Altium and Siemens add AI features to theirs. [CELUS](https://www.celus.io/) turns requirements into a schematic and a parts list for
these suites and KiCad. Only makers' claims were found for all of them.

### 6. Reviewers and solvers

| Tool | What it finds |
|---|---|
| [kicad-happy](../ai-toolbox/README.md#kicad-happy) 3.0.3 | by script: supply voltages from their dividers, filters in SPICE, crystal capacitors, EMC risks |
| [KiPI](https://github.com/drewsum/KiPI) 1.0.3 (GPL-3.0) | voltage drop and current density on every copper layer, supply impedance; KiCad 9 and 10 |
| [OpenPE](../ai-toolbox/README.md#openpe) 0.3 | voltage drop, board heat, EMC risks. A pre-release; open only a copy, because it writes KiCad's files [15] |
| [Traceformer](../ai-toolbox/README.md#traceformer) | the schematic against the datasheets. One free review a month, then from $20 |
| [DRCY](../ai-toolbox/README.md#drcy) | the schematic against the datasheets. Its maker says to [expect false alarms](https://allspice.io/post/using-ai-in-schematic-design-reviews-what-we-learned-and-what-surprised-us) |
| A second AI, on your own plan | what the first one overlooked, if it starts without the first one's conversation: [two capacitors far from their pins](steps.md#faults-to-look-for) [6] |

### 8. Have it made

[Diode](https://www.diode.computer/) designs, makes and assembles boards with its own AI: its engineers do it from $10,000 a design, or
you work with its agent and get a quote.

## When the answer changes

- **Somebody measures a robot controller made this way,** or agents pass half of a hard benchmark: trust them with more.
- **KiCad 11 comes out:** check which of these tools still work with it.
- **atopile or circuit-synth moves again,** or PCBL learns antenna areas: board languages become a stronger choice.
- **Your design may not leave your computer:** use only local tools, and read what your AI's plan does with your data.

## Looked at and left out

| Tool | Why |
|---|---|
| Konnect | archived; its successor is closed. Copperpour is the open line of the same code |
| Seeed's kicad-mcp-server | mainly analysis, and no licence was found |
| PCB Designer AI | its terms and privacy pages gave an error on 2026-12-22 |
| Schematik | wiring diagrams and code for dev boards, not circuit boards |
| Circuit Mind, ProtoFlow | named in other lists; nothing but makers' claims was found |

## Sources

1. [PCBInnoBench (NeurIPS 2026), abstract](https://neurips.cc/virtual/2026/poster/139034), accessed 2026-12-23
2. [PCB Gym (NeurIPS 2026 workshop), abstract](https://neurips.cc/virtual/2026/161602), accessed 2026-12-23
3. [EDA Bench (ICML 2026), abstract](https://icml.cc/virtual/2026/77908), accessed 2026-12-23
4. [TechDraw AI: three AI models on one KiCad board](https://techdrawai.com/blog/ai-pcb-design), 2026-12-15, accessed 2026-12-23
5. [A. Tuzlak: Can an AI design real hardware? A measured test](https://people.ee.ethz.ch/~atuzlak/ai-hardware/), with [open files](https://github.com/atuzlak/bass-interface), accessed 2026-12-23
6. [KiCad forum: the same board, with readers' criticism](https://forum.kicad.info/t/4-layer-usb-bass-audio-interface-designed-by-ai-agents-through-kicads-python-api-and-kicad-cli-built-and-measured/72820), accessed 2026-12-23
7. [JLCPCB: the same amplifier in EasyEDA Pro and KiCad](https://jlcpcb.com/blog/easyeda-pro-vs-kicad-gpt-6-astra), accessed 2026-12-23
8. [JLCPCB: Claude Code in EasyEDA Pro](https://jlcpcb.com/blog/claude-code-pcb-design), 2026-11-10, accessed 2026-12-23
9. [JLCPCB: Claude Code in Altium through eda-agent](https://jlcpcb.com/blog/altium-mcp-with-claude-code-pcb-design), accessed 2026-12-23
10. [JLCPCB: Claude Code in KiCad through kicad-mcp-pro](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code), 2026-12-18, accessed 2026-12-23
11. [easyeda-agent: five boards from one paragraph each](https://github.com/zhoushoujianwork/easyeda-agent/blob/main/docs/showcase-boards.md), in Chinese, accessed 2026-12-23
12. [Quilter: Project Speedrun](https://www.quilter.ai/project-speedrun), the maker's own report, accessed 2026-12-23
13. [kicad-pcb-workflow at 7d457cc](https://github.com/hminhphi/kicad-pcb-workflow): README, skills, lessons, case study and `current_check.py`, accessed 2026-12-23. Its currents are computed
14. [PCBL at 5425a3d](https://github.com/dberget/pcbl): README, LANGUAGE, PROOFS, INTENT and conformance docs, accessed 2026-12-23
15. [OpenPE at 90c4539](https://github.com/Open-Power-Electronics/OpenPE): README, 0.3.0 release notes and documents, accessed 2026-12-23
