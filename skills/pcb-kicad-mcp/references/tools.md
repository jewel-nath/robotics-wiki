# The server's tools, one by one

What each did on a private board on KiCad 10.0.8, with Konnect 0.13.0 and Copperpour 0.16.1 to 0.18.0 (2026-11 to 2026-12), then with
Copperpour 0.21.1 (2026-12-23 and 24). Lines that name 0.21.1 were seen on it. Not every other line was tried on it, so try on a copy.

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

## Footprints and libraries

- **`create_footprint`** draws rectangles, ovals, circles and rounded rectangles, and round drills only. Its outlines are generic:
  replace the silkscreen and courtyard with `set_footprint_graphics`.
- A pad with no number on the paste or mask layer alone is a stencil or mask window.
- **`edit_footprint_pad` with `match_all`** sets the zone joint of an exposed pad and all its vias at once.
- **`import_jlcpcb_part`** can fetch a missing footprint into a scratch project. Check it against the maker's drawing.
- **`update_footprints_from_library`** clears a `lib_footprint_mismatch` that shows no difference (0.21.1). The cause can be a
  pin-1 triangle saved without its repeated last point. The part keeps its place, nets and texts. 0.17.0 and 0.18.0 called such a
  part unchanged, and 0.17.0 refused a footprint that holds a zone: there, KiCad's own command does both.
- **`upgrade_library`** only reports until it gets `dry_run: false` (0.21.1).

## From schematic to board

- **`update_pcb_from_schematic`** works only on the open board. Its dry run lists every pad's net. It also gives every other footprint
  its sheet data, as KiCad does.
- **A renamed footprint** was refused by 0.16.1 and is replaced in place from 0.17.0.
- **The board's local nets carry the sheet's path** (`/camera/3v3`); global labels do not. Map them before comparing.

## Placement

- **`set_component_placements`** moves many parts as one undo step; angles are anticlockwise.
- **Leave parts that do not move out of the batch.** Up to 0.18.0 each one sent was rewritten a little: a silkscreen polygon lost its
  closing point, a keep-out took default settings. 0.21.1 placed 39 parts without a new mismatch in DRC.
- **On a closed board it skips its copper check** and says so.

## Copper

- **`apply_copper`** lays straight tracks and through vias, and each can be read back by UUID.
- **A via is stored on the net of the copper it lands in,** unless a track of its own net in the same call touches it. Send each via
  with its tracks. For many vias at once, add a rule area that keeps pours out, lay them, then remove it.
- **A via that only touches the edge of a zone counts as joined,** and DRC stays silent. Check that it really overlaps the copper,
  or give it a track.
- **Stitching vias make holes in a supply plane on an inner layer.** Compute the plane's narrow sections again after stitching, and
  keep the vias out of them.
- **`add_zone`** takes the name, joint, clearance and width, and fills. `refill_zones` sits in the export set.
- **`add_rule_area`** (from 0.17.0) draws a keep-out on an open board. On older versions, use custom rules by the holes' names.
- **Deleting by UUID is quick and safe:** 720 deletions in one session without a failure. `delete_routing` (from 0.20.0) takes a
  list: 206 tracks and vias went in one step (0.21.1).

## Rules and texts

- **`set_custom_rule`** writes the rules file only after KiCad has loaded it on a copy. It cannot write zone joints or allowed mask
  bridges: those go through Board Setup.
- **`rename_project`** leaves the `.kicad_dru` file under its old name, and KiCad then drops the custom rules without a word
  (0.21.1). One board went from 0 to 24 DRC violations. Rename that file by hand.
- **`set_design_rules`** maps the via drill to the smallest through hole of any kind, pads too.
- **`edit_footprint_field`** moves one reference a call. The box it reports is the text's cell, larger than its strokes.
- **Write `${REVISION}` and `${ISSUE_DATE}` in the board's texts,** so the printing follows the board's title block
  (`set_board_title_block`).
