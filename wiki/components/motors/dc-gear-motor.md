---
type: part
name: Small DC gear motors (TT, N20, 37 mm)
summary: Brushed motors with a gearbox, from the yellow TT for a few dollars to the 37 mm motor with an encoder; the wheels of most teaching robots, enough for about 1, 2 and 6 kg, driven by an H-bridge and a PID loop on a microcontroller.
tags: [beginner-friendly]
keywords: [gear-motor, tt-motor, n20, jgb37-520, 37d, micro-metal-gearmotor, brushed, encoder, hall, pololu, dfrobot, education, mobile-base]
kind: gear-motor
alternatives: [waveshare-ddsm115, feetech-sts3215]
evidence: researched
last_verified: 2026-12-23
---

# Small DC gear motors (TT, N20, 37 mm)

A brushed motor, a box of small gears and, if you choose well, an encoder on the back. Buy them **with an encoder**: without one a robot
cannot drive straight, measure its way or make a map.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TT motor, 200 rpm (3777) | Adafruit | — | 185 | 3-6 | 1.2 | 48 | — | 30.6 | 70 × 22 × 18 | PWM | [$2.95](https://www.adafruit.com/product/3777), 2026-12-24 | [2026-12-23](https://www.adafruit.com/product/3777) | Speed and current at 4.5 V |
| N20 with encoder, 6 V, 1:50 (4638) | Adafruit | — | — | 6 | — | 50 | — | — | 30.5 × 18.5 | PWM, quadrature encoder | [$12.50](https://www.adafruit.com/product/4638), 2026-12-24 | [2026-12-23](https://www.adafruit.com/product/4638) | Size without the shaft |
| Micro metal gearmotor HPCB 12 V, 100:1 | Pololu | 0.13 | 330 | 12 | 0.75 | 100 | — | — | — | PWM | [$26.45](https://www.pololu.com/product/3041), 2026-12-24 | [2026-12-23](https://www.pololu.com/category/60/micro-metal-gearmotors) | — |
| 37D gearmotor with encoder, 12 V, 30:1 (4752) | Pololu | 1.4 | 330 | 12 | 5.5 | 30 | 1,920 | — | Ø37 × 68 | PWM, quadrature encoder | [$60.95](https://www.pololu.com/product/4752), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4752) | — |
| 12 V metal gear motor with encoder, 43.8:1 (FIT0186) | DFRobot | 1.77 | 251 | 12 | 7 | 43.8 | 700 | 205 | — | PWM, quadrature encoder | [$16.50](https://www.dfrobot.com/product-634.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-634.html) | — |
<!-- models:end -->

## Three sizes

| Figure | TT, the yellow one | N20, micro metal | 37 mm, "JGB37" or "37D" |
|---|---|---|---|
| Supply | 3 to 6 V | 6 or 12 V | 12 or 24 V |
| Safe, all day | very little | about a quarter of stall [1] | 1.0 N·m, whatever the gear ratio [2] |
| Encoder | usually none | yes, on the better ones | yes, 1,920 counts a turn at 30:1 [2] |
| Gear ratios | not given | 5:1 to 1000:1 [1] | not given |
| Price | the cheapest | in between | the dearest; DFRobot's costs about a quarter of Pololu's |
| Robot | about 1 kg, for the table | about 2 kg: [Makerspet](../../robots/makerspet.md), [ROSMO](../../robots/rosmo.md) | up to about 6 kg: [MOSS](../../robots/moss.md) |

## Using it

- **Pick speed first, then torque.** Wheel speed in m/s = π × wheel diameter in m × rpm ÷ 60. A 65 mm wheel at 100 rpm does 0.34 m/s, a
  good indoor speed (computed).
- **Driver:** an H-bridge that carries the motor's **stall** current: [small DC motor drivers](../motor-drivers/dc-motor-driver.md).
- **Encoder:** two signals a quarter turn apart. A microcontroller with counters reads them without losing any:
  [Choose an MCU and firmware stack](../../guides/choose-an-mcu-and-firmware-stack.md).
- **Speed loop:** a PID loop at about 50 to 100 times a second on the microcontroller, never on the computer over WiFi.

## Traps

- **Stall torque is not for use.** Pololu's stall figures are extrapolated; it advises a quarter of the stall current or less for a
  running motor [1], and 1.0 N·m at most on its 37 mm gearboxes [2]. A 150:1 motor "with 4.8 N·m" breaks its own gears.
- **A blocked wheel burns the motor in seconds** [1]. Watch the encoder: full power and no counts means stop.
- **Cheap copies differ.** The same "JGB37-520" comes with many windings and ratios. Measure rpm and stall current on the one you got.
- **Gear play** of a few degrees makes the first centimetre after a stop uncertain.

## Alternatives

- [Waveshare DDSM115](waveshare-ddsm115.md): no gears, no H-bridge, closed loop inside; from 5 kg up it is the better buy.
- [Feetech STS3215](feetech-sts3215.md) in wheel mode: one cable for all motors, but slow.
- Compared in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

## Sources

1. [Pololu: micro metal gearmotors, table and limits](https://www.pololu.com/category/60/micro-metal-gearmotors), accessed 2026-12-23
2. [Pololu: 30:1 37D gearmotor with encoder, with the table of all ratios](https://www.pololu.com/product/4752), accessed 2026-12-23
