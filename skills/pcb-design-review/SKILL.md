---
name: pcb-design-review
description: >-
  Get a second opinion on a KiCad schematic and board from the kicad-happy analyzers: components and nets, unrouted nets,
  power paths, assembly issues and EMC estimates, and read the findings without trusting them too much. Use before a
  freeze or an order, after a schematic or placement change, when asked to review a board, or when ERC and DRC are clean
  and the design still needs checking.
license: Apache-2.0
metadata:
  sources: [kicad-happy, kicad]
  evidence: built
  last_verified: 2026-12-23
---

# Reviewing a KiCad board with kicad-happy

[kicad-happy](https://github.com/aklofas/kicad-happy) (MIT) reads `.kicad_sch` and `.kicad_pcb` files by itself, with KiCad
closed. Version 3.0.2 was run on two private boards and compared with KiCad's own netlist (2026-11). Python 3.10 or newer,
nothing to install.

## When to use

- Step 9 of the [freeze gate](../pcb-freeze-gate/SKILL.md), beside a reviewer who did not draw the board.
- After a change, to see whether a new finding appears.

## Before use

Check that one source, in the wiki's folder, two levels above this skill's own:

```bash
uv run tools/check_sources.py --before-use kicad-happy
```

Nothing new: go on. A newer version: read its release notes, say what changed, and stay on the version tested here until somebody has
tried the new one. No network: say that it was not checked.
Without the wiki's folder, compare [its releases](https://github.com/aklofas/kicad-happy/releases) with the version above.

## Quick start

```bash
git clone --depth 1 https://github.com/aklofas/kicad-happy
```

```bash
python -B -I kicad-happy/skills/kicad/scripts/analyze_schematic.py board.kicad_sch --analysis-dir OUT --compact
python -B -I kicad-happy/skills/kicad/scripts/analyze_pcb.py board.kicad_pcb --full --analysis-dir OUT
python -B -I kicad-happy/skills/emc/scripts/analyze_emc.py --analysis-dir OUT
```

Give the root sheet, and keep `OUT` outside the design folder. The EMC step reads the two before it. A large board takes about ten
seconds.

**Do not let it write.** Its `bom` skill has two scripts that change the schematic (`edit_properties.py`,
`sync_datasheet_urls.py`). Changes go through KiCad.

## Reading a finding

**Read the confidence before the severity.** `deterministic` is a fact about the files. `heuristic` is a lead that a person or a
datasheet must confirm. `datasheet_backed` stays 0 unless you gave it datasheets.

| Seen on real boards | It meant |
|---|---|
| component and net counts | equal to KiCad's netlist on both boards: it reads the files faithfully |
| 140 errors "Unrouted net" | true: the routing had stalled |
| "no DC path to a power rail" | false in every case checked: a fuse, diode or transistor sits in the path |
| "missing pull-up" on a plug-in board | false: the pull-ups are on the other side of the cable |
| "decoupling far from ground" | false for a capacitor between two pins, such as a bootstrap |
| 65 to 68 % ground cover under three nets | true: an independent reviewer measured the same split |
| an EMC risk score | an estimate from formulas, not a measurement: it says where to look |

## Traps

- **A clean run proves nothing about intent.** It does not know which pin was meant to go where. Compare every chip with its datasheet
  pin by pin yourself.
- **The spice part needs a simulator** such as ngspice; without one it does nothing useful.

## Checks

- Compare its component and net counts with KiCad's netlist first. If they differ, do not read on.
- Write down each finding you dismiss, and why. A dismissed lead with a reason is a result.
- After updating it, run it again on a board whose findings you know.

## Related

- [pcb-freeze-gate](../pcb-freeze-gate/SKILL.md), [pcb-kicad-checks](../pcb-kicad-checks/SKILL.md)
- Other checkers, for voltage drop and heat:
  [Make a circuit board with AI](../../wiki/build-with-ai/pcb-design/README.md#6-reviewers-and-solvers)
