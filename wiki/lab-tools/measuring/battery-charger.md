---
type: lab-tool
name: Battery charger
summary: "Which balance charger to buy for the lithium packs of a robot: the number of cells it must know, which ones need a power supply of their own, how to set voltage and current, and why it is never left alone."
tags: [power-design, safety]
keywords: [balance-charger, lipo-charger, li-ion-charger, lifepo4-charger, balancing, 2s, 3s, 4s, 6s, 8s, m4ac, t6, icharger, x8, toolkitrc, hota, junsi, storage-charge, cc-cv]
kind: battery-charger
evidence: researched
last_verified: 2026-12-25
---

# Battery charger

It fills a lithium pack up to the right voltage and stops. A charger that balances also watches each group of cells, through the thin plug of the
pack. A finished pack usually has a charger of its own: use that one.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Level | Take it when | Maker | Power (W) | Cells in a row | Supply (V) | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M4AC | Budget | your packs have 2 to 4 cells in a row, and you want no second power supply | ToolkitRC | 25 | 2-4 | 100-240 | 2.5 | — | 75 × 54 | XT60 | [$35.99](https://www.racedayquads.com/products/toolkitrc-m4ac-30w-2-5a-2-4s-ac-smart-charger-xt60), 2026-12-25 | [2026-12-25](https://download.toolkitrc.com/wp-content/uploads/2024/09/M4AC-Manual-V1.1-.pdf) | Mains voltage: 100 to 240 V. It stops at 4.20, 4.35 or 3.60 V a cell, or at 3.85 V for the shelf. Balances with 0.2 A only. One cell needs an extra cable |
| T6 | Good | your packs have up to 6 cells in a row, or you want to charge faster | HOTA | up to 300 | 1-6 | 10-30 | up to 15 | 93 | 70.5 × 49.5 × 30.5 | USB C | [$44.49](https://www.racedayquads.com/products/hota-t6-pd-15a-1-6s-ac-dc-smart-charger), 2026-12-25 | [2026-12-25](https://www.racedayquads.com/products/hota-t6-pd-15a-1-6s-ac-dc-smart-charger), a seller's figures | Without a power supply. From USB-C with 20 V it gives at most 90 W; the 300 W need a strong supply at its other input |
| iCharger X8 | Pro | you charge 24 V packs with 8 LiFePO4 cells, or large packs every day | Junsi | up to 1100 | 1-8 | 9-49 | up to 30 | 200 | 98 × 65 × 37 | micro USB | [$129.99](https://www.progressiverc.com/products/icharger-x8?currency=USD), 2026-12-25 | [2026-12-25](https://www.progressiverc.com/products/icharger-x8?currency=USD), a seller's figures | Without a power supply: it needs a strong one with 9 to 49 V. The shop shows prices in the money of your country; this one is for the USA |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

**Count the cells in a row first,** then look at the current. The chemistry must be on the charger's list too.

| Your pack | Take | Why |
|---|---|---|
| 2 to 4 cells in a row, small | M4AC | plugs into the wall, 100 to 240 V [1] |
| up to 6 cells, or you want it fast | T6 | up to 6 cells and 15 A [2]. Fed from a USB-C charger it gives at most 90 W |
| 8 LiFePO4 cells, "24 V" | iCharger X8 | the only one here for 8 cells [3] |
| a finished pack with one plug | the charger that belongs to it | nobody else knows its protection board |

**Two of them come without a power supply.** The T6 wants 10 to 30 V or a USB-C charger with 20 V [2], the X8 wants 9 to 49 V [3]. The supply must
give more watts than you charge with: 8 LiFePO4 cells at 10 A are nearly 300 W (computed: 8 x 3.65 V x 10 A).

## Using it

1. **On a surface that cannot burn,** away from your way out, and with you in the room. ToolkitRC says it too: never without supervision [1].
2. **Set the chemistry, then check it again.** The wrong type can start a fire, says the same manual [1]. Li-ion and LiPo cells end at 4.2 V only if their
   data sheet says so. LiFePO4 ends near 3.6 V.
3. **Set the current from the cell's data sheet.** Without one take half of the capacity: 1 A for 2 Ah. The manual of the M4AC speaks of once to twice
   the capacity [1]. That is meant for model-car packs, so do not copy it.
4. **Plug in the thin balance plug too,** and compare the cells on the screen. A cell that is far from the others is a reason to stop.
5. **For the shelf** charge to about half: the M4AC has a setting of 3.85 V a cell for LiPo [1].

The rules for temperature, storage and a damaged pack: [Batteries](../../components/power/battery.md#the-rules-that-prevent-a-fire).

## Traps

- **A bench supply is no charger.** It sees the whole pack and not its cells: [DC power supply](dc-power-supply.md).
- **A BMS does not replace the charger.** It cuts off when something is wrong; the charger is what stops in time. What the board does:
  [BMS boards](../../components/power/bms.md).
- **Slow balancing.** The M4AC evens cells out with 0.2 A [1], the X8 with 2 A [3]. A pack that is far apart takes the small one many hours.
- **"300 W" is the best case.** It needs full voltage and a strong supply. With 3 cells and 15 A it is about 190 W (computed: 12.6 V x 15 A).

## Sources

1. [ToolkitRC: manual of the M4AC, V1.1 (PDF)](https://download.toolkitrc.com/wp-content/uploads/2024/09/M4AC-Manual-V1.1-.pdf), accessed 2026-12-25
2. [RaceDayQuads: HOTA T6](https://www.racedayquads.com/products/hota-t6-pd-15a-1-6s-ac-dc-smart-charger), accessed 2026-12-25
3. [ProgressiveRC: iCharger X8](https://www.progressiverc.com/products/icharger-x8?currency=USD), accessed 2026-12-25
