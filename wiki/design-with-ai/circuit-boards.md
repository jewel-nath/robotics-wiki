---
type: ai-design
name: Make a circuit board with AI
summary: Every way to make a schematic and a circuit board with AI in December 2026 - agents inside KiCad, EasyEDA and Altium, boards written as code, hosted designers, AI layout engines, reviewers and plain chat - what each has really shown, which is better for whom, and the steps and checks before you order.
tags: [pcb, circuit, schematic, kicad, easyeda, altium, mcp, claude-code, codex, copperpour, kicad-mcp-server, kicad-mcp-pro, eda-agent, tscircuit, skidl, atopile, pcbl, flux, quilter, deeppcb, freerouting, kicad-happy, kipi, openpe, drc, erc, benchmark]
job: circuit-board
answer: An AI agent working in KiCad, from a brief with numbers in it, with a person approving the placement and someone else checking the result. EasyEDA Pro is the shorter road to an assembled board.
ways: 8
tools: 31
evidence: researched
last_verified: 2026-12-23
sources:
  - {url: "https://neurips.cc/virtual/2026/poster/139034", title: "PCBInnoBench (NeurIPS 2026), abstract", accessed: 2026-12-23}
  - {url: "https://neurips.cc/virtual/2026/161602", title: "PCB Gym (NeurIPS 2026 workshop), abstract", accessed: 2026-12-23}
  - {url: "https://icml.cc/virtual/2026/77908", title: "EDA Bench: Functional Failure Modes in PCB-Generating Agents (ICML 2026), abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2603.18102", title: "HWE-Bench: Can Language Models Perform Board-level Schematic Designs?, abstract", accessed: 2026-12-23}
  - {url: "https://techdrawai.com/blog/ai-pcb-design", title: "TechDraw AI: three AI models on one KiCad board (2026-12-15)", accessed: 2026-12-23}
  - {url: "https://people.ee.ethz.ch/~atuzlak/ai-hardware/", title: "A. Tuzlak: Can an AI design real hardware? A measured test (December 2026)", accessed: 2026-12-23}
  - {url: "https://forum.kicad.info/t/4-layer-usb-bass-audio-interface-designed-by-ai-agents-through-kicads-python-api-and-kicad-cli-built-and-measured/72820", title: "KiCad forum: the same board, with readers' criticism", accessed: 2026-12-23}
  - {url: "https://jlcpcb.com/blog/gpt-6-astra-ai-designed-pcb-test", title: "JLCPCB: did an AI-designed amplifier work? (2026-12-12)", accessed: 2026-12-23}
  - {url: "https://jlcpcb.com/blog/easyeda-pro-vs-kicad-gpt-6-astra", title: "JLCPCB: the same amplifier in EasyEDA Pro and KiCad", accessed: 2026-12-23}
  - {url: "https://jlcpcb.com/blog/claude-code-pcb-design", title: "JLCPCB: Claude Code in EasyEDA Pro (2026-11-10)", accessed: 2026-12-23}
  - {url: "https://jlcpcb.com/blog/altium-mcp-with-claude-code-pcb-design", title: "JLCPCB: Claude Code in Altium through eda-agent", accessed: 2026-12-23}
  - {url: "https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code", title: "JLCPCB: Claude Code in KiCad through kicad-mcp-pro (2026-12-18)", accessed: 2026-12-23}
  - {url: "https://jlcpcb.com/blog/ai-pcb-design-with-claude-fable-5-2", title: "JLCPCB: Claude Fable 5.2 in KiCad 10", accessed: 2026-12-23}
  - {url: "https://wccftech.com/claude-fable-5-ai-custom-pcb-design-demonstration/", title: "Wccftech: a board made entirely by Claude Fable 5", accessed: 2026-12-23}
  - {url: "https://github.com/zhoushoujianwork/easyeda-agent/blob/main/docs/showcase-boards.md", title: "easyeda-agent: five boards from one paragraph each (Chinese)", accessed: 2026-12-23}
  - {url: "https://www.elektormagazine.com/news/ai-pcb-layout-quilter", title: "Elektor: when Quilter gets component placement wrong (2026-11-03)", accessed: 2026-12-23}
  - {url: "https://www.quilter.ai/project-speedrun", title: "Quilter: Project Speedrun", accessed: 2026-12-23}
  - {url: "https://github.com/hminhphi/kicad-pcb-workflow", title: "kicad-pcb-workflow at 7d457cc: README, skills, lessons, case study and current_check.py", accessed: 2026-12-23}
  - {url: "https://github.com/dberget/pcbl", title: "PCBL at 5425a3d: README, LANGUAGE, PROOFS, INTENT and conformance docs", accessed: 2026-12-23}
  - {url: "https://github.com/Copperpour/Copperpour", title: "Copperpour README (0.21.1) and issue 1754", accessed: 2026-12-23}
  - {url: "https://github.com/freerouting/freerouting/releases", title: "Freerouting release notes, 2.5.0 and 2.6.0", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2606.01188", title: "pcbGPT: schematics from written requirements, abstract", accessed: 2026-12-23}
  - {url: "https://arxiv.org/abs/2602.00510", title: "PCBSchemaGen: schematics with a strict checker in the loop, abstract", accessed: 2026-12-23}
  - {url: "https://github.com/Open-Power-Electronics/OpenPE", title: "OpenPE at 90c4539: README, 0.3.0 release notes and documents", accessed: 2026-12-23}
---

# Make a circuit board with AI

For anyone who wants AI to help with a schematic and a circuit board: a motor driver, a sensor board, a
robot's controller. This page lists the ways to do it in December 2026, what each has really shown, and which
is better for whom. Everything was read on 2026-12-23. Nothing was installed or run for it, except that two
lessons come from a private build and say so.

## Short answer

- **Best for most people: an AI agent working in KiCad.** Claude Code, Codex or another agent draws, places,
  routes and runs the checks, and you keep a normal, open project. It also has the best proof: a four-layer
  audio board with 377 parts that worked without a change to its circuit, and measured as simulated [6].
- **Shortest road to an assembled board: the same kind of agent in EasyEDA Pro.** It checks the assembler's live
  stock while it draws [10].
- **You have a schematic and want only the layout:** an AI layout engine such as Quilter, after you have placed
  the connectors yourself.
- **Not yet: one sentence in, a finished board out.** On hard tasks the best agents pass between 1 in 20 and
  1 in 5 [1][3].
- **Spend your own time on three things:** a brief with numbers in it, the placement, and a check by someone who
  did not draw the board.

## Every way, compared

| Way | How it works | What you keep | Best result found | Take it when |
|---|---|---|---|---|
| **1. An agent in a PCB editor** | it works in KiCad, EasyEDA Pro or Altium, by tool calls or by scripts | a normal project you can edit | **Measured:** the 377-part board [6] | you want a board you can keep improving |
| **2. The board as code** | the agent writes a program; a compiler makes the KiCad or factory files | the source, in git | **Made:** a motor controller in tscircuit's showcase (maker) | you program, or need many similar boards |
| **3. A hosted AI designer** | you describe the board on a website and it designs it | what its export gives you | **Claimed** by the makers | a small new board with nothing private in it |
| **4. An AI layout engine** | you bring a finished schematic; it places and routes | your schematic and rules | **Made:** an eight-layer Linux computer (maker) [17] | layout is your slow step |
| **5. AI in the big suites** | features beside Allegro, Altium or Xpedition | your suite's files | **Claimed** by the makers | your company already pays for the suite |
| **6. An AI reviewer** | it reads datasheets and checks a finished design | your design, unchanged | **Made:** it caught faults DRC missed [7] | always, whichever way drew the board |
| **7. Plain chat** | you ask for a circuit and draw it yourself | everything | **Checked:** a 9-part board, 3 of 4 by Claude, 0 of 12 by GPT and Gemini [5] | learning, choosing parts, reading a datasheet |
| **8. Have it made** | a company designs with AI, builds and ships | the files you agree on | not looked into | you have money and no time |

**Measured:** somebody built it and measured it. **Made:** built, and it worked. **Checked:** it passed the
software's own checks only. **Claimed:** only the maker says so.

## Which is better for you

| Your case | Use | Why |
|---|---|---|
| A robot's controller or motor board | KiCad with an agent, and the [steps below](#step-by-step) | open files, the most independent checkers, ground copper that refills after an edit |
| A first board, made and assembled cheaply | EasyEDA Pro with an agent | the editor is [free](https://jlcpcb.com/blog/ai-tools-for-pcb-design), and parts, stock and ordering are in one place |
| You work in Altium | an MCP server for the libraries and the schematic; place by hand | in the one full test, every part had to be placed again by hand [11] |
| You are a programmer with many variants | tscircuit (TypeScript) or SKiDL (Python) | a board you can compare and test like code; both are still developed |
| A finished schematic and little time | Quilter or DeepPCB; Freerouting if it must be free | they work around what you place and lock |
| Four layers, USB, a camera or a radio | KiCad with an agent, a person who owns the layer stack, and a power solver | agents often route power like a signal [2], and most boards below have two layers |
| Mains voltage, battery charging, safety | a qualified person | AI may help to check, not to decide |

### KiCad or EasyEDA Pro?

One AI made the same amplifier in both [9]. In KiCad the ground copper stayed as zones that refill after an edit.
In EasyEDA Pro it arrived as 28 fixed shapes, because the board was imported from a file, and it must be made
again after each change. The EasyEDA copy also used about 1.5 times as many tokens. EasyEDA was the easier place
to find parts and to order. **So: KiCad for a board that will change, EasyEDA Pro for a board to order soon.**

### Tool calls or scripts?

| | Tool calls (an MCP server or a skill) | Scripts (KiCad's Python and `kicad-cli`) |
|---|---|---|
| How | the agent moves one part and reads the board back | the agent writes a program that builds the whole board |
| Better | you can watch, undo and go on by hand | every step can be repeated, and a program can check it; the measured board was made so [6] |
| Worse | a call can report success and leave the board wrong [10][20] | hard for a person to take over: a KiCad user called that board's schematics "basically unreadable" [7]. KiCad 11 drops the old Python interface ([note](../../sources/awesome-kicad.md)) |

## The tools

The numbers are those of the ways above; way 7, plain chat, needs no tool. Versions are the newest found on
2026-12-23.

### 1. For an agent in an editor

| Tool | Editor | Licence | Know before you start |
|---|---|---|---|
| [Copperpour](https://github.com/Copperpour/Copperpour) 0.21.1 | KiCad 10 | AGPL-3.0 | beta. Edits the open board live, with undo, and the schematic. Keep the board open when parts move: with KiCad closed, this version leaves a part's keep-out behind and reports success [20]. [Set-up](../../mcp/copperpour.md) |
| [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) 2.10.0 | KiCad | MIT | the widest feature set, and the server in the 4 of 4 test [5]. It can write from the start [12], mostly through KiCad's older Python interface |
| [kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro) 4.35 | KiCad | AGPL-3.0 | read-only until you choose a profile that writes. Used in the converter test [12] |
| [kicad-pcb-workflow](https://github.com/hminhphi/kicad-pcb-workflow) | KiCad | MIT | eight skills and about 40 scripts from brief to factory files, and 72 recorded mistakes. Two layers only; its scripts edit KiCad's files directly [18] |
| [Backplane](https://github.com/BackplaneWorks/Backplane) 0.17 | KiCad and FreeCAD, in its own app | MIT | an agent beside you, with history and comments. It saves a KiCad format that stable KiCad 10 [cannot open](https://github.com/BackplaneWorks/Backplane/issues/2411) |
| [EasyEDA API skill](https://github.com/easyeda/easyeda-api-skill) 1.1 | EasyEDA Pro | none found | from EasyEDA. The editor's interface has no autorouter, and parts can lose their data without a warning [10] |
| [easyeda-agent](https://github.com/zhoushoujianwork/easyeda-agent) 1.27 | EasyEDA Pro | MIT | its showcase gives the time, the help and the faults of five boards; none was made [15] |
| [eda-agent](https://github.com/salitronic/eda-agent) 0.8 | Altium; KiCad and EasyEDA Pro too | Apache-2.0 | experimental: some calls can crash Altium's script engine [11] |

### 2. For the board as code

| Tool | You write | Licence | State |
|---|---|---|---|
| [tscircuit](https://github.com/tscircuit/tscircuit) | TypeScript with React | MIT | active. Runs in a browser; gives the schematic, the board, a 3D view and factory files |
| [SKiDL](https://github.com/devbisme/skidl) 3.1.0 | Python | MIT | active. Gives a netlist and an editable KiCad schematic; the layout is done elsewhere |
| [atopile](https://github.com/atopile/atopile) 0.12 | its own language | MIT | chooses parts from equations; layout in KiCad. No public commit since 2026-03-11 |
| [circuit-synth](https://github.com/circuit-synth/circuit-synth) 0.12 | Python | MIT | KiCad projects. No public commit since 2026-03-08 |
| [PCBL](https://github.com/dberget/pcbl) | its own language | Apache-2.0 | days old. A separate checker with machine-checked proofs refuses a bad layout. No antenna area, two layers, rectangular boards, and none made yet [19] |
| [JITX](https://www.jitx.com/) | Python | paid | for high-speed boards, with field simulation in the loop. [Free for open designs](https://jlcpcb.com/blog/ai-tools-for-pcb-design) |

### 3. Hosted designers

| Tool | Price | Your files |
|---|---|---|
| [Flux](https://www.flux.ai/pricing) | paid after a 7-day trial; you need a plan to edit private projects, export or use the AI | imports KiCad; no way back to KiCad was found |
| [HeyPCB](https://heypcb.ai/pricing) | free plan, then $18, $54 or $180 a month | imports KiCad, Altium, EAGLE and EasyEDA. Its [local checks](https://github.com/HeyPCB/heypcb-mcp) are open (MIT) and need no account |
| [Cuprio](https://cuprio.dev/) | beta; first board free with your own AI | imports KiCad, Altium and EAGLE; exports a KiCad project |

Ask before you upload: who owns the design, is it used for training, and what comes back.

### 4. Layout engines

| Tool | Price | What it does |
|---|---|---|
| [Quilter](https://www.quilter.ai/pricing) | free for personal, academic and small-team use; else by the number of open pins | places and routes. Takes and returns KiCad, Altium, Allegro and Xpedition files, and routes around what you have drawn |
| [DeepPCB](https://deeppcb.com/pricing) | 30 minutes free, then $30 an hour | routes a board that is already placed; has a KiCad plugin |
| [Freerouting](https://github.com/freerouting/freerouting) 2.6.0 | free, GPL-3.0 | a classic autorouter without AI, used in three of the tests below. It does not plan power [18] |

### 5. In the big suites

Cadence has Allegro X AI for placement and routing, and in 2026 announced the AuraStack agent, paid by use
[on top of Allegro licences](https://futurumgroup.com/insights/cadence-aurastack-extends-agentic-leadership-toward-advanced-packaging-design/).
Altium and Siemens add AI features to theirs. [CELUS](https://www.celus.io/) turns requirements into a schematic and
a parts list for these suites and KiCad. Only makers' claims were found for all of them.

### 6. Reviewers and solvers

| Tool | Licence or price | What it finds |
|---|---|---|
| [kicad-happy](https://github.com/aklofas/kicad-happy) 3.0.3 | MIT | by script: supply voltages from their dividers, filters in SPICE, crystal capacitors, EMC risks |
| [KiPI](https://github.com/drewsum/KiPI) 1.0.3 | GPL-3.0 | voltage drop and current density on every copper layer, supply impedance; KiCad 9 and 10 |
| [OpenPE](https://github.com/Open-Power-Electronics/OpenPE) 0.3 | Apache-2.0 | voltage drop, board heat, EMC risks. A pre-release; open only a copy, because it writes KiCad's files [24] |
| [Traceformer](https://traceformer.io/) | one free review a month, then from $20 | the schematic against the datasheets, for KiCad and Altium |
| [DRCY](https://allspice.io/post/using-ai-in-schematic-design-reviews-what-we-learned-and-what-surprised-us) | part of AllSpice | the schematic against the datasheets, at each design review. Its maker says to expect false alarms |
| A second AI | your own plan | started without the first one's conversation, it found two capacitors 11 and 22 mm from their pins after DRC had passed [7] |

### 8. Have it made

[Diode](https://www.diode.computer/) designs, makes and assembles boards with its own AI: its engineers do it from
$10,000 a design, or you work with its agent and get a quote.

## What tests show

### Boards made with AI

| Board | AI and tools | Result | What a person did |
|---|---|---|---|
| USB audio interface: 4 layers, 100 × 100 mm, 377 parts [6] | Claude Fable 5.2, scripts in KiCad | **Measured.** Works with no change to the circuit; input noise −116.7 dBu, inside the simulated range. One supply reads 0.08 V outside its limits. About 20 hours of AI time, worth about $500 at list prices | wrote the brief and the rules, gave 18 short inputs, soldered 19 parts, measured |
| E-ink gadget: Raspberry Pi Pico type, four buttons [14] | Claude Fable 5, a KiCad MCP server | **Made.** Works, after wrong parts and much going back and forth. $450 for the AI, €130 for five assembled boards | asked again until it was right |
| Stereo amplifier: 2 layers, 44 × 34 mm, 40 parts [8] | GPT-6 Astra, EasyEDA Pro and KiCad | **Made.** Played music at 9 and 12 V. Power, heat and distortion not measured | gave the speaker's impedance; the silkscreen needed work |
| Linux computer: 8 layers [17] | Quilter, for the layout only | **Made** (maker). Started Linux on its first version; 38.5 hours of human work against 428 quoted | schematic, rules, floor plan, clean-up |
| Component tester: 47 parts [10] | Claude Opus 5.5, EasyEDA Pro | **Checked.** Reading it back found six missing ground connections before the DRC was clean | approved eight part changes; nobody had looked at the layout yet |
| Nearly the same tester: 46 parts [11] | Claude Opus 5.5, Altium | **Checked,** after the design rules were changed | placed every part by hand |
| Wi-Fi module: 16 × 24 mm [13] | Claude Fable 5.2, KiCad | **Checked.** 216 DRC entries, each one reviewed | refused the first placement, corrected three connections |
| 5 A converter: 63 × 33 mm [12] | Claude Code, KiCad | **Checked.** Two nets joined by overlapping labels; ERC gave only a warning | compared the netlist pin by pin |
| Five small boards [15] | easyeda-agent, EasyEDA Pro | **Checked.** Four with a clean DRC; 29 to 39 minutes for three of them | helped up to three times a board |

No report was found of a robot controller that AI designed and somebody measured.

### Benchmarks

Only the abstracts were read.

| Test | Task | Best result |
|---|---|---|
| EDA Bench [3] | 35 open boards, motor drivers among them, rebuilt in KiCad and judged by what the circuit does in simulation | 4.58 %. 21 of the 35 projects were built, and most of their function checks failed |
| PCBInnoBench [1] | 372 expert tasks that change real KiCad projects | 22.0 % with an expert's steps given, 7.3 % without |
| PCB Gym [2] | placement and routing, 2 to 12 layers | 32.1 % fully routed with a clean DRC; power was often routed like a signal |
| HWE-Bench [4] | 300 schematics from requirements | 8.15 % (models of March 2026) |
| pcbGPT [22] | 20 schematics for small embedded boards, with a parts search and checks built in | 90 % at the first try, 72 % on the hard ones |
| PCBSchemaGen [23] | schematics around real chips, with a strict checker in the loop | 81.3 % of one set, by an open 31B model |

EEBench, from the makers of atopile, gives much higher scores, such as
[69.3 % for GPT-6 Astra](https://hackaday.com/2026/09/05/can-ai-now-design-pcbs-that-just-work/). It is run by a company that sells a
tool for such agents, so read it with care.

### What they agree on

1. **A clean rule check is not a working board.** DRC and ERC ask if the drawing is legal, not if the circuit works [3].
2. **Do not trust "success". Read the saved design back.** That is how the six missing connections were found [10].
3. **Placement is the weakest step.** It was refused in one test [13] and redone by hand in another [11]. Quilter put
   two antenna connectors so close that a cable could not be fitted [16].
4. **Steps and checkers count as much as the model.** Written steps tripled one score [1], and a strict checker took
   an open 31B model past 80 % [23].
5. **What nobody checks stays bad.** The audio board measures well, and its author agrees that its schematics cannot
   be read [7].

## Step by step

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Brief | asks for what is missing | write what the board must do **in numbers**: voltages, currents, size, connectors, cost | every wish can be checked. "Low noise" cannot; "at most −115 dBu" can [6] |
| 2. Parts | compares parts, reads datasheets, checks stock | approve every part and every swap | each part has its datasheet |
| 3. Schematic | draws it; simulates the critical parts | read it as a stranger would | ERC is 0, its warnings are read, and the netlist matches the plan pin by pin |
| 4. Placement | proposes | place the connectors and holes yourself; print it 1:1 and lay the real parts on it | you have approved both sides |
| 5. Power and sensitive tracks | draws them short and wide, and locks them | check the current at the worst case | no supply path is thin |
| 6. The rest | routes, or runs an autorouter | look for long detours | nothing is open, DRC is 0, and its warnings are read |
| 7. Review | a second AI reads the saved files, the brief and the datasheets, without the first one's conversation | judge each finding | each is fixed or answered in writing |
| 8. Factory files | exports them and compares them with the design | look at them in a Gerber viewer: silkscreen, pin 1, polarity | another person would build it the same way |
| 9. First boards | writes the test plan | order a few, switch on with a current limit, measure | the numbers from step 1 are met |

The wiki's skills cover these steps: [datasheets](../../skills/pcb-datasheets/SKILL.md),
[KiCad through an MCP server](../../skills/pcb-kicad-mcp/SKILL.md), [checks by script](../../skills/pcb-kicad-checks/SKILL.md),
[review](../../skills/pcb-design-review/SKILL.md) and [the last gate before an order](../../skills/pcb-freeze-gate/SKILL.md).

**Rules to give the agent**

- It may not relax a limit to pass a check, and the reviewer looks for that [6].
- The limits, currents and no-copper areas are in a file that the agent may not edit [19].
- It reads the board back after every change, and deletes a script's old output before the script runs [18].
- It reads the DRC report even when `kicad-cli` ends with an error, because the report is still written [18].

## Faults to look for

Each one happened, and most passed DRC.

| Look for | What happened |
|---|---|
| nets that touch, pins left open | overlapping labels joined two nets [12]; an open ground pin, with 0 errors in DRC [5] |
| a reference circuit copied without checking | in a common converter module, parts rated below the input voltage [12] |
| capacitors far from their pins | 11 and 22 mm away [7] |
| thin power copper | a battery link of 101 mm at 0.2 mm wide; a pour narrowed to 1.8 mm; thermal spokes on a 30 A pad [18] |
| detours | 43.5 mm and four vias for a short link [18]; a 76.6 mm fan-out (private build, 2026-11) |
| copper under an antenna | a tool dropped the keep-out without a message (private build, 2026-11) |
| parts that do not fit | a blocked USB port and a fuse holder with the wrong pitch, found with [a paper print](https://github.com/haohao-0725/PCB_Layout_with_AGENT_in_KiCAD) |
| heat | the amplifier needs a heatsink that its design never chose [8] |
| silkscreen | the amplifier's labels were no use for assembly, and no rule check looks at them [8] |

**Voltage drop is computed, never measured,** so run a supply through two solvers, such as KiPI and OpenPE, and look
into any difference. kicad-pcb-workflow's own current check reads two layers and does not warn when a board has more [18].

## Using an autorouter

The plan that worked in two tests [8][18]:

1. Put the regulator beside the power input, and the connectors in the order of the controller's pins.
2. Draw the power copper first. Join high-current pads solid.
3. Draw the supplies, sense lines and buses, and lock them.
4. Give the router the rest. On two layers, protect the pours with keep-outs while it runs.
5. Finish by hand, join the ground into one piece, and check the current.

Without that plan, Freerouting 2.5.0 ran 217 tracks and vias through the power pours and left 31 to 38 connections
open; with the planned tracks locked, 13 to 15 were left [18]. Version 2.6.0 is newer, and its notes report more clean
boards [21].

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
4. [HWE-Bench, abstract](https://arxiv.org/abs/2603.18102), accessed 2026-12-23
5. [TechDraw AI: three AI models on one KiCad board](https://techdrawai.com/blog/ai-pcb-design), 2026-12-15, accessed 2026-12-23
6. [A. Tuzlak: Can an AI design real hardware? A measured test](https://people.ee.ethz.ch/~atuzlak/ai-hardware/), with [open files](https://github.com/atuzlak/bass-interface), accessed 2026-12-23
7. [KiCad forum: the same board, with readers' criticism](https://forum.kicad.info/t/4-layer-usb-bass-audio-interface-designed-by-ai-agents-through-kicads-python-api-and-kicad-cli-built-and-measured/72820), accessed 2026-12-23
8. [JLCPCB: did an AI-designed amplifier work?](https://jlcpcb.com/blog/gpt-6-astra-ai-designed-pcb-test), 2026-12-12, accessed 2026-12-23. JLCPCB makes and sells boards
9. [JLCPCB: the same amplifier in EasyEDA Pro and KiCad](https://jlcpcb.com/blog/easyeda-pro-vs-kicad-gpt-6-astra), accessed 2026-12-23
10. [JLCPCB: Claude Code in EasyEDA Pro](https://jlcpcb.com/blog/claude-code-pcb-design), 2026-11-10, accessed 2026-12-23
11. [JLCPCB: Claude Code in Altium through eda-agent](https://jlcpcb.com/blog/altium-mcp-with-claude-code-pcb-design), accessed 2026-12-23
12. [JLCPCB: Claude Code in KiCad through kicad-mcp-pro](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code), 2026-12-18, accessed 2026-12-23
13. [JLCPCB: Claude Fable 5.2 in KiCad 10](https://jlcpcb.com/blog/ai-pcb-design-with-claude-fable-5-2), accessed 2026-12-23
14. [Wccftech: a board made entirely by Claude Fable 5](https://wccftech.com/claude-fable-5-ai-custom-pcb-design-demonstration/), reporting a Reddit user's project, accessed 2026-12-23
15. [easyeda-agent: five boards from one paragraph each](https://github.com/zhoushoujianwork/easyeda-agent/blob/main/docs/showcase-boards.md), in Chinese, accessed 2026-12-23
16. [Elektor: when Quilter gets component placement wrong](https://www.elektormagazine.com/news/ai-pcb-layout-quilter), 2026-11-03, accessed 2026-12-23
17. [Quilter: Project Speedrun](https://www.quilter.ai/project-speedrun), the maker's own report, accessed 2026-12-23
18. [kicad-pcb-workflow at 7d457cc](https://github.com/hminhphi/kicad-pcb-workflow): README, skills, lessons, case study and `current_check.py`, accessed 2026-12-23. Its currents are computed
19. [PCBL at 5425a3d](https://github.com/dberget/pcbl): README, LANGUAGE, PROOFS, INTENT and conformance docs, accessed 2026-12-23
20. [Copperpour README (0.21.1)](https://github.com/Copperpour/Copperpour) and its [issue 1754](https://github.com/Copperpour/Copperpour/issues/1754), fixed after that release, accessed 2026-12-23
21. [Freerouting release notes](https://github.com/freerouting/freerouting/releases), 2.5.0 and 2.6.0, the maker's figures, accessed 2026-12-23
22. [pcbGPT, abstract](https://arxiv.org/abs/2606.01188), accessed 2026-12-23
23. [PCBSchemaGen, abstract](https://arxiv.org/abs/2602.00510), accessed 2026-12-23
24. [OpenPE at 90c4539](https://github.com/Open-Power-Electronics/OpenPE): README, 0.3.0 release notes and documents, accessed 2026-12-23
