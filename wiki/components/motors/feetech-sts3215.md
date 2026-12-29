---
type: part
name: Feetech STS3215 and its family
summary: Feetech's 55 g serial-bus servo with a 360° magnetic encoder, 2.9 N·m stall and 1.0 N·m rated torque in its 12 V version; the joint motor of most low-cost open arms, chained on one three-wire bus; with its larger and smaller sisters, from the 13 g SCS0009 to the STS3095 with 9.3 N·m.
tags: [lerobot, so-101]
keywords: [feetech, sts3215, c001, c018, c044, c046, sts3235, sts3250, sts3095, sts3025bl, scs0009, sc09, sm8512bl, rsbl85, rs485, st-3215-c018, serial-bus-servo, smart-servo, ttl, half-duplex, ser0070, ser0069, dfrobot]
kind: bus-servo
alternatives: [feetech-hls, robotis-dynamixel-x, damiao-dm-j, pwm-servo]
evidence: researched
last_verified: 2026-12-24
---

# Feetech STS3215 and its family

A smart servo: motor, metal gears, driver and a 12-bit absolute encoder in one 55 g case [1]. Many of them share one
three-wire bus, and each reports its position, speed, load, voltage and current. It suits arms that lift up to about half a
kilogram, and the wheels of light robots.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Rated torque (N·m) | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STS3215, 12 V (ST-3215-C018) | 0.98 | 2.94 | 45 | 4-14 | 2.7 | — | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$21.99](https://www.waveshare.com/st3215-servo.htm?sku=22414), 2026-12-25 | [2026-12-25](https://www.feetechrc.com/525603.html) | The price is that of the shop's 12 V version, SKU 22414. The shop names the torque and not Feetech's code. Its cheaper one is for 7.4 V |
| STS3215, 7.4 V (ST-3215-C001) | 0.39 | 1.62 | 42 | 4-7.4 | 2 | 345 | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$20](https://www.seeedstudio.com/STS3215-19kg-cm-7-4V-Serial-Servo-p-6338.html), 2026-12-25 | [2026-12-25](https://files.seeedstudio.com/wiki/reComputer-Jetson/lerobot/STS3215-C001-20230624.pdf) | Torque, speed and current at 6 V, by the data sheet. The SO-101's parts list names $13.89 for it on a marketplace |
| STS3215, 7.4 V, gears 1/191 (ST-3215-C044) | 0.78 | 2.38 | 73 | 5-8.4 | 3.2 | 191 | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$20](https://www.seeedstudio.com/Feetech-ST-3215-C044-Heavy-Duty-Servo-7-4V-1-191-Gear-Reduction-p-6460.html), 2026-12-25 | [2026-12-25](https://files.seeedstudio.com/products/Feetech/101090141_Feetech_ST-3215-C044_Datasheet.pdf) | Torque, speed and current at 6 V. It protects itself only above 16 V, so 12 V by mistake can burn it |
| STS3215, 7.4 V, gears 1/147 (ST-3215-C046) | 0.3 | 0.9 | 90 | 5-8.4 | 2.6 | 147 | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$20](https://www.seeedstudio.com/Feetech-ST-3215-C046-Standard-Torque-Servo-7-4V-1-147-Gear-Reduction-p-6461.html), 2026-12-25 | [2026-12-25](https://files.seeedstudio.com/products/Feetech/101090142_Feetech_ST-3215-C046_Datasheet.pdf) | Torque, speed and current at 6 V. It protects itself only above 16 V, so 12 V by mistake can burn it |
| STS3250 (ST-3250-C001) | 1.57 | 4.9 | 75 | 6-12 | 4.2 | — | 4,096 | 74.5 | 45.22 × 24.72 × 35 | TTL bus | [$97](https://aifitlab.com/products/feetech-sts3250-servo-motor), 2026-12-25 | [2026-12-24](https://www.feetechrc.com/562636.html) | 0.133 s for 60°. Without its bracket, as C002, $88. The parts list of SO-ARM 102 names $45 to $63 for it |
| STS3235 (ST-3235-C001) | 0.98 | 2.94 | 45 | 6-12 | 2.7 | — | 4,096 | 70.5 | 45.22 × 24.72 × 35 | TTL bus | [$41.99](https://www.waveshare.com/st3235-servo.htm), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/12v-30kg-metal-shell-metal-tooth-iron-core-motor-magnetic-coding-double-shaft-ttl-series-steering-gear) | 0.222 s for 60° |
| STS3095, 12 V (ST-3095-C002) | 2.21 | 9.32 | 31 | 12 | 9.8 | — | 4,096 | 194.5 | 30 × 65 × 48 | TTL bus | [$140](https://aifitlab.com/products/feetech-sts3095-servo-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/feetech-sts3095-servo-motor), a seller's figures | — |
| STS3095, 7.4 V (ST-3095-C001) | 2.21 | 9.32 | 35 | 6-9 | 9.5 | 399 | 4,096 | 194.5 | 30 × 65 × 48 | TTL bus | [$136](https://aifitlab.com/products/feetech-sts3095-servo-motor), 2026-12-24 | [2026-12-24](https://www.feetech.cn/Data/feetechrc/upload/file/20260622/6391772399568934299631399.pdf) | Torque and speed at 7.4 V. Supply from its data sheet: Feetech's shop page says 6 to 12 V |
| STS3025BL (ST-3025-C002) | 0.98 | 3.92 | 85 | 12 | 4.4 | — | 4,096 | 89 | 40 × 20 × 40 | TTL bus | [$76.99](https://www.waveshare.com/st3025-servo.htm), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/12v-40kg-metal-tooth-large-torque-brushless-motor-magnetic-coding-double-shaft-ttl-series-steering-gear) | The C001 of the same name turns at 170 rpm with half the torque |
| SCS0009 (SC-0090-C001) | 0.07 | 0.23 | 100 | 4-7.4 | 1 | — | — | 13.2 | 23.2 × 12.1 × 25.25 | TTL bus | [$9](https://www.seeedstudio.com/Feetech-SCS0009-Servo-p-6535.html), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/6v-23kg-serial-bus-steering-gear_65522) | Torque and speed at 6 V. Turns 300°, in 1,024 steps |
| SM8512BL (SM-8512-C001) | 2.75 | 8.34 | 60 | 12 | 7.9 | — | 4,096 | 215 | 62 × 34 × 47 | RS485 | [$212](https://aifitlab.com/products/feetech-sm8512bl-servo-motor), 2026-12-25 | [2026-12-24](https://www.feetechrc.com/12v-85-kgcm-serial-rs485-bus-steering-gear) | 0.167 s for 60° |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| STS3215, 12 V (ST-3215-C018); STS3215, 7.4 V (ST-3215-C001); STS3215, 7.4 V, gears 1/191 (ST-3215-C044); STS3215, 7.4 V, gears 1/147 (ST-3215-C046) | [STEP](https://files.waveshare.com/upload/5/59/ST3215-3D.zip), by Waveshare, Waveshare sells this servo as ST3215 |
<!-- models:end -->

## Which one

| Joint | Take |
|---|---|
| a face, a finger, a small head | SCS0009: 13 g, 300° only |
| a desk arm | **STS3215** |
| the same, with less play and a cooler motor, by one test of one servo | STS3235, in aluminium with steel gears |
| a shoulder or elbow that is too weak | STS3250, in the same size, with the least play of all |
| a shoulder: [AlohaMini](../../robots/alohamini.md), [AM-ARM200](../../robots/am-arm200.md) | STS3095, 12 V |
| fast wheels | STS3025BL, brushless |
| a big joint on a long cable | SM8512BL on RS485 |
| a gripper that must not crush | the [HLS series](feetech-hls.md) |

Waveshare sells several of them under its own names: ST3215, ST3235, ST3025. DFRobot sells the ST3215 for a little less than Waveshare (2026-12-29): the SER0070 has the figures of the 12 V one, the SER0069 those of the 7.4 V one
([its page](https://www.dfrobot.com/product-2962.html)). Its SC09 and RSBL85-12 have the figures of the SCS0009 and the
SM8512BL.

## Specs

The torques above are converted from kg·cm (1 kg·cm = 0.0981 N·m). Feetech sells one case in several strengths. Order by the full code, because "STS3215" alone does not say which one you get.

| Figure | STS3215, 12 V (ST-3215-C018) | STS3215, 7.4 V | STS3250 (ST-3250-C001) |
|---|---|---|---|
| Stall torque in the shops' unit | 30 kg·cm [1] | 16.5 kg·cm at 6 V, 19.5 at 7.4 V, says the data sheet [9], and so do the SO-101's list [3] and Waveshare [2]. Feetech's web page says 19.5 at 6 V [6] | 50 kg·cm [4] |
| Rated torque in the shops' unit | 10 kg·cm [1] | 4 kg·cm at 6 V, 5 at 7.4 V [9]. The web page says 6.5 at 6 V [6] | 16 kg·cm [4] |
| Supply | 4 to 14 V says Feetech [1], 6 to 12.6 V says Waveshare [2] | 4 to 7.4 V [9][2]. Feetech's web page says 6 to 7.4 V [6] | 6 to 12 V [4] |
| Case, motor | plastic, iron core [1] | coreless [6]; its page calls the case plastic and aluminium | aluminium, coreless [4] |

All have 4,096 counts a turn, no end stop, and a bus speed of 38,400 baud to 1 Mbaud [1][4] and IDs from 0 to 253 [2].
The no-load speed of the 12 V one is Waveshare's figure [2]. What the STS3215 costs there depends on the version [2].

**Measured by somebody else.** Robonine put one servo of each kind on a bench at 12 V, with a hanging scale on a 10 cm lever [13]:

| Test | STS3215 | STS3235 | STS3250 | HLS3930M | HLS3950M |
|---|---|---|---|---|---|
| Strongest pull | 33 kg·cm, 2.8 A | 30, 2.4 A | 52, 4.7 A | 28, 2.4 A | 63, 6.0 A |
| Two minutes at | 22 kg·cm, 0.75 A | 22, 0.75 A | 35, 1.6 A | 22, 0.75 A | 35, 2.4 A |
| got warmer inside by | 10 °C | 5 °C | **25 °C** | 2 °C | 8 °C |
| Play, in counts and degrees | **8.75, 0.77°** | 5.0, 0.44° | **3.2, 0.28°** | 4.0, 0.35° | 6.5, 0.57° |

- **The sheets promise 0.5° of play at most.** The STS3215 misses that in each of their tests: 0.77° here, 0.57 and 0.87° in another [14]. Read the row of play as a hint: a single servo of each kind was pushed by hand while it held its place, so some of it is the
  position loop that gives way.
- **Full power kills.** Repeating the strongest pull burned the board of the STS3215 and the motor of the STS3250 [13].
- **How long the STS3215 holds:** 15 kg·cm, half as much again as its rating, for an hour at a steady 48 °C. Swinging back and forth it stayed at 60 °C; made to work harder, it came to 71 °C after
  110 minutes and ran badly from then on [14]. The sheet has a protection from 70 °C [9]. Do not count on it alone: watch the temperature yourself.

## Using it

- **Wiring:** one half-duplex serial wire, power and ground, from servo to servo. A PC needs a small bus adapter [3]:
  [Servo adapters](../motor-drivers/servo-adapter.md) says which, and what to do when no servo answers.
- **Give each servo its own number first.** They all leave the factory as ID 1, so connect one at a time while you set it [5].
- **Modes:** a position within one turn (0 to 4095, middle 2047), steps over many turns, and continuous speed for a wheel [1][5].
- **Gears for a leader arm:** the 7.4 V version comes with 1/345 (C001), 1/191 (C044) and 1/147 (C046) gears. The SO-101's leader mixes them, so
  that a hand can move it [3]. [Which joint gets which](../../guides/parts-for-a-desk-arm.md#why-they-fit).
- **Software:** [LeRobot](../../robot-learning/frameworks/lerobot.md) drives it directly.

**What runs inside** [11]. A position loop with P, I and D that sets the voltage on the motor; as delivered P is 32 and I is 0. Mode 0 holds a place, 1 a speed, 2 gives plain power (PWM), 3 makes steps. **There is no torque mode,** and the "load"
it reports is the power it gives, not a torque; the current comes in steps of 6.5 mA. Other registers that an arm needs:

| Register | Does | As delivered |
|---|---|---|
| 21, 22, 23 | P, D, I | P 32, I 0; [LeRobot writes P = 16](../../concepts/why-a-servo-arm-sags.md) |
| 26, 27 | dead zone, in counts | 1 |
| 40 | 0 motor free, 1 on, **2 damped: it gives way slowly** | 0 |
| 41, 85 | acceleration of the goal inside the servo, in 100 counts/s²; 85 is its upper limit and stands in no table [12] | 0, 50; LeRobot writes 254 to both, 39 rad/s² |
| 48 | torque limit, in thousandths; from 16 at power-on | 1000 |
| 28, 34 to 36 | limit of the current; torque after an overload, the time until then and its threshold | 511, 20 %, 2 s, 80 % |
| 55 | 0 lets a write stay after power-off, 1 does not | 1 |

**What it holds.** Plan with the rated torque, a third of stall, and a quarter for the 7.4 V one: [size a joint](../../concepts/size-an-arm-joint.md). 0.98 N·m holds 0.25 kg at 0.4 m (computed), and the arm's own weight
counts. [Choose a low-cost arm](../../guides/choose-a-low-cost-arm.md) has a table for whole arms.

## Traps

- **The supply collapses when several joints work.** Six stalled servos ask for 16 A (computed). One team watched
  [XLeRobot's](../../robots/xlerobot.md) servo supply fall from 12.2 V to 0.3 V. Feed each arm from its own supply, and give the
  computer another one.
- **A 7.4 V servo on a 12 V supply** is over its range [2]. The C001 switches its motor off above 8 V [9], the C044 and the C046 only above 16 V [10], so
  nothing saves them. Label the plugs when a leader and a follower stand side by side. LeRobot complains of the C001
  alone then: [what it looks like](../../guides/parts-for-a-desk-arm.md#traps).
- **It lets go by itself** after 2 seconds at 80 % of its stall torque or above 2 A, until it gets a new position, and above 70 °C [9][10]. The limits of load,
  current and voltage can be changed.
- **Shops show the lowest price first.** At Waveshare that is the 7.4 V version. Look at the price after you have chosen the voltage.
- **The STS3095 comes for 7.4 V and for 12 V,** and only the end of its code says which: C001 or C002. The data sheet of the C001 allows 6 to
  9 V [7], while Feetech's shop page for it says 6 to 12 V [8]. Go by the data sheet: 12 V may destroy it.
- **Other models, other plugs and wires.** The SM servos speak RS485 on four wires and need an adapter with that plug:
  [Servo adapters](../motor-drivers/servo-adapter.md).
- **Wheels turn slowly.** At 45 rpm a 100 mm wheel does 0.24 m/s with no load (computed). For more, see
  [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).
- **Play in the gears adds up along an arm.** [AhaRobot](../../robots/aharobot.md) puts two servos against each other in every joint
  to take it out.
- **No brake.** The arm sinks when the power goes.

## Alternatives

- [Feetech HLS](feetech-hls.md): the same bus and cases, with a torque you can set.
- [Hiwonder and Yahboom](hiwonder-yahboom-bus-servo.md): similar servos of the robot kits, mostly with other serial languages. Hiwonder's HX-30HM speaks that of the STS3215, says its maker, for a little less money and without a rated torque in its table.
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
6. [Feetech: ST-3215-C001, 7.4 V 19 kg·cm servo](https://www.feetechrc.com/74v-19-kgcm-plastic-case-metal-tooth-magnetic-code-double-axis-ttl-series-steering-gear), accessed 2026-12-24
7. [Feetech: data sheet of the STS3095-C001](https://www.feetech.cn/Data/feetechrc/upload/file/20260622/6391772399568934299631399.pdf), accessed 2026-12-24
8. [Feetech: ST-3095-C001](https://www.feetechrc.com/555959), accessed 2026-12-24
9. [Feetech: data sheet of the STS3215, 7.4 V, 1/345](https://files.seeedstudio.com/wiki/reComputer-Jetson/lerobot/STS3215-C001-20230624.pdf), accessed 2026-12-25
10. [Feetech: data sheet of the ST-3215-C044](https://files.seeedstudio.com/products/Feetech/101090141_Feetech_ST-3215-C044_Datasheet.pdf), accessed 2026-12-25; the C046 has the same limits
11. [Waveshare: memory table of the ST servos](https://docs.waveshare.com/Memory_Map_Explanation/ST_Servo_Memory_Map_Explanation), accessed 2026-12-27; P as delivered from [LeRobot issue 3400](https://github.com/huggingface/lerobot/issues/3400)
12. [Rhoban: bam, the STS3215's acceleration profile, measured on firmware 3.10](https://bam.readthedocs.io/en/latest/usage/actuators.html), accessed 2026-12-27
13. [Robonine: practical comparison of smart serial servo motors](https://robonine.com/smart-serial-servo-motor-comparison-robotics/), accessed 2026-12-27
14. [Robonine: testing of the STS3215, backlash, repeatability and torque](https://robonine.com/testing-of-feetech-sts3215-servomotor-backlash-repeatability-and-torque/), accessed 2026-12-27
