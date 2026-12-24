---
type: part
name: Feetech STS3215
summary: Feetech's 55 g serial-bus servo with a 360° magnetic encoder, 2.9 N·m stall and 1.0 N·m rated torque in its 12 V version; the joint motor of most low-cost open arms, chained on one three-wire bus, with the stronger STS3250 in the same size.
tags: [lerobot, so-101]
keywords: [feetech, sts3215, sts3250, sts3095, st-3215-c018, serial-bus-servo, smart-servo, ttl, half-duplex]
kind: bus-servo
alternatives: [robotis-dynamixel-x, damiao-dm-j, pwm-servo]
evidence: researched
last_verified: 2026-12-23
---

# Feetech STS3215

A smart servo: motor, steel gears, driver and a 12-bit absolute encoder in one 55 g case [1]. Many of them share one
three-wire bus, and each reports its position, speed, load, voltage and current. It suits arms that lift up to about half a
kilogram, and the wheels of light robots.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Bus servo**

| Model | Maker | Rated torque (N·m) | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STS3215, 12 V (ST-3215-C018) | Feetech | 0.98 | 2.94 | 45 | 4-14 | 2.7 | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$16.99](https://www.waveshare.com/st3215-servo.htm), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/525603.html) | The shop's lowest price for the STS3215; it depends on the version |
| STS3215, 7.4 V | Feetech | — | 1.91 | 52 | 4-7.4 | 2.5 | 4,096 | — | — | TTL bus | [$13.89](https://github.com/TheRobotStudio/SO-ARM100), 2026-12-24, marketplace | [2026-12-24](https://www.waveshare.com/st3215-servo.htm), a seller's figures | The price is the one in the SO-101's parts list |
| STS3250 (ST-3250-C001) | Feetech | 1.57 | 4.9 | 75 | 6-12 | 4.2 | 4,096 | 74.5 | 45.22 × 24.72 × 35 | TTL bus | — | [2026-12-24](https://www.feetechrc.com/562636.html) | 0.133 s for 60° |

**Servo adapter**

| Model | Maker | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Serial bus servo driver board | Waveshare | 9-12.6 | 42 × 33 | USB, UART, TTL bus | [$4.99](https://www.waveshare.com/bus-servo-adapter-a.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/bus-servo-adapter-a.htm) | Waveshare's name for it is Bus Servo Adapter (A). Its supply must match the servos |
<!-- models:end -->

## Specs

Feetech sells one case in several strengths. Order by the full code, because "STS3215" alone does not say which one you get.

| Figure | STS3215, 12 V (ST-3215-C018) | STS3215, 7.4 V | STS3250 (ST-3250-C001) |
|---|---|---|---|
| Stall torque in the shops' unit | 30 kg·cm [1] | 19.5 kg·cm at 7.4 V [2]; 1.62 N·m at 6 V [3] | 50 kg·cm [4] |
| Rated torque in the shops' unit | 10 kg·cm [1] | not given | 16 kg·cm [4] |
| Supply | 4 to 14 V says Feetech [1], 6 to 12.6 V says Waveshare [2] | one figure only | one figure only |
| Case, motor | plastic, iron core [1] | not given | aluminium, coreless [4] |

All have 4,096 counts a turn, no end stop, and a bus speed of 38,400 baud to 1 Mbaud [1][4] and IDs from 0 to 253 [2].
The no-load speed of the 12 V one is Waveshare's figure [2]. What the STS3215 costs there depends on the version [2].

## Using it

- **Wiring:** one half-duplex serial wire, power and ground, from servo to servo. A PC needs a small bus adapter [3].
- **Give each servo its own number first.** They all leave the factory as ID 1, so connect one at a time while you set it [5].
- **Modes:** a position within one turn (0 to 4095, middle 2047), steps over many turns, and continuous speed for a wheel [1][5].
- **Gears for a leader arm:** the 7.4 V version comes with 1/345, 1/191 and 1/147 gears. The SO-101's leader mixes them, so that a
  hand can move it [3].
- **Software:** [LeRobot](../../robot-learning/frameworks/lerobot.md) drives it directly.

**What it holds.** Plan with the rated torque, a third of stall. 0.98 N·m holds 0.25 kg at 0.4 m (computed), and the arm's own weight
counts. [Choose a low-cost arm](../../guides/choose-a-low-cost-arm.md) has a table for whole arms.

## Traps

- **The supply collapses when several joints work.** Six stalled servos ask for 16 A (computed). One team watched
  [XLeRobot's](../../robots/xlerobot.md) servo supply fall from 12.2 V to 0.3 V. Feed each arm from its own supply, and give the
  computer another one.
- **A 7.4 V servo on a 12 V supply** is over its range [2]. Label the plugs when a leader and a follower stand side by side.
- **Wheels turn slowly.** At 45 rpm a 100 mm wheel does 0.24 m/s with no load (computed). For more, see
  [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).
- **Play in the gears adds up along an arm.** [AhaRobot](../../robots/aharobot.md) puts two servos against each other in every joint
  to take it out.
- **No brake.** The arm sinks when the power goes.

## Alternatives

- [Dynamixel X](robotis-dynamixel-x.md): torque control on most models and better documents, a small plastic one costs somewhat
  more than this servo, one that is stronger than this about eighteen times as much.
- [Damiao DM-J](damiao-dm-j.md): the next step up, for joints that need more than about 2 N·m all day.
- [Hobby PWM servo](pwm-servo.md): cheaper, but it reports nothing.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

## Sources

1. [Feetech: ST-3215-C018, 12 V 30 kg·cm servo](https://www.feetechrc.com/525603.html), accessed 2026-12-23
2. [Waveshare: ST3215 servo, both versions](https://www.waveshare.com/st3215-servo.htm), accessed 2026-12-23
3. [SO-ARM100 README: parts lists and notes on the servo versions](https://github.com/TheRobotStudio/SO-ARM100), accessed 2026-12-23
4. [Feetech: ST-3250-C001, 12 V 50 kg·cm servo](https://www.feetechrc.com/562636.html), accessed 2026-12-23
5. [Waveshare wiki: ST3215 servo](https://www.waveshare.com/wiki/ST3215_Servo), accessed 2026-12-23
