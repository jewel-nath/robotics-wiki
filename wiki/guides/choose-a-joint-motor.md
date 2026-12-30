---
type: guide
name: Choose a joint motor
summary: Which motor to put in the joints of an arm, hand, head or leg - hobby servos, Feetech and Dynamixel bus servos, or Damiao, RobStride and CubeMars CAN motors - by the torque it holds all day, its price, its mass and what happens when the power goes.
tags: [can-bus, torque-control]
keywords: [md-300-150, j288, st3215-hs, gim4305, dm-j3507, rotor-inertia, joint-motor, actuator, servo, feetech, dynamixel, damiao, robstride, cubemars, hightorque, myactuator, qdd, can, torque, sizing, arm, hand, leg, brake]
question: Which motor should turn my robot's joints?
options: [pwm-servo, feetech-sts3215, robotis-dynamixel-x, damiao-dm-j, odrive, mjbots-moteus]
recommendation: "Feetech STS3215 bus servos for arms that lift up to about 300 g; Dynamixel XL330 or XC330 where fingers need force control; Damiao DM-J motors on CAN for one to three kilograms; RobStride 03 or 04 for shoulders, waists and legs that need 20 to 40 N·m all day; hobby servos only for things that carry nothing."
evidence: researched
last_verified: 2026-12-30
---

# Choose a joint motor

For the joints of arms, hands, heads, waists and legs. For wheels see [Choose a base and its motors](choose-a-base-and-its-motors.md).

## Short answer

| The joint must hold all day | Take | About |
|---|---|---|
| nothing: ears, eyes, a flag | [hobby PWM servo](../components/motors/pwm-servo.md) | $6 to $20 |
| up to 0.2 N·m, with feeling: a finger, a small head | [Dynamixel XL330 or XC330](../components/motors/robotis-dynamixel-x.md) | $27, $103 |
| up to 1 N·m: a desk arm | [Feetech STS3215](../components/motors/feetech-sts3215.md) | $17 to $22 |
| up to 1.6 N·m, in the same space | Feetech STS3250 | $45 to $63 |
| 1.6 to 5 N·m, and it must yield to a push | RobStride EduLite 05, RobStride 00 | $80, $125 |
| 3 to 9 N·m: wrist and elbow of a kilogram-class arm | [Damiao DM-J4310, DM-J4340P](../components/motors/damiao-dm-j.md) | $120, $175 |
| 11 to 14 N·m: a strong elbow | RobStride 06, RobStride 10P | $210, $199 |
| 20 N·m: its shoulder | Damiao DM-J8009P or RobStride 03 | $395, $225 |
| 40 N·m: a waist, a leg | RobStride 04 | $255 |

## Work out the torque

For each joint, add up **mass × 9.81 × how far it is from the joint, measured level**, with the arm stretched out. An example: a hand and a
load of 0.8 kg at 0.5 m, and an arm of 0.6 kg with its middle at 0.25 m, ask the shoulder for 3.9 + 1.5 = 5.4 N·m (computed).
[The calculator](../concepts/size-an-arm-joint.md) does it with your numbers, in kg·cm too.

- **Compare it with the rated torque,** which a motor holds all day. Peak and stall torque last seconds:
  [how many](../concepts/motor-heat.md).
- **Leave half in reserve** for moving, friction and what you forgot. The example wants a motor of about 8 N·m, so a DM-J4340P.
- **No rated torque in the sheet?** Take a third of stall. Feetech's own figures are in that ratio [1].
- **Every motor near the hand is a load for the shoulder.** Work from the hand inwards, and do the sum again when a motor changes.

## The motors side by side

| Motor | All day / peak | Mass | All-day torque for each kg | Price | Price for each N·m, all day | Supply, bus |
|---|---|---|---|---|---|---|
| Feetech STS3215, 12 V | 0.98 / 2.9 N·m [1] | 55 g | 18 | $22 at most | $22 | 12 V, serial |
| Feetech STS3250 | 1.57 / 4.9 N·m [2] | 75 g | 21 | $45 to $63 [3] | $29 to $40 | 12 V, serial |
| Dynamixel XL330-M288 | 0.17* / 0.52 N·m | 18 g | 10 | $27 | $159 | 5 V, serial |
| Dynamixel XL430-W250 | 0.47* / 1.4 N·m | 57 g | 8 | $27 | $59 | 12 V, serial |
| Dynamixel XM430-W350 | 1.4* / 4.1 N·m | 82 g | 17 | $310 [4] | $227 | 12 V, serial |
| Dynamixel XM540-W270 | 3.5* / 10.6 N·m | 165 g | 21 | $483 [5] | $137 | 12 V, serial |
| Damiao DM-J4310-2EC | 3 / 7 N·m | 300 g | 10 | $120 | $40 | 24 V, CAN |
| Damiao DM-J4340P-2EC | 9 / 27 N·m | 375 g | 24 | $175 | $19 | 24 V, CAN |
| Damiao DM-J8009P-2EC | 20 / 40 N·m | 963 g | 21 | $395 [6] | $20 | 24 V (24 to 48), CAN |
| CubeMars AK70-10 | 8.3 / 24.8 N·m [7] | 621 g | 13 | $399 [7] | $48 | 24 or 48 V, CAN |
| RobStride 03 | 20 / 60 N·m [8] | 880 g | 23 | $225 [8] | $11 | 48 V (24 to 60 [9]), CAN |
| RobStride 04 | 40 / 120 N·m [10] | 1,420 g | 28 | $255 [10] | $6 | 48 V (24 to 60 [9]), CAN |

\* A third of stall torque, because ROBOTIS gives no rated figure. Figures without a number are on the motors' own pages. Prices on
2026-12-23, one piece, those of RobStride on 2026-12-29; the DM-J8009P was out of stock on the first day.

**RobStride rates its motors on a metal plate** that takes the heat away: 215 x 220 mm for the 03, 345 x 345 mm for the 04, which on a smaller one of 220 x 200 mm keeps only 35 N·m [9]. In a printed housing expect less.
**More motors with their figures,** such as the RobStride 01, 02, 06 and 10P, HighTorque's and MyActuator's, are in [the list](../components/motors/README.md). For HighTorque look at the generation, and for MyActuator at the maker's sheet: the notes there say why.

**What it shows:** Feetech is the cheapest way into arms, Dynamixel costs three to ten times as much for each newton metre, and big CAN
motors are cheaper for their strength than small ones. RobStride sells the most torque for the money, at 48 V.

## What else decides

- **Force control.** To feel a touch or yield to a hand, the motor must take a torque command. All the CAN motors do; so do the Dynamixel
  XL330, XC330 and XM models. Feetech's STS servos and the XL430 do not. Feetech's
  [HLS series](../components/motors/feetech-hls.md) can hold a torque that you set, which is enough for a gripper [11].
- **Easy to push back.** Low gearing, 6:1 to 10:1, lets a person move the arm and forgives a knock. High gearing, such as Feetech's 345:1 or
  the 4340's 40:1, holds better and breaks sooner. [Why the ratio counts squared](../concepts/gears-and-quasi-direct-drive.md).
- **Learning from demonstrations** needs the measured angle of every joint, so no hobby servos. The software matters as much:
  [LeRobot](../robot-learning/frameworks/lerobot.md) knows Feetech and Dynamixel out of the box.
- **Supply.** Six small servos fit a 12 V, 10 A supply. A pair of CAN arms needs a 24 V battery or a strong supply, fuses and thick wire:
  [Size the power and the emergency stop](size-the-power-and-the-emergency-stop.md).
- **The adapter.** A computer reaches CAN motors through a [CAN adapter](../components/communication/can.md), serial servos through a
  [servo adapter](../components/motor-drivers/servo-adapter.md).
- **Wiring.** Serial servos and CAN motors are chained, so one cable carries the current of all motors behind it. Feed long chains from
  both ends.

## When the power goes

**None of the motors in the table has a brake.** An arm falls on its hand, on the table or on somebody's fingers. Choose one of these before you build:

- a **rest pose** in which nothing can fall far, and software that goes there before it switches off;
- a **stop that holds first and cuts the power a second later;**
- a **spring or a counterweight** at the shoulder, which also lets you take a smaller motor;
- a **motor with a brake** for joints that carry a person's weight or stand above people. ROBOTIS sells its strong YM motors with one:
  [Dynamixel Y and P](../components/motors/robotis-dynamixel-y-p.md).

## When the answer changes

- **A shoulder of an STS3215 arm is too weak:** the [STS3095](../components/motors/feetech-sts3215.md) speaks on the same bus and gives 2.2 N·m
  all day.
- **You repair a kit** from Hiwonder or Yahboom: most of their servos have [languages of their own](../components/motors/hiwonder-yahboom-bus-servo.md). Hiwonder's newer ones with a magnet speak Feetech's.
- **You build one of the open arms:** take the motor in its parts list. Another one means new parts, limits and tuning.
  [Choose a low-cost arm](choose-a-low-cost-arm.md) compares them.
- **A shoulder is a little too weak:** two servos on one axle, as in [AhaRobot](../robots/aharobot.md), or a spring, before a new kind of motor.
- **Legs of a small walking robot:** speed and a light rotor count more than strength, and the STS3215 needs a setting changed first. [Choose the joints of a small walking robot](choose-the-joints-of-a-small-walking-robot.md) has the sums, and the small joints that are made for legs.
- **Legs that jump:** peak torque and speed count, not rated torque. Look at the motors of [legged robots](../robots/README.md).
- **You have a good bare motor:** an [ODrive S1](../components/motor-drivers/odrive.md) or a [moteus](../components/motor-drivers/mjbots-moteus.md) turns it into a joint, with work.

## Sources

1. [Feetech: ST-3215-C018](https://www.feetechrc.com/525603.html), accessed 2026-12-23
2. [Feetech: ST-3250-C001](https://www.feetechrc.com/562636.html), accessed 2026-12-23
3. [SO-ARM 102 parts list, with STS3250 prices](https://github.com/roboninecom/SO-ARM102/blob/main/docs/bom.md), accessed 2026-12-18
4. [ROBOTIS US: XM430-W350-T](https://robotis.us/products/dynamixel-xm430-w350-t), accessed 2026-12-23
5. [ROBOTIS US: XM540-W270-T](https://robotis.us/products/dynamixel-xm540-w270-t), accessed 2026-12-23
6. [AIFITLAB: DM-J8009P-2EC](https://aifitlab.com/collections/damiao/products/damiao-dm-j8009p-2ec-servo-motor), accessed 2026-12-23
7. [CubeMars: AK70-10 KV100](https://www.cubemars.com/product/ak70-10-kv100-robotic-actuator.html), accessed 2026-12-23
8. [Seeed: RobStride 03](https://www.seeedstudio.com/Robostride-03-Actuator-p-6774.html), accessed 2026-12-29
9. [RobStride: manuals of the 03 (October 2026) and the 04 (December 2026)](https://github.com/RobStride/Product_Information), accessed 2026-12-29
10. [Seeed: RobStride 04](https://www.seeedstudio.com/Robostride-04-Actuator-p-6775.html), accessed 2026-12-29
11. [Feetech: HL-3930-C001](https://www.feetechrc.com/705193), accessed 2026-12-24
