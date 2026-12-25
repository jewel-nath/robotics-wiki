---
type: ai-steps
name: "Make a circuit board with AI: the steps"
summary: How to make a circuit board with an AI agent, step by step - the circuit, the layout, the checks and the order - with what the AI does, what stays your job, when to go on, the rules to give the agent and the faults to look for.
tags: [ai-agents, kicad]
keywords: [pcb, circuit, schematic, layout, placement, routing, autorouter, freerouting, drc, erc, gerber, order, jlcpcb, silkscreen, voltage-drop]
job: circuit-board
evidence: researched
last_verified: 2026-12-23
---

# Make a circuit board with AI: the steps

Four parts: the circuit, the layout, the checks, the order. Each step says what the AI does, what stays your job, and when to go on. Which
tool to take is on [the page before](README.md). Read on 2026-12-23; two of the faults come from a private build and say so.

## The circuit

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. Brief | asks for what is missing | write what the board must do **in numbers**: voltages, currents, size, connectors, cost | every wish can be checked. "Low noise" cannot; "at most −115 dBu" can [2] |
| 2. Parts | compares parts, reads datasheets, checks stock | approve every part and every swap | each part has its datasheet |
| 3. Schematic | draws it; simulates the critical parts | read it as a stranger would | ERC is 0, its warnings are read, and the netlist matches the plan pin by pin |

Skills for it: [datasheets](../../../skills/pcb-datasheets/SKILL.md) and [KiCad through an MCP server](../../../skills/pcb-kicad-mcp/SKILL.md).
A board that carries an ESP32-S3 has [rules of its own](../../../skills/pcb-esp32-board/SKILL.md).

## The layout

| Step | The AI | You | Go on when |
|---|---|---|---|
| 4. Placement | proposes | place the connectors and holes yourself; print it 1:1 and lay the real parts on it | you have approved both sides |
| 5. Power and sensitive tracks | draws them short and wide, and locks them | check the current at the worst case | no supply path is thin |
| 6. The rest | routes, or runs an autorouter | look for long detours | nothing is open, DRC is 0, and its warnings are read |

### Using an autorouter

The plan that worked in two tests [4][18]:

1. Put the regulator beside the power input, and the connectors in the order of the controller's pins.
2. Draw the power copper first. Join high-current pads solid.
3. Draw the supplies, sense lines and buses, and lock them.
4. Give the router the rest. On two layers, protect the pours with keep-outs while it runs.
5. Finish by hand, join the ground into one piece, and check the current.

Without that plan, Freerouting 2.5.0 ran 217 tracks and vias through the power pours and left 31 to 38 connections open; with the planned
tracks locked, 13 to 15 were left [7]. Version 2.6.0 is newer, and its notes report more clean boards [10].

## The checks

| Step | The AI | You | Go on when |
|---|---|---|---|
| 7. Review | a second AI reads the saved files, the brief and the datasheets, without the first one's conversation | judge each finding | each is fixed or answered in writing |

Skills for it: [checks by script](../../../skills/pcb-kicad-checks/SKILL.md) and [review](../../../skills/pcb-design-review/SKILL.md).

**Voltage drop is computed, never measured,** so run a supply through two solvers, such as KiPI and OpenPE, and look into any difference.
kicad-pcb-workflow's own current check reads two layers and does not warn when a board has more [7].

### Faults to look for

Each one happened, and most passed DRC.

| Look for | What happened |
|---|---|
| nets that touch, pins left open | overlapping labels joined two nets [6]; an open ground pin, with 0 errors in DRC [1] |
| a reference circuit copied without checking | in a common converter module, parts rated below the input voltage [6] |
| capacitors far from their pins | two of them 11 and 22 mm away; a second AI found them after DRC had passed [3] |
| thin power copper | a battery link of 101 mm at 0.2 mm wide; a pour narrowed to 1.8 mm; thermal spokes on a 30 A pad [7] |
| detours | 43.5 mm and four vias for a short link [7]; a 76.6 mm fan-out (private build, 2026-11) |
| copper under an antenna | a tool dropped the keep-out without a message (private build, 2026-11) |
| a keep-out left behind | with KiCad closed, Copperpour 0.21.1 moves a part without its keep-out and reports success [9]. Keep the board open when parts move |
| parts that do not fit | a blocked USB port and a fuse holder with the wrong pitch, found with [a paper print](https://github.com/haohao-0725/PCB_Layout_with_AGENT_in_KiCAD) |
| heat | the amplifier needs a heatsink that its design never chose [4] |
| silkscreen | the amplifier's labels were no use for assembly, and no rule check looks at them [4] |

## The order

| Step | The AI | You | Go on when |
|---|---|---|---|
| 8. Factory files | exports them and compares them with the design | look at them in a Gerber viewer: silkscreen, pin 1, polarity | another person would build it the same way |
| 9. First boards | writes the test plan | order a few, switch on with a current limit, measure | the numbers from step 1 are met |

Before you order, go through [the last gate](../../../skills/pcb-freeze-gate/SKILL.md). What an order costs, and whether to make a board
at all: [Make or buy a controller board](../../guides/make-or-buy-a-controller-board.md).

## Rules to give the agent

- It may not relax a limit to pass a check, and the reviewer looks for that [2].
- The limits, currents and no-copper areas are in a file that the agent may not edit [8].
- It reads the board back after every change, and deletes a script's old output before the script runs [7].
- It reads the DRC report even when `kicad-cli` ends with an error, because the report is still written [7].

## Tool calls or scripts?

| Item | Tool calls (an MCP server or a skill) | Scripts (KiCad's Python and `kicad-cli`) |
|---|---|---|
| How | the agent moves one part and reads the board back | the agent writes a program that builds the whole board |
| Better | you can watch, undo and go on by hand | every step can be repeated, and a program can check it; the measured board was made so [2] |
| Worse | a call can report success and leave the board wrong [5][9] | hard for a person to take over: a KiCad user called that board's schematics "basically unreadable" [3]. KiCad 11 drops the old Python interface ([what takes its place](../../software/design/kicad.md#helpers-for-one-job)) |

## Sources

1. [TechDraw AI: three AI models on one KiCad board](https://techdrawai.com/blog/ai-pcb-design), 2026-12-15, accessed 2026-12-23
2. [A. Tuzlak: Can an AI design real hardware? A measured test](https://people.ee.ethz.ch/~atuzlak/ai-hardware/), with [open files](https://github.com/atuzlak/bass-interface), accessed 2026-12-23
3. [KiCad forum: the same board, with readers' criticism](https://forum.kicad.info/t/4-layer-usb-bass-audio-interface-designed-by-ai-agents-through-kicads-python-api-and-kicad-cli-built-and-measured/72820), accessed 2026-12-23
4. [JLCPCB: did an AI-designed amplifier work?](https://jlcpcb.com/blog/gpt-6-astra-ai-designed-pcb-test), 2026-12-12, accessed 2026-12-23. JLCPCB makes and sells boards
5. [JLCPCB: Claude Code in EasyEDA Pro](https://jlcpcb.com/blog/claude-code-pcb-design), 2026-11-10, accessed 2026-12-23
6. [JLCPCB: Claude Code in KiCad through kicad-mcp-pro](https://jlcpcb.com/blog/kicad-mcp-how-to-design-a-pcb-with-claude-code), 2026-12-18, accessed 2026-12-23
7. [kicad-pcb-workflow at 7d457cc](https://github.com/hminhphi/kicad-pcb-workflow): README, skills, lessons, case study and `current_check.py`, accessed 2026-12-23. Its currents are computed
8. [PCBL at 5425a3d](https://github.com/dberget/pcbl): README, LANGUAGE, PROOFS, INTENT and conformance docs, accessed 2026-12-23
9. [Copperpour README (0.21.1)](https://github.com/Copperpour/Copperpour) and its [issue 1754](https://github.com/Copperpour/Copperpour/issues/1754), fixed after that release, accessed 2026-12-23
10. [Freerouting release notes](https://github.com/freerouting/freerouting/releases), 2.5.0 and 2.6.0, the maker's figures, accessed 2026-12-23
