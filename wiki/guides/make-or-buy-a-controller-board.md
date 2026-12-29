---
type: guide
name: Make or buy a controller board
summary: Whether a robot or gadget should run on a ready board, on a carrier board you solder yourself or on a factory-assembled board of your own, with prices for 5, 100 and 500 pieces, JLCPCB's assembly fees explained, which ESP32 modules rule out the cheap assembly, and what makes an order dear.
tags: [esp32]
keywords: [pcb, pcba, assembly, jlcpcb, lcsc, cost, carrier-board, esp32-s3, module, bare-chip, economic-pcba, standard-pcba, prototype, small-batch, make-or-buy]
question: Should I buy a ready controller board or make my own, and what does my own cost?
options: ["development board and modules on wires", "ready robot board", "ready gadget board with screen and battery", "carrier board you solder yourself", "own board, factory-assembled"]
recommendation: "Buy for the first robot, and for any gadget with a screen, battery and case. A two-layer carrier board under 100 x 100 mm, with sockets for ready modules, for one to ten robots. A factory-assembled board of your own when you need a shape, connectors or protection nobody sells, or from some tens of robots: about $27-31 each at 5 pieces and $11 at 100 for a small two-motor controller, before shipping and import tax. JLCPCB's cheap Economic assembly takes the ESP32-C3-WROOM-02, but no ESP32-S3 module."
evidence: researched
last_verified: 2026-12-24
---

# Make or buy a controller board

For builders who wonder whether it is time for a board of their own. All prices are in USD, without shipping and import
tax, read on 2026-12-24. JLCPCB is the example because it publishes its fees and its part prices; other assemblers
charge for the same things. "Computed" means worked out here from those published prices.

## Short answer

- **First robot: buy.** A development board costs $5.49 to $19.95 [1][2][3], and a ready robot board with drivers for
  two motors with encoders, an IMU, a lidar plug and a servo bus $27.99 [4].
- **One to ten robots: a carrier board.** Your own simple board with sockets for the modules you already use. Five bare
  boards cost $2 up to 100 × 100 mm [5], and you solder the sockets. A dead module is swapped by hand.
- **Your own assembled board** pays when you need a shape, connectors or protection that nobody sells, or from some tens
  of robots. A small two-motor controller comes to **$27 to $31 each at 5 pieces, $11 at 100 and $9 at 500** (computed).
- **Do not make a gadget with a screen, battery and case to save money.** The ready ones are made by the thousand:
  $17.97 with touch, two microphones, speaker, IMU, a 1000 mAh cell and a case [6].
- **Count two or three rounds.** A mistake costs the whole order again, so order five, test them, and only then order
  more.

## What decides it

- **Does a mass-made board already do the job?** Then you pay for its design once, and it is hard to beat. Robots need
  odd connectors and strong drivers, so ready boards fit less well and cost more, and your own pays sooner.
- **The number of robots.** About $60 to $170 of an order is paid once, whether it is for two boards or fifty. That is
  most of the price of a prototype.
- **Where it will live.** Loose wires come off a robot that drives. A carrier board solves that for the price of a meal.
- **Who can lay out a board.** Power, antenna and motor currents go wrong first. For an ESP32-S3 start from
  [Espressif's rules](../../skills/pcb-esp32-board/SKILL.md), and before any order go through
  [the freeze gate](../../skills/pcb-freeze-gate/SKILL.md). An AI agent can draw much of it:
  [Make a circuit board with AI](../build-with-ai/pcb-design/README.md), with [its steps](../build-with-ai/pcb-design/steps.md).

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| Development board and modules on wires | $5.49 (ESP32-S3-Zero) [1], $6.74 ([XIAO ESP32-S3](../components/microcontrollers/seeed-xiao.md)) [2], $19.95 (DevKitC-1) [3], plus modules | today, and every part can be changed | wires work loose; bulky | proving that the circuit works |
| Ready robot board | $27.99, for example Waveshare's General Driver: two motors with encoders, 9-axis IMU, serial servo bus, lidar plug, 7 to 13 V [4] | tested, with example code; [five compared](../components/microcontrollers/robot-control-boards.md) | its connectors and currents are fixed; some still carry the classic ESP32 | a small two-wheeled robot or a servo arm |
| Ready gadget board | $17.97 to $18.99 with screen, touch, microphones, speaker, IMU, battery and case [6] | nothing to design | hardly a free pin | faces, voice, remote controls |
| Carrier board, soldered by you | five bare boards: $2.00 with two layers, $8.00 with four, up to 100 × 100 mm [5]; sockets and modules on top | no assembly fee, no antenna to design, easy to repair | large and tall; an evening of soldering for each | one to ten robots |
| Own board, assembled by a factory | the example below | small and strong; every connector where you want it | weeks for each round; a mistake costs the order | shape, protection, or tens of robots |

## What an assembled board costs

**The example (computed):** 100 × 100 mm, four layers, an ESP32-S3 module, a driver for two motors, an IMU, power from a
battery, eight cable connectors and two pin rows. That is 17 different parts placed by machine with 209 joints, and 34
joints soldered by hand.

| For each board | 5 boards | 100 boards | 500 boards |
|---|---|---|---|
| parts, at JLCPCB's prices [7] | $10.07 | $7.15 | $6.52 |
| bare board [5] | $1.60 | $1.37 | $1.14 |
| assembly fees [8] | $15.54 to $18.82 | $2.17 to $2.58 | $1.45 to $1.78 |
| **together** | **$27.21 to $30.50** | **$10.69 to $11.10** | **$9.11 to $9.44** |

The higher figure includes test fixtures ($16 to $164 an order), which JLCPCB lists without saying when it charges them.
The quote page showed about $26 for sending five bare boards to the USA by express [5].

**A real quote to compare with:** JLCPCB priced an open handheld computer of 140 × 75 mm, four layers and 75 different
parts, on its cheaper service, with parts and without shipping [9]:

| Boards | 2 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|
| Each | $140.49 | $94.97 | $59.37 | $49.62 | $37.36 |

It pays $167 of fixed cost once, $132 of that for loading 43 parts onto the machine.

**The gadget case (computed):** the chips and small parts of that $17.97 talking gadget cost about $7 at 100 pieces,
assembly and board $2 to $3, a bare screen $3.12 [10], a cell about $2. That is $14 to $15 before the touch panel, the
speaker, the case, the tests and your own time.

## JLCPCB's two services

| Item | Economic | Standard |
|---|---|---|
| Set-up and stencil [8] | $9.71 | $33.77 for one side, $67.54 for two |
| Loading a part | $3.07 for each different "Extended" part; "Basic" parts free | $1.53 for each different part |
| A machine-soldered joint | $0.0016 | $0.0016, at least $0.48 a board |
| A hand-soldered joint | $0.0164, plus $3.58 an order | the same |
| X-ray | $1.64 a piece up to 10, $0.49 at 100, for the parts that need it | the same |
| Boards | 2 to 50, parts on one side, 0402 and larger [11] | 2 to 80,000, both sides, at least 70 × 70 mm |

**Some parts decide for you.** Each part's page says where it may be used [7]:

| Part | Economic | X-ray |
|---|---|---|
| ESP32-S3-WROOM-1, ESP32-S3-MINI-1, ESP32-C3-MINI-1 | no | required |
| ESP32-WROOM-32E | no | |
| **ESP32-C3-WROOM-02** | **yes** | |
| WS2812B and SK6812 MINI-E colour lights | no | |

One colour light or one ESP32-S3 module moves the whole board to Standard: $24 more for set-up and stencil. A prototype
that can live with an ESP32-C3-WROOM-02 and plain LEDs stays on the cheap side. Read the page of your exact part: these
lists change.

### What makes an order dear, and the way out

| Cause | What it does | Way out |
|---|---|---|
| **Many different parts** | the loading fee is paid for each kind, not for each piece | one value for all pull-ups, one capacitor type; "Basic" parts |
| **A board over 100 × 100 mm** | five bare boards rise from $8.00 to $32.40 (four layers) and from $2.00 to $9.80 (two layers) at 120 × 100 mm [5] | stay under it, or make two boards |
| **Parts on both sides** | a second set-up and stencil | one side only |
| **Through-hole parts** | cheap at 5 boards, the largest fee at 500: $259 of $724 in the example | surface-mount connectors where the cable does not pull; solder the rest yourself |
| **A part out of stock** | the order waits, or you buy a whole reel | look at JLCPCB's own stock, not at LCSC's, on the day of the order |
| **A change after paying** | none once production has started | [the freeze gate](../../skills/pcb-freeze-gate/SKILL.md) first |

## Module or bare chip?

| For each board | 10 pieces | 100 pieces |
|---|---|---|
| ESP32-S3-WROOM-1-N16R8 module [7] | $4.75 | $3.78 |
| ESP32-S3R8 chip and 16 MB flash [7] | $4.48 | $3.64 |

The chip still needs a crystal, an antenna and a matching network that is tuned on a network analyzer for each board
[12]. **Take the module.** It also brings Espressif's radio certificates [13], where a bare chip leaves the whole radio
approval to you. The finished product may still need tests of its own: ask before you sell.

## When the answer changes

- **You sell it.** Then supply, repair and approval count as much as the price. Ask the maker of a ready board for a
  volume price first.
- **Several thousand pieces of a gadget:** your own board starts to pay, with volume prices for the screen and the cell
  and a moulded case. An aluminium mould costs about $3,000 to $12,000 and a part $0.60 to $4.00 [14].
- **You live where imports are taxed.** Bare boards, assembled boards and finished products pay different rates:
  [the rules for Bangladesh](import-electronics-into-bangladesh.md).
- **Someone must solder it at home:** choose parts of 0603 and larger with visible pins, and a module with pads at its
  edge.

## Sources

1. [Waveshare: ESP32-S3-Zero](https://www.waveshare.com/esp32-s3-zero.htm), accessed 2026-12-24
2. [Seeed Studio: XIAO ESP32S3](https://www.seeedstudio.com/XIAO-ESP32S3-p-5627.html), accessed 2026-12-29
3. [Adafruit: ESP32-S3-DevKitC-1](https://www.adafruit.com/product/5364), accessed 2026-12-24
4. [Waveshare: General Driver board for Robots](https://www.waveshare.com/general-driver-for-robots.htm), accessed 2026-12-24
5. [JLCPCB: quote page, for bare green boards of 1.6 mm](https://cart.jlcpcb.com/quote), accessed 2026-12-24
6. [Waveshare: ESP32-S3-Touch-LCD-1.54 with battery](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), accessed 2026-12-24
7. [JLCPCB parts library: prices, stock and the page of each part, for example the ESP32-S3-WROOM-1-N16R8](https://jlcpcb.com/partdetail/C2913202), accessed 2026-12-24
8. [JLCPCB: what the assembly price includes (updated 2026-10-22)](https://jlcpcb.com/help/article/pcb-assembly-price), accessed 2026-12-24
9. [JLCPCB: how to reduce prototype assembly cost, with real quotes (2026-10-14)](https://jlcpcb.com/blog/reduce-pcb-assembly-cost-prototype), accessed 2026-12-24
10. [BuyDisplay: 1.47-inch IPS screen, 172 × 320, ST7789 (its address says 1.54)](https://www.buydisplay.com/1-54-inch-ips-tft-lcd-display-240x240-st7789-connector-type-fpc), accessed 2026-12-24
11. [JLCPCB: assembly capabilities](https://jlcpcb.com/capabilities/pcb-assembly-capabilities), accessed 2026-12-24
12. [Espressif: ESP32-S3 hardware design guidelines, schematic checklist](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html), accessed 2026-12-24
13. [Espressif: certificates](https://www.espressif.com/en/support/documents/certificates), accessed 2026-12-24
14. [LANPDT: low-volume injection moulding cost (a maker's page)](https://lanpdt.com/low-volume-injection-molding-cost), accessed 2026-12-24
