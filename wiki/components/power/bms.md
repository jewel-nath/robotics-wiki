---
type: part
name: BMS boards
summary: "The board that watches the cells of a lithium pack and cuts it off in time: which one fits 2, 3, 4, 8 or more cells, what its amps and its balancing mean, and the wiring faults that kill it or the pack."
tags: [power-design, safety]
keywords: [bms, pcm, battery-management-system, protection-board, balancing, cell-balancer, 2s, 3s, 4s, 7s, 8s, li-ion, lifepo4, jbd, llt, daly, overkill-solar, pathfinder, smart-bms, common-port]
kind: bms
alternatives: [battery]
evidence: researched
last_verified: 2026-12-24
---

# BMS boards

A battery management system sits between the cells and the plug. It switches off when a cell is too full, too empty, or gives too much current. A
finished pack has one inside. You need this page only if you build a pack, or have one built.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Cells in a row | Rated current (A) | Peak current (A) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| 2S PCM, type C, 20 A | LLT Electronic | 2 | 20 | — | 60 × 24 × 3.5 | — | [$13.70](https://www.lithiumbatterypcb.com/product/2s-li-ion-or-lifepo4-battery-pcm-or-bms-for-8-4v-or-7-3v-battery/), 2026-12-24 | [2026-12-24](https://www.lithiumbatterypcb.com/product/2s-li-ion-or-lifepo4-battery-pcm-or-bms-for-8-4v-or-7-3v-battery/) | Sold in tens; the price is the lowest of its versions (8, 13 and 20 A). Li-ion and LiFePO4 are two versions. The page says both that it balances and that it does not |
| 3S 12.6 V BMS, 20 A | LLT Electronic | 3 | 20 | 50 | 45 × 47 × 3.5 | — | [$24.20](https://www.lithiumbatterypcb.com/product/3s-12-6v-ncm-lithium-battery-bms-15a-20a-same-port-protection-board-for-emergency-light-energy-storage-trolley-speaker-insect-killer-lamp/), 2026-12-24 | [2026-12-24](https://www.lithiumbatterypcb.com/product/3s-12-6v-ncm-lithium-battery-bms-15a-20a-same-port-protection-board-for-emergency-light-energy-storage-trolley-speaker-insect-killer-lamp/) | Sold in tens; the price is the lower one of its 15 A and 20 A versions. Cuts off at 4.25 V and 2.7 V a cell. Its page names no balancing |
| 4S, 7S or 8S BMS, 50 to 150 A | LLT Electronic | 4-8 | 50-150 | — | 140 × 85 × 10 | — | [$26.90](https://www.lithiumbatterypcb.com/product/4s-12v-7s-8s-24v-lifepo4-bms-with-50a-100a-150a-constant-current/), 2026-12-24 | [2026-12-24](https://www.lithiumbatterypcb.com/product/4s-12v-7s-8s-24v-lifepo4-bms-with-50a-100a-150a-constant-current/) | One version for each number of cells and each current: order the right one. The price is the lowest. The size is that of 7S and 8S |
| Smart BMS 7S to 16S, 30 to 100 A | LLT Electronic | 7-16 | 30-100 | — | 108 × 65 × 12 | UART, RS485, bluetooth | [$32.60](https://www.lithiumbatterypcb.com/product/24v-36v-48v-60v-li-ion-battery-smart-bluetooth-bms-with-30a-60a-80a-100a-constant-current/), 2026-12-24 | [2026-12-24](https://www.lithiumbatterypcb.com/product/24v-36v-48v-60v-li-ion-battery-smart-bluetooth-bms-with-30a-60a-80a-100a-constant-current/) | One version for each number of cells, chemistry and current. The price is the lowest |
| Pathfinder BMS | Overkill Solar | 3-16 | 170 | — | — | USB, Wi-Fi, bluetooth | [$239.99](https://overkillsolar.com/product/pathfinder-bms/), 2026-12-24 | [2026-12-24](https://overkillsolar.com/product/pathfinder-bms/) | Up to 64 V: 16 cells of LiFePO4 or 14 of Li-ion. Balances with 1 A |
<!-- models:end -->

## Which one

**Four things must match, or it is the wrong board:** the number of cells in a row, their chemistry, the current of the robot at its
worst, and the way it is charged.

| Your pack | Take | Seen in |
|---|---|---|
| 2 Li-ion cells, 8.4 V full | a 2S board, 8 to 20 A | [Open Duck Mini](../../robots/open-duck-mini.md), [MicroBan](../../robots/microban.md) |
| 3 Li-ion cells, 12.6 V full | a 3S board of 20 to 30 A, with balancing | [MOSS](../../robots/moss.md) uses one of 30 A |
| 4 LiFePO4 cells, "12 V" | a 4S board for LiFePO4 | |
| 8 LiFePO4 cells, "24 V" | an 8S board; a smart one if the robot should know how full it is | |
| Not decided yet, or cells from an old pack | the Pathfinder: number of cells and chemistry are set on its screen | |

**Chemistry is not a detail.** LLT's 2-cell board stops charging at 4.28 V a cell in the Li-ion version and at 3.65 V in the one for LiFePO4 [1].
LiFePO4 on a board for Li-ion is overcharged. Li-ion on a board for LiFePO4 never fills.

## What the words mean

| Word | Means |
|---|---|
| Constant current | what it carries all day. Take the robot's worst current, not its average |
| Peak or over-current | where it cuts off. LLT's 3-cell board: 20 A all day, 50 A at a start [2] |
| Same port, common port | charger and robot share one plug. Other boards have two |
| Balancing | it bleeds the fullest cells a little, so that all end alike. Pathfinder does it with 1 A [3], the board in MOSS with 35 mA [4] |
| Smart | it reports voltage, current and charge, over Bluetooth, UART or RS485 |

## Using it

Lines without a source number are the wiki's own advice.

- **Order of the wires** as LLT gives it [1]: first the thick wire from `B-` to the minus of the cells, as short as it can be, then the thin wires,
  beginning at the minus. **Measure at the plug of the thin wires before you put it in:** each step must be one cell more.
- **The robot's minus is not the minus of the cells.** It goes to the board's output, `P-` or `C-`. MOSS warns of
  this in its wiring guide [5]: wired to the cells the robot runs, and nothing protects it.
- **A fuse all the same,** at the plus pole: [Fuses](fuse.md).
- **First charge under your eyes,** with the cells [tested](../../lab-tools/testing/battery-tester.md) before, and with the voltage of each cell written down before and after.

## Traps

- **A row of cells with one thin wire in the wrong place** can destroy board and pack, warns LLT [2].
- **Cheap boards often do not balance.** LLT's own page for the 2-cell board says "with balance function" in one place and "NA" in another [1]. Ask before
  you order, or charge with a [balance charger](../../lab-tools/measuring/battery-charger.md) from time to time.
- **It switches off when a motor brakes.** The board sees an overfull pack and opens. The energy then has nowhere to go: step 7 of the
  [guide](../../guides/size-the-power-and-the-emergency-stop.md#7-braking-gives-energy-back).
- **It does not replace the emergency stop.** Nobody can reach it, and it cuts the computer too.
- **The smart boards of JBD that many guides name are discontinued,** says Overkill Solar, which sold them [3].
- **A pack from bought-in cells stays your risk.** The author of MOSS's pack, who published every step, warns others not to repeat it without
  skill and tools [4].

## Alternatives

- **A finished pack** from [Batteries](battery.md): the better choice for a first robot.
- **A power-tool battery** has its board inside, and a charger that fits.
- **Only want to know how full it is?** A [current monitor](../sensors/current-sensor.md) tells it, but protects nothing.

## Sources

1. [LLT: 2S protection board, 8 to 20 A](https://www.lithiumbatterypcb.com/product/2s-li-ion-or-lifepo4-battery-pcm-or-bms-for-8-4v-or-7-3v-battery/), accessed 2026-12-24
2. [LLT: 3S board, 15 and 20 A](https://www.lithiumbatterypcb.com/product/3s-12-6v-ncm-lithium-battery-bms-15a-20a-same-port-protection-board-for-emergency-light-energy-storage-trolley-speaker-insect-killer-lamp/), accessed 2026-12-24
3. [Overkill Solar: Pathfinder BMS](https://overkillsolar.com/product/pathfinder-bms/), accessed 2026-12-24
4. [MOSS: custom 3S4P battery guide](https://github.com/metrox-eth/moss/tree/main/hardware/power/custom-3s4p-battery), accessed 2026-12-24
5. [MOSS: wiring guide](https://github.com/metrox-eth/moss/blob/main/docs/build/WIRING.md), accessed 2026-12-24
