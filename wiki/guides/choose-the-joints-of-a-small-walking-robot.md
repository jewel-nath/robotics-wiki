---
type: guide
name: Choose the joints of a small walking robot
summary: "PWM servo, serial bus servo or brushless joint for a robot dog of 0.2 to 5 kg; 8 joints or 12; which servo carries which mass and leg length, computed and compared with real dogs; what one can research with each; and what the step to brushless costs."
tags: [torque-control, sim-to-real, low-cost, can-bus]
keywords: [robot-dog, quadruped, leg, servo, bus-servo, pwm-servo, brushless, qdd, sts3215, xl330, md-300-150, st3215-hs, j288, gim4305, gim3505, dm-j3507, edulite, 8-dof, 12-dof, hip-abduction, reflected-inertia, gear-failure]
question: Which joints should a small walking robot have, and how many?
options: [pwm-servo, feetech-sts3215, robotis-dynamixel-x, damiao-dm-j, robstride-edulite-05]
recommendation: "Twelve joints that report their angle. About 0.5 kg on legs of 60 mm: Dynamixel XL330. About 1.3 to 1.5 kg on legs of 80 to 100 mm: Feetech STS3215 at 12 V, driven past its limit of acceleration. Brushless joints when it shall jump, carry or feel the ground, from about $1,000 for the joints alone. PWM servos only for a toy or a first lesson."
evidence: researched
last_verified: 2026-12-30
---

# Choose the joints of a small walking robot

For somebody who builds a robot dog of 0.2 to 5 kg and wants more from it than a stored gait. A finished one to buy or to copy: [Choose a robot dog](choose-a-robot-dog.md). Two arms, a hand or a head: [Choose a joint motor](choose-a-joint-motor.md).

## Short answer

| You want | Take | Twelve joints cost |
|---|---|---|
| a first robot that walks, or a toy | [MG90S and other PWM servos](../components/motors/pwm-servo.md), eight of them | about $21 for eight |
| **to teach a small dog to walk, on a desk** | [Dynamixel XL330-M288](../components/motors/robotis-dynamixel-x.md): about 0.5 to 0.6 kg, links of 60 mm | $330 |
| **the same, sturdier and for less money** | [Feetech STS3215 at 12 V](../components/motors/feetech-sts3215.md): about 1.3 to 1.5 kg, links of 80 to 100 mm | $264 |
| to jump, carry something, feel the ground or go outdoors | brushless joints on CAN: [below](#the-step-to-brushless) | $960 to $1,320 |

Component prices are of 2026-12-24 to 2026-12-30, one piece, without freight. Each stands with its link in [the list of motors](../components/motors/README.md).

**Two things decide it, and neither is strength:** whether the joint tells its angle, and how sharply it can speed up.

## Does it tell its angle?

| Joint | What the program knows | What you can research with it |
|---|---|---|
| PWM servo | only what it ordered | gaits by formula. Learned walks half blind, from the motion sensor and the last orders: [Py-Apple Dog](../robots/py-apple-dog.md) and Petoi's [Bittle](../robots/petoi-nybble-bittle.md) have done it. No force, no fault, no log of what the leg did |
| PWM servo with the potentiometer led out | the angle, as a voltage | a little more. [Twelve servos to open and to solder](../components/motors/pwm-servo.md) |
| Bus servo: STS3215 | angle, speed, share of power, supply current, heat | learned walking with a measured motor model, falls and getting up, delay, wear. No torque command: power in PWM mode comes close |
| Bus servo with current control: XL330, XC330, HLS3915M | the same and the motor's current | that, and soft joints, within what the gears let through |
| Brushless, 6:1 to 10:1 | angle, speed, torque | model-based control, jumping, contact felt through the motor, a payload |

**Every small dog that publishes a table of its falls or its speeds has joints that report** ([Mini Pupper 4](../robots/mini-pupper.md), [MiNI-Q](../robots/q8bot.md)). Blind dogs show films.

## Eight joints or twelve?

Eight joints move each leg forward and back. Twelve also move it sideways.

| It shall | 8 joints | 12 joints |
|---|---|---|
| trot, jump, sit | yes: [Q8bot](../robots/q8bot.md) trots at 0.43 m/s and jumps 7 cm [1] | yes |
| turn on the spot | hardly. MiNI-Q "cannot generate yaw from a standstill without a large initial excursion" that breaks the feet loose [2] | yes: 1.36 rad/s on Mini Pupper 4 [3] |
| step aside | no | yes, slowly: 0.07 to 0.10 m/s on Mini Pupper 4 [3] |
| keep its line | it drifts, more or less by the floor; its authors name the missing joint as the cause [2] | corrects it |
| catch a push from the side | only by the width of its stance | puts a foot out (our reasoning, no test found) |

- **Take twelve when it shall learn.** The usual task has three orders: ahead, aside, turn. The ready tasks are written for dogs with twelve.
- **Eight save a third of the servo money** and 0.07 to 0.27 kg. The load on the others falls by about a sixth (computed). Enough for a class, a swarm or a first robot.
- **The joint for sideways is the one that wears.** On Mini Pupper 4 its gears are "the robot's weak part", says the maker [4].

## Which servo carries which dog

Computed for a trot at 0.3 m/s, twelve joints, with [the sums for a leg](../concepts/work-out-a-leg.md) and a motor whose torque falls in a straight line to its no-load speed.

| Servo | Mass of the dog | Links | Torque left over | Of the all-day torque | Speed and rotor in the air |
|---|---|---|---|---|---|
| **XL330-M288**, 5 V | 0.57 kg | 60 mm | 3.4 times | 40 % | 80 % |
| XL330-M288, as in [Micro Dog](../robots/micro-dog.md) | 0.96 kg | 95 mm | **1.3 times** | **108 %** | 57 % |
| MangDang MD-300-150, four modules | 0.41 kg | 55 mm | 6.0 times | 23 % | 44 % |
| **STS3215, 12 V** | 1.26 kg | 80 mm | 6.3 times | 21 % | **136 %** |
| STS3215, 12 V, as in [mcdog](../robots/mcdog.md) | 1.53 kg | 97 mm | 4.5 times | 31 % | **120 %** |
| STS3215 C044, 7.4 V | 1.26 kg | 80 mm | 6.1 times | 23 % | 59 % and more |
| Waveshare ST3215-HS, 12 V | 1.42 kg | 80 mm | 4.0 times | 39 % | 48 % and more |
| HLS3915M, 12 V | 1.03 kg | 75 mm | 4.1 times | 35 % | 52 % and more |

**How to read it.** *Torque left over:* what the servo has at that moment's speed, against what the leg needs; ask for 1.5. *All-day torque:* the load over a whole step against the rated torque; stay below 70 %. *In the air:* speed and rotor together against what the servo can do. Above 100 % the leg lags behind.

**What it rests on, so that you can doubt it:**

- **Assumed by us:** the mass of battery, body and computer for dogs that nobody has built (0.35 kg beside XL330, 0.6 kg beside the others), 1.5 as the reserve and 70 % for the heat, the steps a second, and feet that lift by 15 % of the hip's height.
- **A third of stall as the rated torque** for XL330 and MD-300, because their makers give none.
- **"And more":** nobody has published the rotor's inertia of these servos, so the true figure is higher.
- **Compared with real dogs it tells them apart.** Micro Dog comes out at its limit, and its maker says that anything beyond a light jog breaks gears [5]. mcdog comes out as lagging, and its legs reach 75 to 86 % of the way that they are told [6]. Both walk. Mini Pupper 4 comes out with room, and got up after 18 of 18 falls, by its maker's test [3].

**What it says:**

- **The STS3215 is strong and slow.** It never lacks torque in a dog of this size. It lacks speed, and as delivered it speeds up [about ten times too gently for a trot](../components/motors/feetech-sts3215.md#in-a-walking-robot). Three dogs go round that with PWM mode, a biped by two registers.
- **By the sheets the C044 and the ST3215-HS are the better legs:** the first has faster gears and runs at 7.4 V, the second a faster motor at 12 V, both about twice as fast, at the same price. **Nobody has published a dog or a motor model with either.** Whoever measures one helps everybody.
- **An XL330 is for a dog of about half a kilogram.** At a kilogram it is at its end. The XC330 with metal gears costs $1,241 for twelve.
- **MangDang's MD-300-150** puts three joints and a leg's worth of sensors into 65 g and takes a current command. The first robots with it are due in March 2027, we found no shop with stock, and its sensor is a potentiometer.
- **Unitree's J288** speaks the language of large dogs, stiffness, damping and torque, in the size of an XL330. Twelve cost $1,548, and it drives with 0.5 N·m only.

## The step to brushless

| Joint | All day, for a moment | Mass | Twelve cost | A dog of about | Know |
|---|---|---|---|---|---|
| Steadywin GIM3505-8 | 0.65, 1.27 N·m | 97 g | $672, perhaps without drivers | 1.8 kg | the lightest, and weak: its highest torque is 2.8 times what the knee needs on two legs (computed). No dog with it found |
| Damiao DM-J3507-2EC | 0.8, 3 N·m | 150 g | $1,176 | 2.9 kg | no dog with it found |
| **Steadywin GIM4305-10** | 1.05, 3.8 N·m | 150 g | $840; **$1,320** with the driver of [Pupper v3](../robots/pupper-v3.md) | 2.9 kg | the only one here with a small dog that walks by a learned policy |
| **RobStride EduLite 05** | 1.8, 6 N·m | 242 g | $960 | 4.6 kg | the cheapest good one and the heaviest. [OpenDoge](../robots/opendoge.md) stood with it in November 2026 and did not yet walk steadily |

The mass of the dog is computed: in three open dogs of this kind the motors are 60 to 66 % of the whole.

- **It costs $700 to $1,100 more than twelve STS3215** (computed). With a CAN adapter, battery and power board the difference grows to $800 to $1,200. Whole dogs confirm it: [ElectroPup](../robots/electropup.md) $2,026 and Pupper v3 $2,159 in parts.
- **What you get:** a joint that feels a push through its current, little play, a short and steady delay, and a simulator that needs six numbers for the motor.
- **What gets harder:** the motor holds the robot up all the time, since nothing in the gears does. When the power goes the robot drops at once. A wrong sign in the program breaks a joint, or a finger. And there are 20 to 60 V and tens of amperes: [size the power and the stop](size-the-power-and-the-emergency-stop.md).
- **A dog of 1.5 kg has no ready brushless joint today.** That size belongs to servos.

## What breaks

| Joint | What happened | Source |
|---|---|---|
| XL330 in a dog of 0.22 kg | gears broke in drops from 75 cm with the torque on, from 100 cm with it off; a servo is changed in 2 minutes | measured [1] |
| XL330 in a dog of 0.27 kg | 6 of 30 drops failed: a servo that switched itself off, a battery contact, a slipped belt | measured [2] |
| STS3215 in a dog of 2.5 kg | the printed hip brackets broke when better feet gripped. The servos did not | its log [7] |
| STS3215 in mcdog | one hip has play after nine days | its log [8] |

- **Switch the torque off when the robot tips over.** mcdog and OpenRoboticDog do so at 60°.
- **Hold every joint on both sides.** The STS3215 has a second hub at the back from the factory.
- **Life in hours:** no maker and no builder has published it for any of these servos.

## When the answer changes

- **It shall only be cute:** eight MG90S, [one list to order](parts-for-a-small-walking-robot.md).
- **The robot stands in one place for long:** then the all-day torque counts, and the straight leg.
- **You own six STS3215 from an arm:** build with them, and begin with one leg in a stand.
- **You want results that others can repeat:** take the servo of a dog that is documented, [mcdog](../robots/mcdog.md) or [Micro Dog](../robots/micro-dog.md), before a better one that nobody has measured.

## Sources

1. [Q8bot paper](https://arxiv.org/abs/2508.01149), accessed 2026-12-30
2. [Around the World: one policy for MiNI-Q](https://arxiv.org/abs/2610.02728), accessed 2026-12-30
3. [mini_pupper_4_rl: what was measured on the short robot, by its maker](https://github.com/mangdangroboticsclub/mini_pupper_4_rl/blob/main/mp4_rl/skills/getup/docs/ROBOT_SKU1.md), accessed 2026-12-30
4. [mini_pupper_4_rl: guide for the long robot, the abduction gears](https://github.com/mangdangroboticsclub/mini_pupper_4_rl/blob/main/mp4_rl/skills/getup/docs/ROBOT_SKU2.md), accessed 2026-12-30
5. [Micro Dog: a small note from the creator](https://github.com/moieboy9999/Micro_Dog/blob/main/A%20small%20note%20from%20the%20creator.md), accessed 2026-12-30
6. [mcdog: sim-to-real, three controllers measured](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/sim2real.md), accessed 2026-12-30
7. [smalldog: the hardware side](https://github.com/alarin/smalldog/blob/350e96cda6696a93522e073bab983266ed27a7aa/robot/README.md), accessed 2026-12-30
8. [mcdog: history of its policies](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/policy-history.md), accessed 2026-12-30
