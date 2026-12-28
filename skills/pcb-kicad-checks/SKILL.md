---
name: pcb-kicad-checks
description: >-
  Check a KiCad 10 schematic and board with scripts that catch what ERC and DRC pass: a pin map against the ESP32-S3's
  own limits, schematic nets against the pin map, symbol pins against footprint pads, placed footprints against their
  library, overlapping texts, what an edit really changed in the netlist, part stock and class before an order, part
  areas and heights, and solder-mask webs on the Gerber. Also holds pcbnew Python traps. Use before a layout, after an
  agent or a tool edited a board, before exporting or ordering, or when writing a pcbnew script.
license: Apache-2.0
metadata:
  sources: [kicad, jlcsearch]
  evidence: built
  last_verified: 2026-12-23
---

# KiCad checks that ERC and DRC do not make

A clean ERC and DRC say that the files are consistent. They do not say that a pin exists on the module, that a tool kept a
footprint whole, or that an edit changed only what you meant. Each script here was written after such a fault was found
on a private four-layer robot controller (2026-11 to 2026-12, KiCad 10.0.8). They only read; none writes a KiCad file.

## When to use

| Moment | Run |
|---|---|
| before the schematic | `check-esp32s3-pin-map.py` |
| after every schematic edit | `check-schematic-labels.py`, `compare-netlists.py`, `check-schematic-text.py` |
| before layout | `check-footprints.py`, `part-sizes.py`, `lcsc-bom-check.py` |
| after a tool placed or moved footprints | `check-placed-footprints.py` |
| before an order | all of them, then `check-gerber-mask-webs.py` on the exported mask |

The order they belong in, with the pass marks: [pcb-freeze-gate](../pcb-freeze-gate/SKILL.md).

## Quick start

Python 3 alone is enough, but for `part-sizes.py --heights`. Test them first; each shows cases that must fail:

```bash
python scripts/check-footprints.py --self-test
```

Most read KiCad's own exports:

```bash
kicad-cli sch export netlist --format kicadxml -o board.xml board.kicad_sch
```

## The scripts

| Script | Proves | Found on a real board that ERC and DRC had passed |
|---|---|---|
| [check-esp32s3-pin-map.py](scripts/check-esp32s3-pin-map.py) | each GPIO exists on the module, has a pad, is not taken by flash, PSRAM or USB, its strap and power-up behaviour is written down, and analog pins keep out of 1.4 to 2.0 V at the start ([format](scripts/pin-map.example.json)) | GPIO33 and 34, which a WROOM-1 has no pad for; GPIO18, which goes high for about 60 µs at power-up |
| [check-schematic-labels.py](scripts/check-schematic-labels.py) | every signal of the pin map is a net that reaches its pad, and no pad carries another | drift between the firmware's pin list and the drawing |
| [compare-netlists.py](scripts/compare-netlists.py) | what an edit changed: nothing (default), values and fields only (`--fields-may-change`), or exactly a written plan (`--plan`) | an edit "of the drawing only" is proved to be that |
| [check-schematic-text.py](scripts/check-schematic-text.py) | no text lies on another text or under a wire, read from the SVG export | 59 on one six-sheet schematic |
| [check-footprints.py](scripts/check-footprints.py) | every symbol pin has a copper pad and every pad a pin, and the footprint suits the symbol's filters | a mounting pin on GND whose footprint has no such pad |
| [check-placed-footprints.py](scripts/check-placed-footprints.py) | each placed footprint still equals its library: pads and their settings, zones, 3D models | 4 of 230 had lost an antenna keep-out or solid pad joints; DRC flagged two |
| [part-sizes.py](scripts/part-sizes.py) | the area the parts really take, by sheet; `--heights` reads the 3D models with FreeCAD's Python | 3,745 mm² against 2,500 by hand: the board had to grow |
| [lcsc-bom-check.py](scripts/lcsc-bom-check.py) | each LCSC number exists, with its maker, package, class and stock at JLCPCB | parts with none in stock, and sizes unlike the footprint |
| [check-gerber-mask-webs.py](scripts/check-gerber-mask-webs.py) | every web of solder mask between two openings, measured on the film itself | KiCad checks pads, the fab gets the Gerber |

`kicad_footprint.py` is the shared reader. Set `KICAD10_FOOTPRINT_DIR` if KiCad is not in its usual Windows folder.

## Workflow: prove an edit

1. Export the netlist before the edit.
2. Write what should change. For a change of connections, a small JSON plan: each added part, and where every touched pin
   must land.
3. Edit through KiCad or its [MCP server](../pcb-kicad-mcp/SKILL.md).
4. Export again and run `compare-netlists.py`. Everything the plan does not name must be unchanged.
5. Run it once with a deliberately wrong plan, to see it fail.

## Traps

- **An unpowered part is invisible to all of these.** They compare files. Whether a divider feeds a dead chip is step 5 of
  the [gate](../pcb-freeze-gate/SKILL.md).
- **LCSC's stock is not JLCPCB's.** One buffer read 0 at LCSC and 30,184 at JLCPCB. An assembly order draws from JLCPCB's.
- **A JLCPCB number that begins with `C99`,** at a few cents and never in stock, is a place for a part that the customer sends in. It is not for sale.
- **The same name, another chip.** A seller lists its own part as "ICM-42688-P(TOKMAS)". Check maker and number, not the name: [look-alikes](../../wiki/components/sensors/imu.md#look-alike-chips).
- **KiCad's XML writes a pin's name with its number** (`IO0_27`), so a check that compares names must strip it.
- **Scripts that read web pages break when the page changes.** Compare one number with the page by eye before trusting a run.
- **pcbnew scripts have traps of their own:** [references/pcbnew.md](references/pcbnew.md), before writing one.

## Checks

Every script but the last has a `--self-test`; run them after changing one or after a KiCad update.

## Related

- [pcb-freeze-gate](../pcb-freeze-gate/SKILL.md), [pcb-esp32-board](../pcb-esp32-board/SKILL.md), [pcb-design-review](../pcb-design-review/SKILL.md),
  [pcb-kicad-mcp](../pcb-kicad-mcp/SKILL.md), [pcb-datasheets](../pcb-datasheets/SKILL.md)
- [Make a circuit board with AI](../../wiki/build-with-ai/pcb-design/README.md), and the
  [faults that pass DRC](../../wiki/build-with-ai/pcb-design/steps.md#faults-to-look-for)
