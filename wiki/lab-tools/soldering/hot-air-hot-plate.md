---
type: lab-tool
name: Hot air and hot plate
summary: "When to solder small parts with hot air and when on a hot plate, which station and which plate to buy, for which mains voltage, how to do a first board with solder paste, and how not to breathe or burn yourself."
tags: [beginner-friendly, safety]
keywords: [smd, smt, reflow, rework, hot-air-station, hot-plate, preheater, solder-paste, quick-957dw, atten-st-862d, ht-p1, fnirsi, desoldering, qfn]
kind: [hot-air-station, hot-plate]
evidence: researched
last_verified: 2026-12-25
---

# Hot air and hot plate

An iron heats one joint. Many small parts have joints that no tip can reach. A plate melts all joints of a board from below, and hot air melts those of
one part from above.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Hot air station**

| Model | Level | Take it when | Maker | Power (W) | Temperature (°C) | Supply (V) | Mass (g) | Size (mm) | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 957DW+, 120 V | Budget | you take a wrong part off now and then, and your mains has 120 V | Quick | 580 | 100-450 | 120 | 1,588 | 180 × 99 × 145 | [$124.95](https://www.adafruit.com/product/1869), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/1869), a seller's figures | For 120 V only |
| ST-862D | Good | you work on boards with much copper, or repair often | ATTEN | 1,000 | 100-480 | — | — | — | [$279.95](https://www.adafruit.com/product/5238), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/5238), a seller's figures | Out of stock on the day of the check. The shop does not say for which mains voltage: ask before you order |

**Hot plate**

| Model | Level | Take it when | Maker | Work area (mm) | Power (W) | Temperature (°C) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HT-P1A, without charger | Budget | your boards are not larger than 50 x 50 mm | FNIRSI | 50 × 50 | 30-150 | 100-350 | 12-28 | 157 | 68.8 × 81.8 × 44.5 | USB C, barrel plug | [$54.99](https://www.fnirsi.com/products/ht-p1), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/ht-p1) | It needs a USB-C PD charger or a supply of 12 to 28 V, never both at once. A set with a 100 W charger costs more |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You want | Take | Why |
|---|---|---|
| to put parts on a small new board | HT-P1 | even heat, nothing blows the parts away. Boards up to 50 x 50 mm [1] |
| to take one wrong part off | Quick 957DW+, on 120 V | heat and wind can be set [2] |
| the same on 230 V, now and then | the [SAG-55](../wiring/heat-gun.md), in its version for 200 to 240 V | a gun and not a station, but it can be set too |
| to repair often, or boards with much copper | ST-862D | 1000 W [3]. Ask for its mains voltage first |
| to solder boards larger than the plate | let the maker of the boards place the parts | [PCB design](../../build-with-ai/pcb-design/README.md) shows the way there |

**The paste decides the heat.** With bismuth it melts at 140 °C [4]. SAC305 needs far more, but its joints bear a motor's heat and knocks better.
[The two pastes](../pcb-assembly/README.md#solder-paste).

## Using it

**A first board on the plate**

1. **A little paste on each pad,** through a stencil or from the tube. Too much makes bridges.
2. **Set the parts with tweezers.** They need not be exact: the melted solder pulls them into place.
3. **Heat slowly,** until the paste turns from grey to shining, at every part. Some seconds more, then off.
4. **Do not move the board until the solder is dull and hard.** The FNIRSI has a warning when it is tilted [1].
5. **Look at each joint** under the microscope, then for short circuits with the [multimeter](../measuring/multimeter.md).

**A part off with hot air**

1. **Flux on the joints,** and tape of polyimide over what must stay.
2. **Wind low, nozzle about as large as the part,** and always moving in small circles.
3. **Lift it only when it swims.** Pulling earlier tears the pads off.

## Traps

- **The smoke.** Paste holds flux too. Work under the [fume extractor](fume-extractor.md).
- **Air and plate have several hundred degrees and do not glow.** The Quick can reach 450 °C [2]. Let its fan run until it is cool, and pull the plug only then.
- **Plugs, buttons and buzzers melt.** Solder them last, with the iron.
- **Never near a battery.** Take it off the board first.
- **The plate starves.** The HT-P1 takes 30 to 150 W, and you set how much the charger can give [1]. With a weak charger it heats slowly or starts again and again.
- **120 V on 230 V.** The Quick is for 120 V only [2]. An adapter for the plug destroys it.
- **Parts that drank water.** Chips that lay open for months can crack in the heat. Look at their bag, and dry them first.

## Sources

1. [FNIRSI: HT-P1](https://www.fnirsi.com/products/ht-p1), accessed 2026-12-25
2. [Adafruit: Quick 957DW+](https://www.adafruit.com/product/1869), accessed 2026-12-25
3. [Adafruit: ATTEN ST-862D](https://www.adafruit.com/product/5238), accessed 2026-12-25
4. [Adafruit: Maker Paste](https://www.adafruit.com/product/3217), accessed 2026-12-25
