---
type: part
name: Small DC gear motors (TT, N20, 37 mm)
summary: Brushed motors with a gearbox, from the $3 yellow TT to the $16-60 37 mm motor with an encoder; the wheels of most teaching robots, enough for about 1, 2 and 6 kg, driven by an H-bridge and a PID loop on a microcontroller.
tags: [gear-motor, tt-motor, n20, jgb37-520, 37d, micro-metal-gearmotor, brushed, encoder, hall, pololu, dfrobot, education, mobile-base]
category: actuator
subcategory: dc-gear-motor
maker: many
model: TT, N20 and 37 mm sizes
specs: {voltage_v: "3-6 (TT, N20), 12 (37 mm)", gear_ratio: "5 to 1000", encoder_counts: "none (TT) to 1920 a turn"}
interfaces: [pwm, quadrature-encoder]
cost: {usd: 16.5, qty: 1, as_of: 2026-12-23, source: "https://www.dfrobot.com/product-634.html"}
where_to_buy:
  - {seller: DFRobot, url: "https://www.dfrobot.com/product-634.html", as_of: 2026-12-23}
  - {seller: Pololu, url: "https://www.pololu.com/product/4752", as_of: 2026-12-23}
  - {seller: Adafruit, url: "https://www.adafruit.com/product/4638", as_of: 2026-12-23}
datasheet: "https://www.pololu.com/category/116/37d-metal-gearmotors"
alternatives: [waveshare-ddsm115, feetech-sts3215]
evidence: researched
last_verified: 2026-12-23
---

# Small DC gear motors (TT, N20, 37 mm)

A brushed motor, a box of small gears and, if you choose well, an encoder on the back. Buy them **with an encoder**: without one a robot
cannot drive straight, measure its way or make a map.

## Three sizes

| Figure | TT, the yellow one | N20, micro metal | 37 mm, "JGB37" or "37D" |
|---|---|---|---|
| Supply | 3 to 6 V | 6 or 12 V | 12 or 24 V |
| Example | Adafruit 3777: 185 rpm and 1.2 A stalled at 4.5 V [1] | Pololu HPCB 12 V, 100:1: 330 rpm, 0.13 N·m stall, 0.75 A [2] | Pololu 30:1: 330 rpm, 1.4 N·m stall, 5.5 A [3] |
| Safe, all day | very little | about a quarter of stall [2] | 1.0 N·m, whatever the gear ratio [3] |
| Encoder | usually none | yes, on the better ones | yes, 1,920 counts a turn at 30:1 [3] |
| Price | $2.95 [1] | $12.50 with encoder [4] | $16.50 (DFRobot, 43.8:1) [5] to $60.95 (Pololu) [3] |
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
  running motor [2], and 1.0 N·m at most on its 37 mm gearboxes [3]. A 150:1 motor "with 4.8 N·m" breaks its own gears.
- **A blocked wheel burns the motor in seconds** [2]. Watch the encoder: full power and no counts means stop.
- **Cheap copies differ.** The same "JGB37-520" comes with many windings and ratios. Measure rpm and stall current on the one you got.
- **Gear play** of a few degrees makes the first centimetre after a stop uncertain.

## Alternatives

- [Waveshare DDSM115](waveshare-ddsm115.md): no gears, no H-bridge, closed loop inside; from 5 kg up it is the better buy.
- [Feetech STS3215](feetech-sts3215.md) in wheel mode: one cable for all motors, but slow.
- Compared in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

## Sources

1. [Adafruit: TT motor, 200 rpm](https://www.adafruit.com/product/3777), accessed 2026-12-23
2. [Pololu: micro metal gearmotors, table and limits](https://www.pololu.com/category/60/micro-metal-gearmotors), accessed 2026-12-23
3. [Pololu: 30:1 37D gearmotor with encoder, with the table of all ratios](https://www.pololu.com/product/4752), accessed 2026-12-23
4. [Adafruit: N20 motor with encoder, 6 V, 1:50](https://www.adafruit.com/product/4638), accessed 2026-12-23
5. [DFRobot: 12 V metal gear motor with encoder, 251 rpm](https://www.dfrobot.com/product-634.html), accessed 2026-12-23
