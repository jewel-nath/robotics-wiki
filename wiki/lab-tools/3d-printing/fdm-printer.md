---
type: lab-tool
name: FDM printer and PLA
summary: "Which enclosed 3D printer and which PLA to buy for robot parts, how large the bed must be, what the American work safety institute says about the particles in the air, and what a closed printer does wrong with PLA."
tags: [3d-printed, beginner-friendly, safety]
keywords: [3d-printer, fdm, fff, enclosed-printer, bambu-lab, p1s, qidi, q2, corexy, filament, pla, pla-plus, pla-pro, polymaker, ultrafine-particles, hepa, build-volume]
kind: [fdm-printer, pla]
evidence: researched
last_verified: 2026-12-25
---

# FDM printer and PLA

It melts a plastic wire and lays it down in lines, layer on layer. Most open robots are made for such a printer. PLA is the plastic to begin with: it needs
little heat and warps little.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Enclosed FDM printer**

| Model | Level | Take it when | Maker | Work area (mm) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1S | Budget | you want printed parts and not a printer to tinker with | Bambu Lab | 256 × 256 × 256 | 350-1000 | 100-240 | 12,950 | 389 × 389 × 458 | Wi-Fi | [$349](https://us.store.bambulab.com/products/p1s), 2026-12-25 | [2026-12-25](https://us.store.bambulab.com/products/p1s) | Mains voltage: 100 to 240 V, 350 W at 110 V and 1000 W at 220 V. A sale price, without the box for several colours |
| Q2 | Good | you also print ABS, ASA or nylon, or the printer stands in a room where people sit | QIDI | 270 × 270 × 256 | — | — | 18,100 | 402 × 438 × 494 | Wi-Fi | [$449](https://us.qidi3d.com/products/qidi-q2), 2026-12-25 | [2026-12-25](https://us.qidi3d.com/products/qidi-q2) | Mains voltage: there is one version for 110 V and one for 220 to 240 V. That the filter holds back 99.5 % of the particles is its maker's claim |

**PLA**

| Model | Level | Take it when | Maker | Diameter (mm) | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Panchroma Basic PLA, 1 kg, black | Budget | the part is a cover, a holder or a first try | Polymaker | 1.75 | [$16.49](https://shop.polymaker.com/products/panchroma-pla), 2026-12-25 | [2026-12-25](https://shop.polymaker.com/products/panchroma-pla) | The price is for black on a spool; other colours cost a little more |
| PLA Pro, 1 kg | Good | the part carries a servo or takes knocks, as in an SO-101 | Polymaker | 1.75 | [$23.99](https://shop.polymaker.com/products/polymaker-pla-pro), 2026-12-25 | [2026-12-25](https://shop.polymaker.com/products/polymaker-pla-pro) | What the SO-101 asks for as "PLA+" is this kind: PLA made tougher. The word has no fixed meaning |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You print | Take | Why |
|---|---|---|
| parts of PLA and PETG | P1S | sets itself up, and runs on 100 to 240 V [1] |
| ABS, ASA or nylon too | Q2 | heats its chamber to 65 °C and filters the air [2] |
| a cover, a holder, a first try | Panchroma Basic PLA | the cheap one |
| parts that carry servos | PLA Pro | less brittle, says Polymaker [3] |

- **Size of the bed.** The files of the SO-101 come for beds of 220 x 220 mm and of 205 x 250 mm [4]. Both printers have more room. A large robot is
  printed in pieces.
- **You do not need the box for several colours.** It costs a third more and wastes plastic at each change of colour.
- **No printer?** A printing service makes the parts of one robot for less than a printer costs.

## The air

- **Printers give off very fine particles and gases, also with PLA.** The American institute for safety at work, NIOSH, names less for PLA than for ABS, but the
  colour alone can change it by a thousand times and more [5].
- **Put it into a room where nobody sits or sleeps,** and air that room. A closed printer whose air goes outside or through a fine filter is better than an
  open one, says NIOSH [5].
- **Wait about 20 minutes after the print** before you open a closed printer. A British study that NIOSH quotes advises it [5].
- **A filter wears out.** Change it as the maker says. That a printer holds back 99.5 % is its maker's own figure [2].

## Using it

1. **Do not touch the nozzle and the bed.** The nozzle has 190 to 260 °C, the bed 55 to 120 °C. Burns happen most when somebody pulls melted plastic
   off the nozzle [5].
2. **Stay near for the first layers,** and do not print at night or in an empty house. A smoke alarm belongs into the room.
3. **PLA wants cool air.** In a warm closed chamber it can get soft before the nozzle and block it. So people open the door or the lid for PLA. Then the
   particles go into the room: one more reason to let the printer stand where nobody sits.
4. **Print the test piece first.** The SO-101 has a small gauge that shows whether a servo will fit [4].

How to draw parts that print well: the skill [cad-design-for-printing](../../../skills/cad-design-for-printing/SKILL.md). Which program makes the layers, and what a
Bambu Lab printer asks of it: [slicers](../../software/design/slicers.md).

## Traps

- **PLA gets soft in the heat.** A robot in a car in the sun, or a holder at a hot motor, bends. Take PETG or ASA there.
- **"PLA+" is no standard.** Each maker mixes something else. The figures of one do not hold for the other.
- **Damp plastic** pops and pulls threads. Keep the spool in a closed box with a drying agent.
- **The heat of the bed needs power.** The P1S takes up to 1000 W at 220 V [1]. Not on one thin extension cord with a heat gun.
- **Your country's version.** The Q2 is sold for 110 V or for 220 to 240 V [2]. The price of the American shop is without the taxes of your country.

## Sources

1. [Bambu Lab: P1S](https://us.store.bambulab.com/products/p1s), accessed 2026-12-25
2. [QIDI: Q2](https://us.qidi3d.com/products/qidi-q2), accessed 2026-12-25
3. [Polymaker: PLA Pro](https://shop.polymaker.com/products/polymaker-pla-pro), accessed 2026-12-25
4. [SO-ARM100: README, printing the parts](https://github.com/TheRobotStudio/SO-ARM100#printing-the-parts), accessed 2026-12-25
5. [NIOSH: Approaches to Safe 3D Printing, publication 2024-103 (PDF)](https://www.cdc.gov/niosh/docs/2024-103/pdfs/2024-103.pdf), accessed 2026-12-25
