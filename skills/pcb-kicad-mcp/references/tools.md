# The server's tools, one by one

What each did on a private board with Copperpour 0.16.1 to 0.18.0 and Konnect 0.13.0 on KiCad 10.0.8 (2026-11 to 2026-12). Newer
versions may differ: try on a copy.

## What KiCad 10's own API allows

- Live, on an open board: items, zones, moves, saves, the title block, nets.
- **No command for design rules or the size lists.** They live in the `.kicad_pro`, so a tool edits that file and KiCad must be
  closed.
- **The stack-up has a command that KiCad 10 does not carry out.** Set it on a closed board, or in Board Setup.
- **None for schematics at all:** those tools edit the files.

## Schematics

- **`batch_edit_schematic_components`** sets values, footprints and properties of many parts in one write, a sheet a call.
- **`edit_schematic_component`** sets the datasheet, renames a reference, moves the Reference and Value texts, and in Copperpour
  the flags for BOM, "do not populate" and board.
- **Moving or turning a part leaves its wires and labels behind.** Delete them first by UUID, move, then draw them again, and read
  the pins back.
- **A pin placed on a label joins its net.** To put a part into a wired line, delete the label first.
- **`add_power_symbol` numbers by sheet,** so references repeat across sheets. ERC passes that; the BOM export complains.
- **`create_symbol` does not check that pin names miss each other.** Render every new symbol. `update_symbols_from_library` answered
  "no pins moved" when two had: read the positions back.
- **A library symbol changed after placement stays old in the sheet** until `update_symbols_from_library`.
- **`replace_component` on a power symbol keeps its Value, and the Value names the net.** After a swap from 3.3 V to 5 V the pins
  stayed on 3.3 V.
- **`connect_to_net` upward writes a level label** that runs into its neighbour: turn it.
- **A junction can outlive its wires.** Only the picture shows it.
- **A text's angle is relative to its symbol,** and its side comes from the library and flips with a mirror.
- **The first edit by a newer version may rewrite a whole sheet's layout.** Judge it by the netlist, not by the size of the diff.

## Footprints

- **`create_footprint`** draws rectangles, ovals, circles and rounded rectangles, and round drills only. Its outlines are generic:
  replace the silkscreen and courtyard with `set_footprint_graphics`.
- A pad with no number on the paste or mask layer alone is a stencil or mask window.
- **`edit_footprint_pad` with `match_all`** sets the zone joint of an exposed pad and all its vias at once.
- **`import_jlcpcb_part`** can fetch a missing footprint into a scratch project. Check it against the maker's drawing.
- **`update_footprints_from_library`** refuses a footprint that holds a zone, and misses a polygon's closing point. KiCad's own
  command does both.

## From schematic to board

- **`update_pcb_from_schematic`** works only on the open board. Its dry run lists every pad's net. It also gives every other footprint
  its sheet data, as KiCad does.
- **A renamed footprint** was refused by 0.16.1 and is replaced in place from 0.17.0.
- **The board's local nets carry the sheet's path** (`/camera/3v3`); global labels do not. Map them before comparing.

## Placement

- **`set_component_placements`** moves many parts as one undo step; angles are anticlockwise.
- **Leave parts that do not move out of the batch.** Each one sent is rewritten a little: a silkscreen polygon loses its closing point,
  a keep-out takes default settings.
- **On a closed board it skips its copper check** and says so.

## Copper

- **`apply_copper`** lays straight tracks and through vias, and each can be read back by UUID.
- **A via is stored on the net of the copper it lands in,** unless a track of its own net in the same call touches it. Send each via
  with its tracks. For many vias at once, add a rule area that keeps pours out, lay them, then remove it.
- **`add_zone`** takes the name, joint, clearance and width, and fills. `refill_zones` sits in the export set.
- **`add_rule_area`** (from 0.17.0) draws a keep-out on an open board. On older versions, use custom rules by the holes' names.
- **Deleting by UUID is quick and safe:** 720 deletions in one session without a failure.

## Rules and texts

- **`set_custom_rule`** writes the rules file only after KiCad has loaded it on a copy. It cannot write zone joints or allowed mask
  bridges: those go through Board Setup.
- **`set_design_rules`** maps the via drill to the smallest through hole of any kind, pads too.
- **`edit_footprint_field`** moves one reference a call. The box it reports is the text's cell, larger than its strokes.
