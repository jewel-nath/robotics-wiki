---
name: pcb-kicad-mcp
description: >-
  Edit a KiCad 10 schematic or board through the Copperpour (or Konnect) MCP server without damaging it: try each change
  on a copy, dry-run, apply, read back, and prove it with the netlist and DRC. Holds the traps of its schematic,
  footprint, placement and copper tools. Use before any copperpour or konnect MCP call that writes, when KiCad's API does
  not answer, when a tool reports success but the board looks wrong, or when a footprint lost its keep-out.
license: Apache-2.0
metadata:
  sources: [copperpour, konnect, kicad]
  evidence: built
  last_verified: 2026-12-23
---

# Working on a KiCad board through its MCP server

From a private four-layer controller on KiCad 10.0.8. It was drawn, placed and routed at 230 to 270 parts with Konnect 0.13.0 and
Copperpour 0.16.1 to 0.18.0 (2026-11 to 2026-12). Copperpour 0.21.1 then finished its layout (2026-12-23 and 24): 294 parts, 1,678
tracks, 616 vias and 47 zones, keep-outs included. Install: [mcp/copperpour.md](../../mcp/copperpour.md).

## When to use

- Any edit of a KiCad file by an agent. **Never edit a `.kicad_*` file as text.**
- A tool says success and the board says otherwise.

## Before use

Check that one source, in the wiki's folder, two levels above this skill's own:

```bash
uv run tools/check_sources.py --before-use copperpour
```

Nothing new: go on. A newer version: read its release notes, say what changed, and stay on the version tested here until somebody has
tried the new one. No network: say that it was not checked.
Without the wiki's folder, compare [its releases](https://github.com/Copperpour/Copperpour/releases) with the version above.

## Quick start

1. `check-kicad.py` ends with `ready` ([health check](../../mcp/copperpour.md#health-check)).
2. The board is open in the first KiCad process. Schematic tools want the schematic closed.
3. Load the toolset you need: `find_tools` (from 0.18.0) names the set a tool is in, `list_toolboxes` lists every set, and
   `load_toolset` takes one or several. A tool that seems missing is usually in a set that is not loaded.

## Workflow

1. **Try it on a copy** of the project in a folder of its own, with KiCad closed for that copy. With another board's schematic in
   a folder above it, schematic edits are refused (`Cannot establish unique project ownership`).
2. **Dry-run** the real edit. Read what it plans, and what it leaves out: `skipped_footprints` in 0.21.1, `not_carried` in older
   versions.
3. **Apply** with the plan's revision. One call is one undo step.
4. **Read back** by reference or UUID, then save.
5. **Prove it:** [compare the netlists](../pcb-kicad-checks/SKILL.md#workflow-prove-an-edit), ERC or DRC, and
   `check-placed-footprints.py` after anything that adds or moves a footprint.
6. **Look at it.** The agent does not see its own drawing: export the sheet as PDF or SVG and read the picture.

Let the person do what the tools cannot, from a short checklist, and check it afterwards.

## Workflow: a whole layout

This order finished the layout with 0.21.1, one call at a time. The schematic, the library and the design rules were changed
before it, with KiCad closed. One `load_toolset` call loads every set it needs:

```json
{"name": ["verification", "sch_export", "pcb_components", "pcb_copper", "pcb_board", "pcb_rule_areas", "pcb_text", "pcb_export"]}
```

1. `open_board` opens the board in KiCad.
2. `update_pcb_from_schematic`: dry run, then apply.
3. `set_component_placements`, then `flip_component`. A part that lands on copper which step 4 removes needs
   `allow_copper_conflicts: true`.
4. `delete_routing` for the old tracks and vias: dry run, then apply.
5. `apply_copper`: dry run, then apply with the plan's revision. 280 tracks and 217 vias went in as one step.
6. `delete_zone`, `add_rule_area`, `add_zone`. Wait for KiCad after each ([traps](#traps)).
7. `update_footprints_from_library` for the footprints that changed: dry run, then apply.
8. The texts: `add_board_text`, `edit_footprint_field`.
9. `refill_zones`, then `save_project`.

## Traps

The ones that cost most. More, by tool: [references/tools.md](references/tools.md).

- **Older versions lose parts of a footprint on the way to the board.** With 0.16.1, 4 of 230 footprints lost an antenna keep-out
  or solid pad joints, and DRC flagged only two. 0.19 and 0.20 carry both (release notes), and on the board finished with 0.21.1
  none of the 205 front parts differed from the library. Run `check-placed-footprints.py` all the same. The cure is KiCad's own
  Tools, Update Footprints from Library.
- **With KiCad closed, moving a footprint leaves its keep-out behind** (0.16.1 to 0.21.1;
  [fixed](https://github.com/Copperpour/Copperpour/issues/1754) after that release). Move parts on the open board, or run DRC and
  `check-placed-footprints.py` straight after.
- **Place a part first, then flip it.** `flip_component` checks the copper where the part stands: two parts flipped before their
  move were refused, for tracks at their old places. After a flip, `set_component_placements` can refuse the part until the board
  is saved and reopened, because KiCad still answers with its old outline (0.21.1). In 0.18.0 the copper check looked at the wrong
  side of a flipped part: there, compare `coverage.layers` with the pads' own layers.
- **After each `add_zone` or `refill_zones` KiCad is busy filling.** The next call is refused (`plan_blocked`, `AS_BUSY`) and
  changes nothing: wait until `list_zones` answers, then go on. After any other failure, look at what exists before trying again.
  Repeat only a refill, a save, or a refused zone; never an `apply_copper` or a delete that may have run.
- **An open KiCad writes its own copy over the project's settings.** Set design rules with KiCad closed.
- **An agent that builds a schematic cannot see it.** Ask for one sheet a run, wires inside a block and labels only where a net
  leaves it, then check every part's pins in the netlist against the specification.

## Checks

- Netlist, ERC and DRC before and after every batch.
- `check-placed-footprints.py` finds 0 differences before anything is exported.
- Compare a trial with the board by poses and checks, not by file: the closed-file path writes text angles differently from KiCad.

## Related

- [pcb-kicad-checks](../pcb-kicad-checks/SKILL.md), [pcb-freeze-gate](../pcb-freeze-gate/SKILL.md)
