---
type: part
name: Damiao DM-J joint motors
summary: Brushless joint motors with a planetary gearbox, driver and two encoders inside, on a CAN bus; the DM-J4310 gives 3 N·m all day at 300 g for about $120, the DM-J8009P 20 N·m, and together they make the kilogram-class open arms.
tags: [can-bus, torque-control]
keywords: [damiao, dm-j4310, dm-j4340, dm-j4340p, dm-j8009p, dm-j10422p, quasi-direct-drive, qdd, can, can-fd, mit-mode, openarm]
kind: joint-motor
maker: damiao
model: DM-J series
specs: {rated_torque_nm: "3 (J4310) to 20 (J8009P)", peak_torque_nm: "7 to 40", speed_rpm: "120, 36 or 100 rated", voltage_v: "24 or 48 by version", mass_g: "300 to 896", gear_ratio: "10, 40 or 9", bus: "CAN 1 Mbit/s, CAN FD 5 Mbit/s"}
interfaces: [can]
cost: {usd: 120, qty: 1, as_of: 2026-12-23, source: "https://www.seeedstudio.com/Damiao-4310-Actuator-Motor-p-6823.html"}
where_to_buy:
  - {seller: Seeed Studio, url: "https://www.seeedstudio.com/Damiao-4310-Actuator-Motor-p-6823.html", as_of: 2026-12-23}
datasheet: "https://wiki.seeedstudio.com/damiao_series/"
alternatives: [robotis-dynamixel-x, feetech-sts3215, odrive]
evidence: researched
last_verified: 2026-12-23
---

# Damiao DM-J joint motors

Flat brushless motors with gears, driver and encoders in one housing, made for arms and legs. You send position, speed and torque
together over CAN. They are the usual next step when bus servos are too weak: [MABEL](../../robots/mabel.md) and
[Pixel](../../robots/cmu-pixel.md) use them.

## Specs

| Model | Rated / peak torque | Rated speed | Gears | Mass | Size | Rated / peak current | Price |
|---|---|---|---|---|---|---|---|
| DM-J4310-2EC V1.1 | 3 / 7 N·m | 120 rpm | 10:1 | 300 g | Ø57 × 46 mm | 2.5 / 7.5 A | $120 [3] |
| DM-J4340-2EC | 9 / 27 N·m | 36 rpm | 40:1 | 362 g | Ø57 × 53 mm | 2.5 / 8 A | |
| DM-J4340P-2EC, with a cross-roller bearing | 9 / 27 N·m | 36 rpm | 40:1 | 375 g | Ø57 × 56.5 mm | 3 / 8 A | $175 [4] |
| DM-J8009P-2EC | 20 / 40 N·m | 100 rpm at 24 V | 9:1 | 896 g | Ø98 × 62 mm | 20 / 50 A | |

Figures from OpenArm's motor page [1] and Seeed's table [2]; prices on 2026-12-23. All have two single-turn 14-bit magnetic encoders,
one before and one after the gears, so the joint knows its angle at power-on [1].

## Using it

- **Supply:** the 24 V versions take 15 to 32 V, the 48 V versions 15 to 52 V [2]. An 8-cell LiFePO4 pack, 29.2 V when full, fits the
  24 V ones.
- **Bus:** CAN or CAN FD [2]. OpenArm runs its motors at 5 Mbit/s [5]. A PC needs a USB-CAN adapter with FD.
- **MIT mode** takes a target angle and speed, two gains and a torque in one message. With the gains at zero it is plain torque
  control [2]. There are also position and speed modes.
- **Set up each motor alone:** its CAN ID, its zero, and the **timeout**, after which it lets go when no message comes [2].

## Traps

- **An arm falls when the power goes.** No brake is listed for these models, and the low gear ratios turn backwards easily. Plan what
  the arm does at an emergency stop: [Size the power and the emergency stop](../../guides/size-the-power-and-the-emergency-stop.md).
- **Peak is for seconds.** Size a shoulder by its rated torque while the arm is stretched out.
- **"24 V" is not one version.** The same model number is sold for 24 and 48 V, with other speeds [2]. Read the label before mixing.
- **Braking feeds the battery.** The motors send energy back to the bus, and a full battery cannot take it.
- **The 4340 is slow and stiff.** 40:1 gives torque, not feel: OpenArm says itself that it is no quasi-direct drive [1].

## Alternatives

- [Dynamixel X](robotis-dynamixel-x.md) and [Feetech STS3215](feetech-sts3215.md): simpler, for loads under half a kilogram.
- A bare motor with an [ODrive S1](../motor-drivers/odrive.md): when no ready joint has the size you need.
- RobStride, CubeMars AK and Unitree make the same kind of motor; [Choose a joint motor](../../guides/choose-a-joint-motor.md) sets
  them side by side.

## Sources

1. [OpenArm 1.0 docs: motor specifications](https://docs.openarm.dev/1.0/hardware/specifications/motor), accessed 2026-12-23
2. [Seeed wiki: Damiao series, table and control modes](https://wiki.seeedstudio.com/damiao_series/), accessed 2026-12-23
3. [Seeed: Damiao 4310 actuator](https://www.seeedstudio.com/Damiao-4310-Actuator-Motor-p-6823.html), accessed 2026-12-23
4. [Seeed: Damiao 4340P actuator](https://www.seeedstudio.com/DM4340P-Actuator-p-6663.html), accessed 2026-12-23
5. [OpenArm 1.0 docs: motor configuration](https://docs.openarm.dev/1.0/software/setup/motor-config), accessed 2026-12-23
