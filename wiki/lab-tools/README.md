# Lab Tools

What stays on the bench. Each tool has a cheap pick and a better one, with the few figures that decide, today's price, and when to take
which. A set names everything that one job needs, and what it costs together.

<!-- index:start -->
## Sets

| Set | What it is for | Tools | Budget | Good | Pro |
|---|---|---|---|---|---|
| [A first soldering bench](sets/first-soldering-bench/README.md) | Everything to solder a first kit and the wires of a small robot, and to check the result | 10 | $211.52, 2026-12-25 | $516.67, 2026-12-25 | $1,600.21, 2026-12-25 |
| [Build an SO-101 arm](sets/build-an-so-101/README.md) | Print the parts of the arm, screw in its servos and fix it to the table | 6 | $444.38, 2026-12-25 | $696.08, 2026-12-25 | $1,151.07, 2026-12-25 |
| [Put SMD parts on a board](sets/smd-parts-on-a-board/README.md) | Solder small parts onto a board of your own, and see whether each joint is good | 11 | $533.10, 2026-12-25 | $1,459.76, 2026-12-25 | $2,521.75, 2026-12-25 |
| [Build a battery pack](sets/build-a-battery-pack/README.md) | Sort lithium cells, join them, and charge the pack for the first time | 11 | $397.89, 2026-12-25 | $641.54, 2026-12-25 | $1,252.03, 2026-12-25 |
| [Test a motor](sets/test-a-motor/README.md) | Let a motor run on the table and see its speed, current, signals and heat | 10 | $555.58, 2026-12-25 | $1,699.35, 2026-12-25 | $2,614.24, 2026-12-25 |

A sum is added up from the prices of its picks, without shipping and tax, each read on its day. Where a tool has no pick of a level, the nearest cheaper one counts, or else the next dearer one.

## All tools

| Folder | About | Tools, with their number of models | Models | Pages |
|---|---|---|---|---|
| [Measuring](measuring/README.md) | show what a circuit does, feed it, and talk to its chips | [Multimeter](measuring/README.md#multimeter) 3, [USB-C power meter](measuring/README.md#usb-c-power-meter) 2, [DC power supply](measuring/README.md#dc-power-supply) 2, [Oscilloscope](measuring/README.md#oscilloscope) 2, [Logic analyser](measuring/README.md#logic-analyser) 3, [USB-to-UART adapter](measuring/README.md#usb-to-uart-adapter) 2, [JTAG/SWD debugger](measuring/README.md#jtagswd-debugger) 2, [Component kit](measuring/README.md#component-kit) 2, [Breadboard and jumper wires](measuring/README.md#breadboard-and-jumper-wires) 4, [Battery charger](measuring/README.md#battery-charger) 3, [Battery spot welder](measuring/README.md#battery-spot-welder) 2, [Servo and motor tester](measuring/README.md#servo-and-motor-tester) 2 | 29 | 6 |
| [Soldering](soldering/README.md) | join parts to boards and wires, and take them off again | [Soldering station](soldering/README.md#soldering-station) 2, [Solder, flux and wick](soldering/README.md#solder-flux-and-wick) 6, [PCB holder](soldering/README.md#pcb-holder) 3, [Fume extractor](soldering/README.md#fume-extractor) 2, [Hot air station](soldering/README.md#hot-air-station) 2, [Hot plate](soldering/README.md#hot-plate) 1, [Digital microscope](soldering/README.md#digital-microscope) 2, [ESD mat and strap](soldering/README.md#esd-mat-and-strap) 3 | 21 | 3 |
| [Wiring](wiring/README.md) | strip, join and protect wires | [Wire stripper](wiring/README.md#wire-stripper) 2, [Crimping tool](wiring/README.md#crimping-tool) 2, [Heat gun](wiring/README.md#heat-gun) 2, [Heat-shrink set](wiring/README.md#heat-shrink-set) 2 | 8 | 1 |
| [Hand tools](hand-tools/README.md) | cut, grip, turn, drill and measure by hand | [Cutters, pliers and tweezers](hand-tools/README.md#cutters-pliers-and-tweezers) 5, [Precision screwdrivers](hand-tools/README.md#precision-screwdrivers) 2, [Metric hex keys](hand-tools/README.md#metric-hex-keys) 2, [Caliper](hand-tools/README.md#caliper) 2, [Clamps](hand-tools/README.md#clamps) 2 | 13 | 0 |
| [3D printing](3d-printing/README.md) | make parts from plastic, with what the machines use up | [Enclosed FDM printer](3d-printing/README.md#enclosed-fdm-printer) 2, [PLA](3d-printing/README.md#pla) 2 | 4 | 1 |
| [PCB assembly](pcb-assembly/README.md) | put small parts on a board and check it | [Solder paste](pcb-assembly/README.md#solder-paste) 2 | 2 | 0 |
| [Testing](testing/README.md) | try motors, batteries and whole robots, and measure them | [Battery capacity tester](testing/README.md#battery-capacity-tester) 2, [Cell resistance tester](testing/README.md#cell-resistance-tester) 1, [Tachometer](testing/README.md#tachometer) 1, [Thermal camera](testing/README.md#thermal-camera) 3 | 7 | 2 |
| [Safety](safety/README.md) | protect eyes, lungs, hands and the room | [Safety glasses](safety/README.md#safety-glasses) 2, [LiPo bag](safety/README.md#lipo-bag) 3, [Gloves](safety/README.md#gloves) 2, [Lithium battery extinguisher](safety/README.md#lithium-battery-extinguisher) 1 | 8 | 2 |
<!-- index:end -->

## Budget, good or pro?

- **Budget** is enough to begin with. **Good** is for years on a bench at home or in a school. **Pro** is for daily work, and where a mistake
  costs more than the tool.
- **Pay more where it protects you or the robot:** glasses, clean air, a multimeter for the mains, a supply with a current limit. Cutters,
  pliers and tweezers may be cheap at first. This is the wiki's own advice.
- **Mains voltage:** some irons, heat guns and hot air stations are made for 110 or 120 V only. The note of the row says so. Buy the version for the sockets in
  your country, not an adapter for the plug.

## Something else you look for?

| You look for | It is in |
|---|---|
| USB adapters for [CAN](../components/communication/can.md) and [RS485](../components/communication/rs485.md) | the components, because they often stay in the robot |
| [Gamepads](../components/displays-audio/button-gamepad.md) to drive a robot by hand | the components |
| [Heat-set inserts, screws and nuts](../components/mechanical/frame-fastener.md) | the components |
| MCP servers that let an AI agent use an oscilloscope or a logic analyser | the [AI toolbox](../build-with-ai/ai-toolbox/README.md#test-instruments) |

## How these lists are kept

- The folders, the kinds of tool and the three levels: `tool_folders`, `tool_kinds` and `pick_levels` in [tools/words.yaml](../../tools/words.yaml).
- The picks: `models.yaml` in each folder, one row for each. The sets: [sets.yaml](sets.yaml). The fields are in
  [docs/frontmatter.md](../../docs/frontmatter.md#lab-tools).
- A page is written only where a reader must choose, or can get hurt. Template: [templates/lab-tool.md](../../templates/lab-tool.md).
- The makers: [sources/makers.yaml](../../sources/makers.yaml). A new company gets its entry there first.
