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

From drawing, placing and routing a private four-layer controller of 230 to 270 parts (2026-11 to 2026-12) with Konnect 0.13.0
and Copperpour 0.16.1 to 0.18.0 on KiCad 10.0.8. Install: [mcp/copperpour.md](../../mcp/copperpour.md).

## When to use

- Any edit of a KiCad file by an agent. **Never edit a `.kicad_*` file as text.**
- A tool says success and the board says otherwise.

## Quick start

1. `check-kicad.py` ends with `ready` ([health check](../../mcp/copperpour.md#health-check)).
2. The board is open in the first KiCad process. Schematic tools want the schematic closed.
3. Load the toolset you need (`list_toolboxes`, `load_toolset`; `find_tools` from 0.18.0). A tool that seems missing is
   usually in a set that is not loaded.

## Workflow

1. **Try it on a copy** of the project folder, with KiCad closed for that copy.
2. **Dry-run** the real edit. Read what it plans, and what it says it cannot carry over (`not_carried`).
3. **Apply** with the plan's revision. One call is one undo step.
4. **Read back** by reference or UUID, then save.
5. **Prove it:** [compare the netlists](../pcb-kicad-checks/SKILL.md#workflow-prove-an-edit), ERC or DRC, and
   `check-placed-footprints.py` after anything that adds or moves a footprint.
6. **Look at it.** The agent does not see its own drawing: export the sheet as PDF or SVG and read the picture.

Let the person do what the tools cannot, from a short checklist, and check it afterwards.

## Traps

The ones that cost most. More, by tool: [references/tools.md](references/tools.md).

- **KiCad's API drops parts of a footprint.** Bringing 230 footprints onto a board lost an antenna keep-out and some solid pad
  joints on four of them, and DRC flagged only two. The cure is KiCad's own Tools, Update Footprints from Library.
- **With KiCad closed, moving a footprint leaves its keep-out behind** (0.16.1 to 0.21.1). Move parts on the open board, or run
  DRC and `check-placed-footprints.py` straight after.
- **After a flip, the copper check may look at the wrong side.** It tested a bottom pad on the top layer and reported six clashes
  that did not exist; the bottom was not checked at all. Compare its `coverage.layers` with the pads' own layers.
- **After filling zones KiCad is busy for seconds** and the next calls fail (`AS_BUSY`). Look at what exists before trying again.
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
