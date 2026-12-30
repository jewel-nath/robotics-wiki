---
type: part
name: Feetech STS3215 and its family
summary: Feetech's 55 g serial-bus servo with a 360° magnetic encoder, 2.9 N·m stall and 1.0 N·m rated torque in its 12 V version; the joint motor of most low-cost open arms, chained on one three-wire bus; with its larger and smaller sisters, from the 13 g SCS0009 to the STS3095 with 9.3 N·m.
tags: [lerobot, so-101]
keywords: [st3215-hs, acceleration, pwm-mode, quadruped, register-85, register-86, feetech, sts3215, c001, c018, c044, c046, sts3235, sts3250, sts3095, sts3025bl, scs0009, sc09, sm8512bl, rsbl85, rs485, st-3215-c018, serial-bus-servo, smart-servo, ttl, half-duplex, ser0070, ser0069, dfrobot]
kind: bus-servo
alternatives: [feetech-hls, robotis-dynamixel-x, damiao-dm-j, pwm-servo]
evidence: researched
last_verified: 2026-12-30
---

# Feetech STS3215 and its family

A smart servo: motor, metal gears, driver and a 12-bit absolute encoder in one 55 g case [1]. Many of them share one
three-wire bus, and each reports its position, speed, load, voltage and current. It suits arms that lift up to about half a
kilogram, and the wheels of light robots.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rated torque (N·m) | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Rated current (A) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STS3215, 12 V (ST-3215-C018) | Feetech | 0.98 | 2.94 | 45 | 4-14 | — | 2.7 | — | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$21.99](https://www.waveshare.com/st3215-servo.htm?sku=22414), 2026-12-25 | [2026-12-25](https://www.feetechrc.com/525603.html) | The price is that of the shop's 12 V version, SKU 22414. The shop names the torque and not Feetech's code. Its cheaper one is for 7.4 V |
| STS3215, 7.4 V (ST-3215-C001) | Feetech | 0.39 | 1.62 | 42 | 4-7.4 | — | 2 | 345 | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$20](https://www.seeedstudio.com/STS3215-19kg-cm-7-4V-Serial-Servo-p-6338.html), 2026-12-25 | [2026-12-25](https://files.seeedstudio.com/wiki/reComputer-Jetson/lerobot/STS3215-C001-20230624.pdf) | Torque, speed and current at 6 V, by the data sheet. The SO-101's parts list names $13.89 for it on a marketplace |
| STS3215, 7.4 V, gears 1/191 (ST-3215-C044) | Feetech | 0.78 | 2.38 | 73 | 5-8.4 | — | 3.2 | 191 | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$20](https://www.seeedstudio.com/Feetech-ST-3215-C044-Heavy-Duty-Servo-7-4V-1-191-Gear-Reduction-p-6460.html), 2026-12-25 | [2026-12-25](https://files.seeedstudio.com/products/Feetech/101090141_Feetech_ST-3215-C044_Datasheet.pdf) | Torque, speed and current at 6 V. It protects itself only above 16 V, so 12 V by mistake can burn it |
| STS3215, 7.4 V, gears 1/147 (ST-3215-C046) | Feetech | 0.3 | 0.9 | 90 | 5-8.4 | — | 2.6 | 147 | 4,096 | 55 | 45.2 × 24.7 × 35 | TTL bus | [$20](https://www.seeedstudio.com/Feetech-ST-3215-C046-Standard-Torque-Servo-7-4V-1-147-Gear-Reduction-p-6461.html), 2026-12-25 | [2026-12-25](https://files.seeedstudio.com/products/Feetech/101090142_Feetech_ST-3215-C046_Datasheet.pdf) | Torque, speed and current at 6 V. It protects itself only above 16 V, so 12 V by mistake can burn it |
| ST3215-HS | Waveshare | 0.59 | 1.96 | 106 | 6-12.6 | 0.8 | 2.4 | 345 | 4,096 | 68 | 45.22 × 24.72 × 35 | TTL bus | [$21.99](https://www.waveshare.com/st3215-hs-servo-motor.htm), 2026-12-30 | [2026-12-30](https://docs.waveshare.com/ST3215-HS_Servo_Motor) | At 12 V. The mass is that of the shop, perhaps with its packing |
| STS3250 (ST-3250-C001) | Feetech | 1.57 | 4.9 | 75 | 6-12 | — | 4.2 | — | 4,096 | 74.5 | 45.22 × 24.72 × 35 | TTL bus | [$97](https://aifitlab.com/products/feetech-sts3250-servo-motor), 2026-12-25 | [2026-12-24](https://www.feetechrc.com/562636.html) | 0.133 s for 60°. Without its bracket, as C002, $88. The parts list of SO-ARM 102 names $45 to $63 for it |
| STS3235 (ST-3235-C001) | Feetech | 0.98 | 2.94 | 45 | 6-12 | — | 2.7 | — | 4,096 | 70.5 | 45.22 × 24.72 × 35 | TTL bus | [$41.99](https://www.waveshare.com/st3235-servo.htm), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/12v-30kg-metal-shell-metal-tooth-iron-core-motor-magnetic-coding-double-shaft-ttl-series-steering-gear) | 0.222 s for 60° |
| STS3095, 12 V (ST-3095-C002) | Feetech | 2.21 | 9.32 | 31 | 12 | — | 9.8 | — | 4,096 | 194.5 | 30 × 65 × 48 | TTL bus | [$140](https://aifitlab.com/products/feetech-sts3095-servo-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/feetech-sts3095-servo-motor), a seller's figures | — |
| STS3095, 7.4 V (ST-3095-C001) | Feetech | 2.21 | 9.32 | 35 | 6-9 | — | 9.5 | 399 | 4,096 | 194.5 | 30 × 65 × 48 | TTL bus | [$136](https://aifitlab.com/products/feetech-sts3095-servo-motor), 2026-12-24 | [2026-12-24](https://www.feetech.cn/Data/feetechrc/upload/file/20260622/6391772399568934299631399.pdf) | Torque and speed at 7.4 V. Supply from its data sheet: Feetech's shop page says 6 to 12 V |
| STS3025BL (ST-3025-C002) | Feetech | 0.98 | 3.92 | 85 | 12 | — | 4.4 | — | 4,096 | 89 | 40 × 20 × 40 | TTL bus | [$76.99](https://www.waveshare.com/st3025-servo.htm), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/12v-40kg-metal-tooth-large-torque-brushless-motor-magnetic-coding-double-shaft-ttl-series-steering-gear) | The C001 of the same name turns at 170 rpm with half the torque |
| SCS0009 (SC-0090-C001) | Feetech | 0.07 | 0.23 | 100 | 4-7.4 | — | 1 | — | — | 13.2 | 23.2 × 12.1 × 25.25 | TTL bus | [$9](https://www.seeedstudio.com/Feetech-SCS0009-Servo-p-6535.html), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/6v-23kg-serial-bus-steering-gear_65522) | Torque and speed at 6 V. Turns 300°, in 1,024 steps |
| SM8512BL (SM-8512-C001) | Feetech | 2.75 | 8.34 | 60 | 12 | — | 7.9 | — | 4,096 | 215 | 62 × 34 × 47 | RS485 | [$212](https://aifitlab.com/products/feetech-sm8512bl-servo-motor), 2026-12-25 | [2026-12-24](https://www.feetechrc.com/12v-85-kgcm-serial-rs485-bus-steering-gear) | 0.167 s for 60° |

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
| a leg | the 12 V STS3215, after you have [lifted its limit of acceleration](#in-a-walking-robot). By the sheets the C044 at 7.4 V or Waveshare's ST3215-HS fit better, being about twice as fast, but we found no walking robot and no measured motor model with either |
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
**At 7.4 V, from two lithium cells,** the sheets give the C044 27.4 kg·cm (2.69 N·m) stall, 9 kg·cm (0.88 N·m) rated and 86 rpm [10], and the C046 14.4 (1.41), 4.8 (0.47) and 106 rpm [15]. The gears of both are of copper [10][15].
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
it reports is the power it gives, not a torque; the current comes in steps of 6.5 mA. **That current is what the servo takes from the supply, not what flows in the motor.** Holding 0.865 N·m one servo reported 0.084 A, where its motor needs about 0.5 A. Divide it by the share of full power
(the load, in thousandths) to get the motor's; the builder of a robot dog found this out over seven loads and two voltages [16]. Other registers that an arm needs:

| Register | Does | As delivered |
|---|---|---|
| 21, 22, 23 | P, D, I | P 32, I 0; [LeRobot writes P = 16](../../concepts/why-a-servo-arm-sags.md) |
| 26, 27 | dead zone, in counts | 1 |
| 40 | 0 motor free, 1 on, **2 damped: it gives way slowly** | 0 |
| 41, 85, 86 | acceleration of the goal inside the servo, in 100 counts/s². 85 is the upper limit of 41. With 41 at 0 the limit is 86 times 85, and with that at 0 too there is none. 85 and 86 stand in no table [12] | 0, 50, 1: 7.7 rad/s²; LeRobot writes 254 to 41 and 85, 39 rad/s². [Why legs need more](#in-a-walking-robot) |
| 48 | torque limit, in thousandths; from 16 at power-on | 1000 |
| 28, 34 to 36 | limit of the current; torque after an overload, the time until then and its threshold | 511, 20 %, 2 s, 80 % |
| 55 | 0 lets a write stay after power-off, 1 does not | 1 |

**What it holds.** Plan with the rated torque, a third of stall, and a quarter for the 7.4 V one: [size a joint](../../concepts/size-an-arm-joint.md). 0.98 N·m holds 0.25 kg at 0.4 m (computed), and the arm's own weight
counts. [Choose a low-cost arm](../../guides/choose-a-low-cost-arm.md) has a table for whole arms.

## In a walking robot

**As it is delivered, the servo is too slow for a trot, and not because the motor is weak.** Its position loop does not run to your goal. It follows a goal of its own that may speed up by only 7.7 rad/s² [12][16]; two other teams fitted 8.5 to their steps [17][18]. So a swing of ±15° comes out at 74 % once a second,
25 % twice a second and 7 % five times a second [16]. A policy that does not know this learns quick steps in simulation, and on the floor the robot rocks in place [19]. There are two ways out:

| Way | How | What it gave | What it costs |
|---|---|---|---|
| **A. PWM mode,** register 33 = 2, the power in register 44 | your own program closes the position loop, 165 to 250 times a second | 20° in 116 ms in place of 366 [17]. ±15° three times a second at 95 % [16] | all servos read and written in each round; the traps below |
| **B. Lift the limit,** registers 85, then 41 (or 86) at 0 | the servo keeps its own loop and its guards | 0.3 rad to 90 % in 83 to 97 ms in place of 338, on one free servo; 88 ms with 220 g on an arm of 100 mm (computed from raw files [20]) | the motor asks for more current at each step, and heat and wear in a leg have not been measured |

- **Who walks with which:** three dogs with four legs walk with way A by a learned policy: [mcdog](../../robots/mcdog.md), [smalldog](../../robots/smalldog.md) and [OpenRoboticDog](../../robots/openroboticdog.md), which drives only thighs and knees so. **[Open Duck Mini](../../robots/open-duck-mini.md), on two legs, walks in position mode**
  and writes 0 to registers 85 and 41 when a motor is set up [21]. We found no four-legged one that walks with way B.
- **Write 85 before 41,** because the servo applies the limit when 41 is written [12], and do it after each start: BAM's authors do so after every power-up [12]. In the raw files 254 in register 85 changed nothing until the servo had been switched off and on; then the step took 177 ms [20]. That may be why mcdog saw no gain from it [17].
- **Then measure your own servo:** a step of 0.3 rad, the leg hanging. All this is from firmware 3.10 at 12 V [12].

**Traps of PWM mode:**

- **The guard against overload is off.** Only the current guard is left: 2 A for 2 s, and then the joint is dead until you switch torque off [16]. Your own limit has to act first. smalldog's program can cap the hip at 60 % of full power, since its printed hip brackets broke when the feet gripped [22].
- **The position comes without the stored offset** of register 31. On OpenRoboticDog this put every joint 85 counts, 7.5°, off [18].
- **Writing a power switches torque on by itself** [19]. mcdog brakes when no order has come for 50 ms and lets go after 0.5 s [17]. Without such a watchdog count on the joint keeping its last power.

**Measured by the builders of those dogs,** all at 12 V. Use them for a simulator, and vary them widely:

| Quantity | smalldog, on a bench [16] | mcdog, on the robot [17] | OpenRoboticDog-RL [18] |
|---|---|---|---|
| Torque with the shaft blocked | about 3.2 N·m cold, for less than 2 s; about 2.3 N·m held | — | — |
| Fastest, in PWM mode | 5.0 rad/s | about 4.5 rad/s | 5.06 rad/s |
| Inertia of the rotor, felt behind the gears | 0.0165 kg·m² | about 0.01, poorly known | 0.0121 kg·m² |
| Friction | 0.12 to 0.19 N·m, plus 0.25 to 0.38 N·m for each N·m that it carries, on four servos | 0.06 to 0.10 N·m | in the damping |
| Play | 0.50° | — | — |

- **An older figure of 4.5 N·m on smalldog's page is withdrawn** by its author [16].
- **The sensor sits behind the gears,** so the reading shows the play [16].
- **It loses about 62 % of the torque when it is pushed from outside** [16]. No leg with it is soft: the heavy rotor makes a hard step.
- **The stiffness falls with the battery,** by 21 % from a full to an empty pack of three cells (computed by its author [16]).
- **All twelve on one bus:** 221 rounds a second, [measured](../../concepts/how-fast-a-bus-is.md#what-others-measured).

## Traps

- **The thermometer shows false peaks** of up to 150 °C for single readings while the motor works. Two teams found it and take the middle one of nine readings [17][22].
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
12. [Rhoban: bam, the STS3215's acceleration profile, measured on firmware 3.10](https://bam.readthedocs.io/en/latest/usage/actuators.html), accessed 2026-12-30
13. [Robonine: practical comparison of smart serial servo motors](https://robonine.com/smart-serial-servo-motor-comparison-robotics/), accessed 2026-12-27
14. [Robonine: testing of the STS3215, backlash, repeatability and torque](https://robonine.com/testing-of-feetech-sts3215-servomotor-backlash-repeatability-and-torque/), accessed 2026-12-27
15. [Feetech: data sheet of the ST-3215-C046](https://files.seeedstudio.com/products/Feetech/101090142_Feetech_ST-3215-C046_Datasheet.pdf), accessed 2026-12-30
16. [smalldog: measured parameters of the ST3215, 12 V, September 2026; no licence](https://github.com/alarin/smalldog/blob/350e96cda6696a93522e073bab983266ed27a7aa/ST3215_STS3215_measured_parameters.md), accessed 2026-12-30
17. [mcdog: sim-to-real and system identification, November 2026](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/sim2real.md), accessed 2026-12-30
18. [OpenRoboticDog-RL: servo data sheet, October 2026](https://github.com/jounw/OpenRoboticDog-RL/blob/675423972882234419d6efd05e1e7975901290e4/rl/sim/sysid/SERVO_DATASHEET.md), accessed 2026-12-30
19. [smalldog: fast servos, the dance in place and the way out](https://github.com/alarin/smalldog/blob/350e96cda6696a93522e073bab983266ed27a7aa/ideas/FAST_SERVOS.md), accessed 2026-12-30
20. [bbot: raw files of steps of one STS3215, December 2026](https://github.com/mathieudenelle/bbot/tree/main/sim/banc), accessed 2026-12-30; middle values of 12 steps at 12 V, worked out twice with two programs that agree within 6 ms
21. [Open Duck Mini runtime: configure_motor.py](https://github.com/apirrone/Open_Duck_Mini_Runtime/blob/32c10f5/scripts/configure_motor.py), accessed 2026-12-30
22. [smalldog: the hardware side, its guards and the broken brackets](https://github.com/alarin/smalldog/blob/350e96cda6696a93522e073bab983266ed27a7aa/robot/README.md), accessed 2026-12-30
