---
type: part
name: Damiao DM-J joint motors
summary: Brushless joint motors with a planetary gearbox, driver and two encoders inside, on a CAN bus; the DM-J4310 gives 3 N·m all day at 300 g, the DM-J8009P 20 N·m, and together they make the kilogram-class open arms.
tags: [can-bus, torque-control]
keywords: [damiao, dm-j3507, dm-j4310, dm-j4340, dm-j4340p, dm-j8009p, dm-j10422p, quasi-direct-drive, qdd, can, can-fd, mit-mode, openarm]
kind: joint-motor
alternatives: [robotis-dynamixel-x, feetech-sts3215, odrive]
evidence: researched
last_verified: 2026-12-30
---

# Damiao DM-J joint motors

Flat brushless motors with gears, driver and encoders in one housing, made for arms and legs. You send position, speed and torque
together over CAN. They are the usual next step when bus servos are too weak: [MABEL](../../robots/mabel.md) and
[Pixel](../../robots/cmu-pixel.md) use them.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Rated torque (N·m) | Peak torque (N·m) | Rated speed (rpm) | No-load speed (rpm) | Supply (V) | Rated current (A) | Peak current (A) | Gear ratio | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DM-J3507-2EC | 0.8 | 3 | 150 | 460 | 15-30 | — | — | 7 | 150 | Ø46 × 37.9 | CAN | [$98](https://store.foxtech.com/dm-j3507-2ec-24v-mit-driven-brushless-servo-joint-motor), 2026-12-30 | [2026-12-30](https://aifitlab-wiki.super.site/damiao-docs/dm-j3507-2ec-v11-motor-instruction-manual) | Figures of the 24 V version. That for 48 V is another motor and costs more. Robotics Center asks $180 |
| DM-J4310-2EC V1.1 | 3 | 7 | 120 | — | 15-32 | 3.7 | 7.2 | 10 | 300 | Ø57 × 46 | CAN | [$120](https://www.seeedstudio.com/Damiao-4310-Actuator-Motor-p-6823.html), 2026-12-24 | [2026-12-24](https://wiki.seeedstudio.com/damiao_series/), a seller's figures | Supply of the 24 V version |
| DM-J4340-2EC | 9 | 27 | 36 | — | 15-32 | 3 | 8 | 40 | 362 | Ø57 × 53.3 | CAN | [$155](https://aifitlab.com/products/damiao-dm-j4340-2ec-servo-motor), 2026-12-25 | [2026-12-24](https://wiki.seeedstudio.com/damiao_series/), a seller's figures | Supply of the 24 V version |
| DM-J4340P-2EC | 9 | 27 | 36 | — | 15-32 | 3 | 8 | 40 | 375 | Ø57 × 56.5 | CAN | [$175](https://www.seeedstudio.com/DM4340P-Actuator-p-6663.html), 2026-12-24 | [2026-12-24](https://wiki.seeedstudio.com/damiao_series/), a seller's figures | Supply of the 24 V version |
| DM-J8009P-2EC | 20 | 40 | 100 | — | 24-48 | 20 | 40 | 9 | 963 | Ø98 × 61.7 | CAN | [$395](https://aifitlab.com/products/damiao-dm-j8009p-2ec-servo-motor), 2026-12-25 | [2026-12-24](https://www.mdmbot.com/index.php?c=show&id=105) | One version for 24 and 48 V |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| DM-J4310-2EC V1.1 | [STEP](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/DAMIAO_DM_J4310_2EC_V1.1_Motor.stp), from the shop AIFITLAB |
| DM-J4340-2EC | [STEP](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/DAMIAO_DM_J4340_2EC_Motor.stp), from the shop AIFITLAB |
| DM-J4340P-2EC | [STEP](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/DAMIAO_DM_J4340P_2EC_Motor.stp), from the shop AIFITLAB |
| DM-J8009P-2EC | [STEP](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/DAMIAO_DM_J8009P_2EC_Motor.stp), from the shop AIFITLAB |
<!-- models:end -->

## Specs

The figures of the DM-J4310 and both DM-J4340 stand in Seeed's table [2], those of the DM-J8009P on Damiao's own page [4]. OpenArm lists
the DM-J8009P with 896 g instead of 963 g, but from the sheet of the DM8009, as it says itself [1]. All have two single-turn 14-bit
magnetic encoders, one before and one after the gears, so the joint knows its angle at power-on [1].

## Using it

- **The DM-J3507 for legs:** half the mass of the 4310, 7:1 gears and 3 N·m for a moment, for the joints of a [small walking robot](../../guides/choose-the-joints-of-a-small-walking-robot.md). It takes 15 to 30 V in the 24 V version and 15 to 54 V in the one for 48 V, and lets go when no message comes within the time that you set [5].
- **Supply:** the 24 V versions of the 4310 and 4340 take 15 to 32 V, the 48 V versions 15 to 52 V [2]. The DM-J8009P takes 24 to 48 V in
  one version [4]. An 8-cell LiFePO4 pack, 29.2 V when full, fits it and the 24 V ones.
- **Bus:** CAN at 1 Mbit/s, or CAN FD [2]. OpenArm runs its motors at 5 Mbit/s [3]. [How many joints a bus serves](../../concepts/how-fast-a-bus-is.md). A PC needs a [USB-CAN adapter](../communication/can.md) with FD.
- **MIT mode** takes a target angle and speed, two gains and a torque in one message. With the gains at zero it is plain torque
  control [2]. There are also position and speed modes.
- **Set up each motor alone:** its CAN ID, its zero, and the **timeout**, after which it lets go when no message comes [2].

## Traps

- **An arm falls when the power goes.** No brake is listed for these models, and the low gear ratios turn backwards easily. Plan what
  the arm does at an emergency stop: [Size the power and the emergency stop](../../guides/size-the-power-and-the-emergency-stop.md).
- **[Peak is for seconds](../../concepts/motor-heat.md).** Size a shoulder by its rated torque while the arm is stretched out.
- **"24 V" is not one version.** The 4310 and the 4340 are sold for 24 and for 48 V under the same number, with other speeds [2]. Read the label before mixing.
- **Braking feeds the battery.** The motors send energy back to the bus, and a full battery cannot take it.
- **The 4340 is slow and stiff.** 40:1 gives torque, not feel: OpenArm says itself that it is no quasi-direct drive [1].

## Alternatives

- [Dynamixel X](robotis-dynamixel-x.md) and [Feetech STS3215](feetech-sts3215.md): simpler, for loads under half a kilogram.
- A bare motor with an [ODrive S1](../motor-drivers/odrive.md): when no ready joint has the size you need.
- RobStride, CubeMars AK, HighTorque, MyActuator and Unitree make the same kind of motor; [Choose a joint motor](../../guides/choose-a-joint-motor.md) sets
  them side by side.

## Sources

1. [OpenArm 1.0 docs: motor specifications](https://docs.openarm.dev/1.0/hardware/specifications/motor), accessed 2026-12-24
2. [Seeed wiki: Damiao series, table and control modes](https://wiki.seeedstudio.com/damiao_series/), accessed 2026-12-24
3. [OpenArm 1.0 docs: motor configuration](https://docs.openarm.dev/1.0/software/setup/motor-config), accessed 2026-12-23
4. [Damiao: DM-J8009P-2EC, table and drawing, in Chinese](https://www.mdmbot.com/index.php?c=show&id=105), accessed 2026-12-24
5. [DM-J3507-2EC V1.1: instruction manual, in English](https://aifitlab-wiki.super.site/damiao-docs/dm-j3507-2ec-v11-motor-instruction-manual), accessed 2026-12-30
