---
name: pcb-freeze-gate
description: >-
  The ordered gate a robot's circuit board passes before anyone orders it: written requirements, pin map, schematic
  labels, ERC, sourcing, ratings under heat and fault, footprints, layout and DRC, footprint metadata, an independent
  review, freeze. Each step has a pass mark and the faults it caught. Use when a schematic or layout is near done, before
  exporting Gerbers, BOM or CPL, before ordering, when a part is chosen or changed, or when asked whether a board is ready.
license: Apache-2.0
metadata:
  sources: [kicad, jlcsearch]
  evidence: built
  last_verified: 2026-12-23
---

# PCB freeze gate

A board is built once, and a dead one costs everyone who comes after. So the order is fixed, each step has a pass mark, and
**ordering is a person's decision, never automatic.**

Used on two private robot controllers in KiCad 10 (2026-11 to 2026-12). **Neither has been manufactured,** so the gate is proven
to find faults on the desk, not to give a working board.

## When to use

- Before ordering a board, and before exporting anything for it.
- After any change to a frozen board: go back to the earliest step the change touches, even for one part.

## Quick start

```bash
kicad-cli sch erc --severity-all --exit-code-violations --output erc.rpt board.kicad_sch
kicad-cli pcb drc --severity-all --exit-code-violations --output drc.rpt board.kicad_pcb
```

Exit code 5 means violations. Write the reports outside the design folder.

## Workflow: the gate, in order

| # | Step | Passes when |
|---|---|---|
| 0 | **Requirements in writing:** a numbered safety list and the pin map | both exist before the schematic, each constant worked out once |
| 1 | **Pin map against the maker's data** | every pin exists on that exact package, can do the job, is used once ([checker for the ESP32-S3](../pcb-kicad-checks/SKILL.md)) |
| 2 | **Schematic labels equal the pin map** | each signal reaches its pad, and no pad carries another |
| 3 | **ERC** | 0 errors; each warning left has a written reason |
| 4 | **Sourcing, before placement** | each line is a real part with live stock, not end-of-life, whose footprint is that part's own |
| 5 | **Ratings, hot and under fault** | the list below |
| 6 | **Footprints** | none missing; each drawn from the maker's land drawing; copper clear of guide holes by the fab's limit |
| 7 | **Layout, then DRC** | 0 violations and 0 unconnected; a list of accepted warnings works only while it is empty |
| 8 | **Footprint metadata whole** | placed footprints equal their library |
| 9 | **Review by someone who did not draw it** | the brief below, plus the [analyzers](../pcb-design-review/SKILL.md) |
| 10 | **Freeze** | 1 to 9 green in this order, versions written down; then a person decides |

Sourcing comes before placement because nearly every fault it finds changes a footprint.

### Step 5: ratings

1. **Resettable fuses lose capacity with heat:** about 0.85 at 40 °C and 0.76 at 50 °C. A 2 A part that passes at 23 °C trips on
   every motor stall in a warm shell.
2. **Voltage against the fault,** not the normal case: a 6 V fuse on a rail that a reversed plug can put 14.6 V on is destroyed by
   the very fault it is there for.
3. **Resistance in a current path:** heat and voltage drop at the stall current, the ground return above all.
4. **Each protection part against its fault:** does this fuse, clamp or transistor really stop it?
5. **Walk the failures:** reversed motor plug, shorted motor, stalled wheel, USB pulled, battery backwards, a static shock on a
   connector, a brownout during a stall.
6. **A powered line into an unpowered part.** List every net that joins a part on an always-on rail to one whose supply can be off,
   both ways round: pull-ups, dividers, buses, ports with switched power.
7. **A capacitor's value is its nameplate.** At 5 V, a 25 V 1206 X5R of 22 µF keeps 62 %. Read the maker's curve for every ceramic
   on a rail.

### Step 9: the brief for the reviewer

Give a person or a fresh agent the documents and the sheets, and ask for: every stated value checked against the schematic and the
datasheet; a comparison with two or three reference boards, saying which differences are meant; current practice for what this board
does; completeness, failures, sourcing, hand soldering, and what the firmware must know.

## Traps

- **A clean ERC covers only the rules it ran.** Its report lists the ones skipped, such as a label that appears once.
- **A package name is not a drawing.** KiCad's HTSSOP-16 was one maker's drawing and the chip another's, with a mask window 1.24 mm
  longer. Match the drawing number at the end of the datasheet.
- **A part named "for example" is still a claim.** One came in another package and voltage.
- **A value from a formula is not a part until it is in stock.** Prefer common values.
- **A limit close to a rating needs the supply's own tolerance** in the sum.
- **Fab stock and shop stock differ,** and thin lines move within a day. Read them again on the day of the order.
- **A maker's own land can break the fab's rules:** one put copper 0.075 mm from a guide hole; the fab wanted 0.20.
- **A keep-out drawn on a drawing layer is not enforced.** Make it a rule area, and prove it by moving a part into it on a copy.

What each step caught, with the figures: [references/what-it-caught.md](references/what-it-caught.md).

## Checks

- Run each step's tool once on something that must fail.
- Prove every edit with a [netlist comparison](../pcb-kicad-checks/SKILL.md#workflow-prove-an-edit).

## Related

- [pcb-kicad-checks](../pcb-kicad-checks/SKILL.md), [pcb-design-review](../pcb-design-review/SKILL.md),
  [pcb-datasheets](../pcb-datasheets/SKILL.md), [arch-safety](../arch-safety/SKILL.md)
- A board with an ESP32-S3: [pcb-esp32-board](../pcb-esp32-board/SKILL.md). What an order costs:
  [Make or buy a controller board](../../wiki/guides/make-or-buy-a-controller-board.md)
- Make a circuit board with AI: [the ways, compared](../../wiki/build-with-ai/pcb-design/README.md) and
  [the steps](../../wiki/build-with-ai/pcb-design/steps.md)
