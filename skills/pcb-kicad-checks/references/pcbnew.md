# pcbnew scripts: running them, and what makes one pass or count wrong

From checking and trial-routing a private four-layer controller with KiCad 10.0.8 on Windows, 2026-11 to 2026-12. The
scripts read the real board and write only to a scratch copy; the real one changes through KiCad or its
[MCP server](../../pcb-kicad-mcp/SKILL.md).

## Running

- **KiCad's own Python carries pcbnew:** `"C:/Program Files/KiCad/10.0/bin/python.exe" script.py BOARD`.
- **Call `b.BuildConnectivity()`** after `pcbnew.LoadBoard(path)` and before any question about connections.
- **Give long runs a time limit and `python -u`.** A failed assertion can open a hidden dialog and wait for ever with no CPU and
  no output. `SHAPE_POLY_SET.SquaredDistance(point, True)` does that; use `False`, or measure to the outline's points.
- **Git Bash changes arguments that start with `/`,** so a net such as `/power/sense` arrives as a Windows path, matches
  nothing and prints an empty net. Set `MSYS2_ARG_CONV_EXCL="*"` for that call.
- **An empty log is not a hung run:** a script writing to a file shows nothing until it ends.

## Counting connections

- **A pad is not its reference and number.** Connectors repeat pad numbers: two pads called `MP` merged into one, and GND was
  counted as 24 pieces instead of 26. Key pads by UUID.
- **`GetConnectedItems` returns the whole net's copper, not what touches.** For one sense track it gave 101 items; three touch
  it. To ask what a track touches, compare shapes layer by layer:

  ```python
  for layer in item.GetLayerSet().CuStack():
      s = item.GetEffectiveShape(layer)
      touching = [y for y in same_net_items if y.IsOnLayer(layer) and y.GetEffectiveShape(layer).Collide(s, 0)]
  ```

  Do the same with each zone's `GetFilledPolysList(layer)`, after the zones were filled. It found a supply branch joined
  to the end of a sense line, which DRC had passed.
- **A pin left open has a net of its own** on the real board (`unconnected-(...)`), and none on a board placed by script.

## Copper that carries current

- **A through via cuts every plane it crosses, and DRC passes it.** New vias narrowed a strip from 4.47 to 4.00 mm, under the
  4.45 mm its current needed. Keep vias out of zones sized for current, or measure each one's narrowest cut afterwards.
- **A thin lane across a plane costs far more than its width.** A 0.25 mm lane across a 6 A flow took the temperature rise from
  10 to 15 °C while the narrowest cut hardly moved. Compute the heat, not only the width.

## Trials on a scratch copy

- **`SaveBoard` rewrites the `.kicad_pro` beside it with default rules.** DRC then reported 36 false errors. Copy the project's
  `.kicad_pro` and `.kicad_dru` back after every save.
- **It does not refill zones,** and `kicad-cli pcb drc --refill-zones` fills only for its own check unless you add
  `--save-board`.
- **Take `fp-lib-table` and the `.pretty` folders along,** or DRC adds a library warning for every part.
- **Leave out `.history` and the `~*.lck` files:** the first holds read-only files that block deletion, the second make an MCP
  server refuse the copy.
- **`board.Remove(item)` breaks later calls** (`SwigPyObject has no attribute ...`). Collect the items first and use
  `board.Delete(item)`.
- **To make a script-placed board pass schematic parity,** set on each footprint: `SetFPID` with the library's name,
  `SetPath` from the netlist's sheet and part stamps, the fields (hidden), and each pad's net.
- **Check where pad 1 lands** after turning a part; do not assume it from the angle.
- **`pcbnew.FromMM` refuses a numpy number:** wrap it in `float()`.
- **Compare the finished board with the trial** item by item: tracks, vias, zone outlines, fills, pads with their nets. When they
  are equal, every check made on the trial holds for the board.

## Placing and routing by script

- **A free courtyard is not free copper.** Ten parts that fitted by courtyard gave 24 clearance errors on a pour. Test both.
- **A raster that marks cells by their centres loses up to a cell at each edge.** Grow the walls by one cell more than the rule.
- **A pad's `GetSize()` is in the footprint's frame.** Use `GetBoundingBox()` or the effective shape for a turned part.
- **What a grid router needed before its output passed:** aim at its own copper, not at any copper of the net; count its own new
  tracks as walls for later vias; never two vias in a row; keep out of ground pours on the outer layers.
- **Same-net copper that must stay apart,** such as a sense line, is no wall to a router. Move it to a temporary net on the copy.
- **Two zones of one net at the same priority that overlap** are a DRC error. Give one a higher priority.
- **A rule area that keeps pours out** is `SetIsRuleArea(True)` with `SetDoNotAllowZoneFills(True)`. Check it after filling.

## Reading fills

- **A saved fill has no holes to count:** they are cut open. Copy it and call `Unfracture()` first.
- **Read how a pad joins a pour just outside the pad,** never at its centre: thermal spokes are drawn from the centre.

## Texts

- **A text's bounding box is far larger than its strokes** (1.7 × 4.1 mm against 1.15 × 3.6). Measure with
  `GetEffectiveShape`.
- **Clear is not readable.** A label can keep every clearance and still sit on the neighbour. Ask that it lies on no part and is
  nearest its own.

## Renders

- **`kicad-cli pcb render --pan` moves the board, not the camera.** Take a test shot before framing a close-up.
- **A part whose 3D model is missing** can be shown with a stand-in: copy the models used into a scratch folder, put a plain
  STEP at the missing path, and point `KICAD10_3DMODEL_DIR` there.

## What such checks do not cover

A geometric pass says that copper touches or keeps apart. It does not say that a return path is good, that a strip carries
its current, or that a part is the right one.
