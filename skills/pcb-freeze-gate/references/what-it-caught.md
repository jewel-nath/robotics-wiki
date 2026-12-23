# What each step caught

From two private robot controllers, 2026: an earlier one with a microcontroller and four brushed motors, and a later one of 215 to
230 parts with an ESP32-S3 module. All on the desk; neither was manufactured.

## Sourcing (step 4)

Five faults on the first board would each have made it dead or impossible to build, and each changed a footprint:

| Fault | What it was |
|---|---|
| Stock | the exact 2 mΩ four-terminal shunt had 51 in stock. Kelvin sensing was kept and the value moved, which cost the firmware one constant |
| Package | a bulk capacitor drawn 10 × 10 mm; every stocked one is 8 × 10 |
| Ratings swapped | an inductor's Irms and Isat. The rule: Isat above the converter's peak limit |
| Wrong land | a switch drawn 3.5 mm wide was a 5.1 mm part |
| The check put off for later | a reverse-protection transistor of 65 mΩ in the whole board's ground return: 9.4 W at a 12 A stall, and 780 mV of ground shift in the battery reading |

On the second board, 91 lines and 208 parts: the same classes again, 42 extended part types against the 25 assumed in the cost, and
three good lines that LCSC's stock alone would have failed.

**Applying the changes found more:** a merged capacitor line had changed from X7R to X5R, not only in value; and a current limit
reached 2.01 A against a 2.0 A connector once the supply's own tolerance was counted.

### Looking up parts by script

[JLCSearch](https://jlcsearch.tscircuit.com) (tscircuit, unofficial) is a free JSON service for JLCPCB's catalogue:

```bash
curl -s "https://jlcsearch.tscircuit.com/api/search?q=C2913202&limit=5"
curl -s "https://jlcsearch.tscircuit.com/resistors/list.json?package=0402&resistance=10000"
```

- **Filters take plain numbers.** `resistance=10k` returned only 10 Ω parts. Check the value in every row.
- **An empty answer is not "not stocked".** Its text search was down for weeks. Ask by the C number, or read the part's own page.
- **Its stock can be weeks old.** `lcsc-bom-check.py` reads the live figures.
- **Clones come first:** for one TDK chip, others' copies had thousands in stock and the real part five. Read the maker.

## Ratings (step 5)

Seven changes that ERC, the label check and the sourcing audit had all passed. The four of general use:

- **On USB alone only the 3.3 V regulator ran,** and a pull-up from it held the 5 V regulator's "power good" pin above its own
  supply, which the maker forbids.
- **A battery divider held an ADC pin at 2.3 V with the chip off,** above its limit. Moving the divider to the switched rail looked
  enough and was not: the rail's 250 to 370 µF kept it up after the 3.3 V had gone. A transistor with its gate on the chip's own
  supply settles it.
- **An unpowered device on a shared bus holds the bus.** A plug-in board with pull-ups to its dead supply dragged I²C to about 1 V,
  and the chip that would switch its power on sat on that bus. A buffer that is off with the port breaks the loop; its port-side
  pull-ups go to the switched rail.
- **A safety promise needs the netlist.** The document promised series resistors and clamps on every signal leaving the board; two
  lines had neither.

## Footprints (step 6)

- **Polarity marks are part of the land.** KiCad's XT30 prints a minus where the schematic had the plus.
- **An exposed pad's net comes from the pin table.** One chip's pad must float; a ready-made "thermal vias" footprint would have
  tied it to ground and defeated the reverse protection.
- **Makers' drawings have slips:** a stencil said 82 % and its sizes gave 90 %; one drawing was not to scale.
- **A sensor's land may differ from KiCad's.** ST's notes for its motion sensors: each land is the terminal plus 0.1 mm each way,
  paste on 70 to 90 %, no ground pour between the lands, screw holes more than 2 mm away, no track under the part.

## Before the layout

- **Count the area, do not estimate it:** 3,745 mm² of parts against 2,500 by hand.
- **An ESP32-S3-WROOM-1's courtyard holds its antenna keep-out:** 1,008 of 1,402 mm². Count it only if the antenna stays over the
  board.
- **Look below the antenna too.** A battery 14 mm under it is as near as one beside it. Espressif gives 15 mm for the housing round
  a PCB antenna.
- **Heights come from the real parts.** KiCad had no 3D model for 20 of 43 footprints.

## Drawing (step 3, and after)

- **59 texts** lay on another text or under a wire on a schematic that ERC, the labels and the tool's own overlap check had passed.
- **A clean board from an agent still held a short between two valid nets.** Compare each chip's pins with its datasheet, one by one.

## Layout (step 7)

- **Solid ground pads on small parts make them stand up in the oven.** Thermal spokes set by a custom rule cured 58 of 64, and a
  rule for the whole pour would have starved 13 thermal vias. Try such a rule on a copy with KiCad's own filler.
- **Custom rules are invisible** on the canvas and to an outside router. Run DRC after any router.
