---
type: lab-tool
name: Battery spot welder
summary: "Which small spot welder joins nickel strip to lithium cells, how thick the strip may be, how to find the setting on scrap, and what can go wrong when you work on cells that cannot be switched off."
tags: [power-design, safety]
keywords: [spot-welding, nickel-strip, 18650, 21700, battery-pack, swm-10, swm-20, kweld, fnirsi, pull-test, dual-pulse, cell-welding]
kind: battery-spot-welder
evidence: researched
last_verified: 2026-12-25
---

# Battery spot welder

It sends a very large current through strip and cell for some thousandths of a second. The metal melts in one spot, and the cell stays cool. Soldering
takes much longer, and the heat harms the inside of the cell [1].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Level | Take it when | Peak current (A) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| SWM-10 | Budget | you build one small pack now and then, with strip of 0.1 or 0.15 mm | 1,200 | 155 × 82 × 28 | USB C | [$44.99](https://www.fnirsi.com/products/swm-10), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/swm-10) | The maker names strip of 0.1 to 0.25 mm, but not of which metal. The 1200 A are its claim |
| SWM-20 | Good | you build packs more often, or your strip is thicker than 0.15 mm | 1,200 | — | USB C | [$69.99](https://www.fnirsi.com/products/swm-20), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/swm-20) | Up to 0.25 mm pure nickel or 0.4 mm steel with nickel on it, says FNIRSI. The 1200 A are its claim |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You weld | Take | Why |
|---|---|---|
| one small pack now and then, thin strip | SWM-10 | the cheapest; four fixed steps of strength [2] |
| packs more often, or strip of 0.2 mm | SWM-20 | two pulses, fine steps, and a limit for each metal: 0.25 mm of pure nickel, 0.4 mm of steel with nickel [3] |
| many packs that must all be alike | a kWeld kit from Germany | measures the energy of each weld and shows when one failed [1]. It is sold in euros and needs a strong battery of its own, so it has no row here |

**First ask whether you need a pack of your own.** [Batteries](../../components/power/battery.md#which-one) advises a finished one, and to build only beside
somebody who has done it. Cells with strips already welded on can also be bought.

## Using it

1. **Glasses on, rings and watch off.** Sparks can fly from the weld, and the cables jump [1].
2. **Nothing that burns on the table,** and nothing of metal that can fall on the cells. A row of cells is live from the first weld on.
3. **Find the setting on scrap and on empty cells,** beginning low. Then pull the strip off with pliers: with a good weld the strip tears, and the weld
   stays [1]. Plus and minus often need different settings [1].
4. **Press both tips down firmly, and keep them apart.** When they touch, they weld themselves together [1].
5. **Let the cells cool down** between welds, and stop when one gets warm.
6. **Measure each group** with a [multimeter](multimeter.md) before you join it to the next one.

## Traps

- **"Nickel strip" is often steel.** Steel with nickel on it welds more easily, but carries less current and rusts. A magnet does not tell them apart, for nickel
  is magnetic too. File a corner and leave it in salt water: steel turns brown.
- **The thickness on the box is for the best case.** FNIRSI gives 0.1 to 0.5 mm for the SWM-20, but only 0.25 mm of it for pure nickel [3].
- **A weld through the cell.** Too much energy burns a hole into the can. Such a cell goes to the collection point, also when it still shows its voltage.
- **The plus pole has its rim close by.** The whole can around it is minus. Put an insulating ring under the strip.
- **Heart pacemaker:** the maker of the kWeld forbids its use, because of the magnetic field [1]. Take that for every welder of this kind.
- **A weld is no protection.** A pack needs a [BMS](../../components/power/bms.md) and a [fuse](../../components/power/fuse.md) before it goes into a robot.

## Sources

1. [keenlab: operating manual of the kWeld, r4.0 (PDF)](https://www.keenlab.de/wp-content/uploads/2026/10/kWeld-operation-manual-r4.0.pdf), accessed 2026-12-25
2. [FNIRSI: SWM-10](https://www.fnirsi.com/products/swm-10), accessed 2026-12-25
3. [FNIRSI: SWM-20](https://www.fnirsi.com/products/swm-20), accessed 2026-12-25
