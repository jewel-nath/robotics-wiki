---
type: lab-tool
name: Battery testers
summary: "How to tell good lithium cells from weak ones: what the inner resistance and the measured capacity say, which tester to buy for each, how to compare the result with the data sheet, and which cells to throw away."
tags: [power-design, safety]
keywords: [internal-resistance, acir, capacity-test, cell-sorting, matching-cells, electronic-load, hrm-10, vc8, ebc-a20, fnirsi, xtar, zketech, 18650, 21700, milliohm]
kind: [battery-capacity-tester, cell-resistance-tester]
evidence: researched
last_verified: 2026-12-25
---

# Battery testers

Two questions decide whether a cell may go into a pack: how much is in it, and how easily it gives it away. The first is its capacity, the second its
inner resistance. A multimeter tells neither.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Battery capacity tester**

| Model | Level | Take it when | Maker | Power (W) | Cells in a row | Supply (V) | Voltage limit (V) | Channels | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VC8 | Budget | you sort a handful of 18650 or 21700 cells, and have time | XTAR | — | 1 | — | — | 4 | up to 3 | 350 | 194 × 137 × 34 | USB C | [$44.99](https://www.18650batterystore.com/products/xtar-vc8), 2026-12-25 | [2026-12-25](https://www.18650batterystore.com/products/xtar-vc8), a seller's figures | The test empties with 0.3 A only: ten hours for 3 Ah. For Li-ion up to 4.2 V and NiMH; LiFePO4 only in its storage mode. Needs a USB charger with QC 3.0 |
| EBC-A20 | Good | you want to know what a cell holds at the current of your robot | ZKETECH | 85 | — | 19-20 | 30 | — | 20 | — | 155 × 120 × 80 | USB | [$53](https://batteryhookup.com/products/zketech-zke-tech-zketech-ebc-a20-battery-capacity-tester-5a-charge-20a-85w-discharge-elect), 2026-12-25 | [2026-12-25](https://batteryhookup.com/products/zketech-zke-tech-zketech-ebc-a20-battery-capacity-tester-5a-charge-20a-85w-discharge-elect), a seller's figures | At most 85 W: 20 A for one cell, but only about 7 A at 12 V (computed). It sees the whole pack and not its cells. Cord for the USA, manual in Chinese |

**Cell resistance tester**

| Model | Level | Take it when | Maker | Voltage limit (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| HRM-10 | Good | you build a pack, or an old pack got weak | FNIRSI | 100 | 225 | 158.7 × 80.5 × 28.4 | USB C | [$47.80](https://www.fnirsi.com/products/hrm-10), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/hrm-10) | Its finest range ends at 20 mΩ, which a good 21700 cell needs. Error 0.5 %, says FNIRSI |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You want to know | Take | How long |
|---|---|---|
| Is this cell like the others? | HRM-10 | a moment for each cell |
| How much do a few cells hold? | VC8 | ten hours for 3 Ah, at 0.3 A [1] |
| How much at the current of my robot? | EBC-A20 | half an hour for 4 Ah at 8 A (computed) |

**Buying only one? Take the HRM-10** for a new pack from new cells of one kind, and a capacity tester for used cells.

## Using it

1. **Charge all cells alike and let them rest,** then measure all of them on the same day and at the same warmth.
2. **Resistance:** hold all four points of the probes on the bare poles. Compare with the data sheet, which names the way too: Molicel gives at most
   8 mΩ for its P45B, with alternating current of 1 kHz and after 30 % were taken out [2]. The HRM-10 measures with 1 kHz too [3].
3. **Capacity:** stop at the lowest voltage in the data sheet, 2.5 V for that cell [2], and never below. For used cells 3.0 V is kinder.
4. **Write the values on the cell.** In one group belong cells of the same type and age, with nearly the same values.

## Traps

- **Another current, another result.** A cell shows more at 0.3 A than at 8 A. Compare only what was measured alike.
- **A finished pack hides its cells.** The EBC-A20 empties a whole pack of up to 30 V [4], but sees only its sum. One cell can go too low meanwhile: leave the
  [BMS](../../components/power/bms.md) in, or watch the cells one by one.
- **LiFePO4 in the wrong place.** The VC8 charges up to 4.2 V. Only its storage mode is for LiFePO4 [1].
- **85 W and no more.** The EBC-A20 takes 20 A only up to about 4 V (computed), and draws less by itself above that [4].
- **"9900 mAh" on a round cell** is a lie: the P45B, a good one of the larger size 21700, holds 4.5 Ah [2]. The test shows it.
- **A swollen, dented, leaking or hot cell is not tested.** Neither is one that lay empty for long. [What to do with it](../../components/power/battery.md#the-rules-that-prevent-a-fire).

## Sources

1. [18650 Battery Store: XTAR VC8, with the figures of XTAR's manual](https://www.18650batterystore.com/products/xtar-vc8), accessed 2026-12-25
2. [E-One Moli Energy: specification of the INR-21700-P45B (PDF)](https://www.kronium.cz/uploads/p45b-datasheet.pdf), accessed 2026-12-25
3. [FNIRSI: HRM-10](https://www.fnirsi.com/products/hrm-10), accessed 2026-12-25
4. [Battery Hookup: ZKETECH EBC-A20](https://batteryhookup.com/products/zketech-zke-tech-zketech-ebc-a20-battery-capacity-tester-5a-charge-20a-85w-discharge-elect), accessed 2026-12-25
