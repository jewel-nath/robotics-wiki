---
type: part
name: Small DC motor drivers (DRV8833, TB6612FNG, L298N, BTS7960)
summary: The H-bridge boards between a microcontroller and brushed motors, from 1 A at $5 to 40 A class; take a DRV8833 or TB6612FNG for small wheels and leave the old L298N, which burns about 2 V, on the shelf.
tags: [h-bridge, dc-motor-driver, drv8833, tb6612fng, l298n, bts7960, mdd10a, cytron, pololu, pwm, gear-motor]
category: driver
subcategory: brushed-dc-driver
maker: Texas Instruments, Toshiba, ST, Infineon and board makers
model: DRV8833, TB6612FNG, L298N, BTS7960
specs: {channels: "2, or 1 (BTS7960)", current_a: "1 to 1.2 a channel (DRV8833, TB6612FNG)", supply_v: "2.7-10.8 (DRV8833), 4.5-13.5 (TB6612FNG)"}
interfaces: [pwm]
cost: {usd: 4.95, qty: 1, as_of: 2026-12-23, source: "https://www.pololu.com/product/713"}
where_to_buy:
  - {seller: Pololu, url: "https://www.pololu.com/product/713", as_of: 2026-12-23}
datasheet: "https://www.ti.com/product/DRV8833"
alternatives: [odrive-s1]
evidence: researched
last_verified: 2026-12-23
---

# Small DC motor drivers (DRV8833, TB6612FNG, L298N, BTS7960)

A microcontroller pin gives milliamps, a motor wants amps. An H-bridge sits between them: two pins or a pin and a pulse set the direction
and the power. Match it to the motor's **stall** current.

## Which one

| Board | Motor supply | Current a channel, all day / peak | Loses | Price | For |
|---|---|---|---|---|---|
| **DRV8833**, 2 channels | 2.7 to 10.8 V | 1.2 / 2 A [1] | little (transistors) | $10.95 [1] | TT and N20 motors on 1 or 2 lithium cells |
| **TB6612FNG**, 2 channels | 4.5 to 13.5 V | 1 / 3 A [2] | little (transistors) | $4.95 [2] | N20 and small 37 mm motors on 12 V |
| L298N, 2 channels | up to 46 V | 2 / 3 A [3] | 1.8 to 3.2 V at 1 A [3] | cheap everywhere | nothing new |
| Cytron MDD10A, 2 channels | 5 to 30 V | 10 A | little | | 37 mm motors on a heavier robot: [MOSS](../../robots/moss.md) |
| BTS7960 board, 1 channel | 5.5 to 27 V | tens of amps for a moment | little | about $10 | one strong motor, such as a desk column: [YOR](../../robots/yor.md) |

## Using it

- **Two PWM pins a motor** at 20 kHz or more, above what people hear. An ESP32 or RP2040 makes them in hardware.
- **Separate the supplies, join the grounds.** Motors on the battery, logic on its own regulator, one common ground.
- **Watch the fault pin.** The DRV8833 pulls it low for too much current or heat [1]. Read it, and stop.
- **Current limit:** the DRV8833 can limit current with two small resistors, which carrier boards leave out [1].

## Traps

- **An L298N on a 6 V battery leaves about 4 V for the motor** [3], and turns the rest into heat. It is a design of the 1980s.
- **A 5.5 A motor on a 1.2 A driver** runs until the first blocked wheel. A Pololu 37 mm motor stalls at 5.5 A
  ([DC gear motor](../actuators/dc-gear-motor.md)).
- **The big number on a BTS7960 board** is the chip's limit, not the board's. Its thin copper and small heat sink give out long before.
- **No feedback.** These boards know nothing of speed. Close the loop with the motor's encoder.

## Alternatives

- A wheel with the driver inside: [Waveshare DDSM115](../actuators/waveshare-ddsm115.md).
- Brushless motors need another kind of driver: [ODrive S1](odrive-s1.md).

## Sources

1. [Pololu: DRV8833 dual motor driver carrier](https://www.pololu.com/product/2130), accessed 2026-12-23
2. [Pololu: TB6612FNG dual motor driver carrier](https://www.pololu.com/product/713), accessed 2026-12-23
3. [ST: L298 datasheet](https://www.st.com/resource/en/datasheet/l298.pdf), accessed 2026-12-23
