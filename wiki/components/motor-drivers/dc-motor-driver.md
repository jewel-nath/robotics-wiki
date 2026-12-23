---
type: part
name: Small DC motor drivers (DRV8833, TB6612FNG, L298N, BTS7960)
summary: The H-bridge boards between a microcontroller and brushed motors, from 1 A for small wheels to the 40 A class; take a DRV8833 or TB6612FNG for small wheels and leave the old L298N, which burns about 2 V, on the shelf.
tags: []
keywords: [h-bridge, dc-motor-driver, drv8833, tb6612fng, l298n, bts7960, mdd10a, cytron, pololu, pwm, gear-motor]
kind: dc-driver
alternatives: [odrive]
evidence: researched
last_verified: 2026-12-23
---

# Small DC motor drivers (DRV8833, TB6612FNG, L298N, BTS7960)

A microcontroller pin gives milliamps, a motor wants amps. An H-bridge sits between them: two pins or a pin and a pulse set the direction
and the power. Match it to the motor's **stall** current.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Supply (V) | Channels | Rated current (A) | Peak current (A) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| DRV8833 dual carrier (2130) | Pololu | 2.7-10.8 | 2 | 1.2 | 2 | PWM | [$10.95](https://www.pololu.com/product/2130), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/2130) | — |
| TB6612FNG dual carrier (713) | Pololu | 4.5-13.5 | 2 | 1 | 3 | PWM | [$4.95](https://www.pololu.com/product/713), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/713) | — |
| L298N | STMicroelectronics | up to 46 | 2 | 2 | 3 | PWM | — | [2026-12-23](https://www.st.com/resource/en/datasheet/l298.pdf) | Loses 1.8 to 3.2 V at 1 A |
<!-- models:end -->

## Which one

| Board | Loses | For |
|---|---|---|
| **DRV8833**, with [TI's chip](https://www.ti.com/product/DRV8833) | little (transistors) | TT and N20 motors on 1 or 2 lithium cells |
| **TB6612FNG**, with Toshiba's chip | little (transistors) | N20 and small 37 mm motors on 12 V |
| L298N, with ST's chip; cheap everywhere | 1.8 to 3.2 V at 1 A [2] | nothing new |
| Cytron MDD10A | little | 37 mm motors on a heavier robot: [MOSS](../../robots/moss.md) |
| BTS7960 board, with Infineon's chip; cheap | little | one strong motor, such as a desk column: [YOR](../../robots/yor.md) |

The last two are not in the table above, because their figures have no source yet. Check them before you buy: the MDD10A has 2 channels of
10 A on 5 to 30 V, the BTS7960 board 1 channel on 5.5 to 27 V, with tens of amps for a moment.

## Using it

- **Two PWM pins a motor** at 20 kHz or more, above what people hear. An ESP32 or RP2040 makes them in hardware.
- **Separate the supplies, join the grounds.** Motors on the battery, logic on its own regulator, one common ground.
- **Watch the fault pin.** The DRV8833 pulls it low for too much current or heat [1]. Read it, and stop.
- **Current limit:** the DRV8833 can limit current with two small resistors, which carrier boards leave out [1].

## Traps

- **An L298N on a 6 V battery leaves about 4 V for the motor** [2], and turns the rest into heat. It is a design of the 1980s.
- **A 5.5 A motor on a 1.2 A driver** runs until the first blocked wheel. A Pololu 37 mm motor stalls at 5.5 A
  ([DC gear motor](../motors/dc-gear-motor.md)).
- **The big number on a BTS7960 board** is the chip's limit, not the board's. Its thin copper and small heat sink give out long before.
- **No feedback.** These boards know nothing of speed. Close the loop with the motor's encoder.

## Alternatives

- A wheel with the driver inside: [Waveshare DDSM115](../motors/waveshare-ddsm115.md).
- Brushless motors need another kind of driver: [ODrive S1](odrive.md).

## Sources

1. [Pololu: DRV8833 dual motor driver carrier](https://www.pololu.com/product/2130), accessed 2026-12-23
2. [ST: L298 datasheet](https://www.st.com/resource/en/datasheet/l298.pdf), accessed 2026-12-23
