---
type: lab-tool
name: Heat gun and heat-shrink
summary: "Which small heat gun closes heat-shrink on a robot's wires, which one also takes parts off a board, what size of sleeve to choose, and how not to burn yourself, the cable or the battery."
tags: [beginner-friendly, low-cost, safety]
keywords: [hot-air, heat-shrink, shrink-tube, sleeve, insulation, wiring, rework, sag-55, heaterizer, adhesive-lined, strain-relief]
kind: [heat-gun, heat-shrink]
evidence: researched
last_verified: 2026-12-25
---

# Heat gun and heat-shrink

A sleeve of heat-shrink closes round a joint when it gets hot. It keeps wires apart and takes the pull off the solder. A heat gun does that
evenly and without a flame.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Heat gun**

| Model | Level | Take it when | Maker | Power (W) | Temperature (°C) | Supply (V) | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| Heaterizer XL-3000 | Budget | heat-shrink is all you need it for, and your mains has 110 V | SparkFun | 300 | — | 110 | [$22.50](https://www.sparkfun.com/heaterizer-xl-3000-heat-gun.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/heaterizer-xl-3000-heat-gun.html) | For 110 V only. It switches itself off when it gets too hot |
| SAG-55, US or EU plug | Good | you also want to take small parts off a board, or your mains has 230 V | FNIRSI | 550 | 100-450 | — | [$44.99](https://www.fnirsi.com/products/sag-55), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/sag-55) | Two versions: 100 to 140 V with a US plug, 200 to 240 V with an EU plug. The plug cannot be changed later |

**Heat-shrink set**

| Model | Level | Take it when | Maker | Diameter (mm) | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Heat Shrink Pack (344) | Budget | you cover joints inside the robot | Adafruit | 2.4-12.7 | [$4.95](https://www.adafruit.com/product/344), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/344) | Shrinks to half its size. The millimetres are computed from inches |
| Heat Shrink Kit (9353) | Good | you mark plus, minus and signals by colour, or a joint must bear pulling and damp | SparkFun | 1.5-9.5 | [$10.95](https://www.sparkfun.com/heat-shrink-kit.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/heat-shrink-kit.html) | Only the black pieces of 6.5 and 9.5 mm come with glue too |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You want | Take | Why |
|---|---|---|
| To shrink sleeves, on 110 V mains | Heaterizer XL-3000 | made for just that [1] |
| The same on 230 V, or to take small parts off too: [how](../soldering/hot-air-hot-plate.md) | SAG-55 | set temperature and air, and two versions for the mains [2] |
| Sleeves for the inside of a robot | Heat Shrink Pack | long pieces to cut |
| Colours, or joints that bear pulling and damp | Heat Shrink Kit | two of its sizes have glue inside [3] |

**Size of the sleeve:** wide enough to slip over the joint, and at most twice as wide as the wire. The pack shrinks to half its size [4].

## Using it

1. **Sleeve on the wire first,** far from the joint, then solder.
2. **Keep the gun moving** at some centimetres' distance until the sleeve lies close all round.
3. **Put the gun back into its stand** or on its foot, with the nozzle away from you and from the cables. The SAG-55 cools itself down there [2].
4. **Pull the plug only when it is cold,** and do not leave while it is on.

## Traps

- **The nozzle burns long after you switch it off.** The manual of the Heaterizer warns of burns and fire, and tells you to let it cool before you
  touch it [5].
- **Never at a lithium battery.** Heat harms the cells and can set them on fire. Shrink the sleeves of a pack for a moment only, from the side of
  the wires.
- **It stops in the middle of work:** the Heaterizer got too hot. Wait some minutes [5].
- **The wrong plug.** The one of the SAG-55 cannot be changed later [2]. The Heaterizer is for 110 V only [1].
- **A lighter** makes soot, and burns the sleeve before it is closed.

## Sources

1. [SparkFun: Heaterizer XL-3000](https://www.sparkfun.com/heaterizer-xl-3000-heat-gun.html), accessed 2026-12-25
2. [FNIRSI: SAG-55](https://www.fnirsi.com/products/sag-55), accessed 2026-12-25
3. [SparkFun: Heat Shrink Kit](https://www.sparkfun.com/heat-shrink-kit.html), accessed 2026-12-25
4. [Adafruit: Heat Shrink Pack](https://www.adafruit.com/product/344), accessed 2026-12-25
5. [SparkFun: instructions for the Heaterizer XL-3000 (PDF)](http://cdn.sparkfun.com/datasheets/Tools/Heaterizer-Instructions-02.pdf), accessed 2026-12-25
