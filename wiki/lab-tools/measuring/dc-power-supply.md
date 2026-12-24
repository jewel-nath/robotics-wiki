---
type: lab-tool
name: DC power supply
summary: "Which adjustable power supply to put on the bench for a small robot, how its current limit saves boards and motors, why a USB-C supply cannot give more than its charger, and what a motor or a battery can do to it."
tags: [power-design, safety, beginner-friendly]
keywords: [bench-supply, lab-supply, adjustable, current-limit, constant-current, usb-pd, dps-150, spd3303x-e, fnirsi, siglent, buck, regeneration]
kind: dc-power-supply
evidence: researched
last_verified: 2026-12-25
---

# DC power supply

It gives the voltage that you set, and never more than the current that you allow. So a wrong wire costs a second, and not a board.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Level | Take it when | Maker | Power (W) | Supply (V) | Output (V) | Channels | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DPS-150 Plus, with a US or EU charger | Budget | you try boards, servos and small motors, and the table is small | FNIRSI | 150 | 5-30 | 0-30 | 1 | 5 | 178 | 106 × 76 × 28 | USB C | [$89.99](https://www.fnirsi.com/products/dps-150), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/dps-150) | It only steps down, so from a 20 V charger the output stays below 20 V. The maker says 32 V in its table and 30 V in its warning for the highest input. The version without a charger costs less |
| SPD3303X-E | Good | you feed a motor and its controller at once, or let a program set the voltage | Siglent | — | — | 0-32 | 3 | 3.2 | — | — | — | [$459](https://siglentna.com/product/spd3303x-e/), 2026-12-25 | [2026-12-25](https://siglentna.com/product/spd3303x-e/) | 3.2 A is little for a robot's drive motors. The voltage is that of the two main outputs |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You feed | Take | Why |
|---|---|---|
| Boards, servos, one small motor | DPS-150 Plus | small, up to 5 A [1] |
| A motor and its controller, each with its own voltage | SPD3303X-E | two outputs up to 32 V and a third for logic [2] |
| The drive of a whole robot | its battery, with a fuse | the start of two hub motors takes more than either supply gives |

## Using it

1. **Set before you connect:** the voltage first, then the current limit. For the first power of a new board 0.1 A is enough.
2. **Watch the current.** It goes to the limit at once, and the voltage falls: there is a short circuit. Switch off and look for it with a
   [multimeter](multimeter.md).
3. **Raise the limit in steps** until the board or the motor runs.
4. **Give it air.** The DPS-150 gets warm at high power, and its maker asks for a well-aired place [1].

## Traps

- **A supply from USB-C gives no more than its charger.** The DPS-150 only steps down: its input must be higher than its output [1]. With a
  20 V charger you never see 24 V, and 65 W in are less than 65 W out.
- **Only one input at a time.** Two sources on the DPS-150 can damage the weaker one [1].
- **A motor that brakes gives current back.** Most bench supplies cannot take it, and the voltage rises. Keep the
  [battery](../../components/power/battery.md) on the bus for braking tests.
- **It is no battery charger.** It does not watch the single cells of a lithium pack. The maker of the DPS-150 also asks for a diode against
  current that flows back from a battery [1]. Take a charger that balances: [the rules](../../components/power/battery.md).
- **A short circuit burns at any voltage.** Take rings and watch off, and keep the bare ends of wires apart.

## Sources

1. [FNIRSI: DPS-150](https://www.fnirsi.com/products/dps-150), accessed 2026-12-25
2. [Siglent: SPD3303X-E](https://siglentna.com/product/spd3303x-e/), accessed 2026-12-25
