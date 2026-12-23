---
type: part
name: REV 3 in MAXSwerve module
summary: A 1.7 kg metal wheel module that drives and steers, from US school robotics, at $275 without motors and $555 with them; three or four of them make a base that moves in any direction and carries a two-armed robot.
tags: [rev-robotics, maxswerve, swerve, neo, neo-550, neo-vortex, spark-max, spark-flex, frc, holonomic, mobile-base]
category: actuator
subcategory: swerve-module
maker: REV Robotics
model: REV-21-3005
specs: {wheel_diameter_mm: 76, mass_g: 1720, footprint_mm: "133 x 133", height_mm: 171.5, steering_ratio: 46.42, voltage_v: "12 nominal, 24 at most"}
interfaces: [can, pwm, usb]
cost: {usd: 275, qty: 1, as_of: 2026-12-23, source: "https://www.revrobotics.com/rev-21-3005/"}
where_to_buy:
  - {seller: REV Robotics, url: "https://www.revrobotics.com/rev-21-3005/", as_of: 2026-12-23}
datasheet: "https://docs.revrobotics.com/ion-build/motion/maxswerve"
alternatives: [zltech-zllg65, hoverboard-hub-motor]
evidence: researched
last_verified: 2026-12-23
---

# REV 3 in MAXSwerve module

One motor turns the wheel, a second one steers it. A base on such modules drives sideways and turns while it moves, on plain rubber wheels.
[MABEL](../../robots/mabel.md) uses three, [YOR](../../robots/yor.md) four. They are made for robots of the FIRST competition in the US, so they
are strong, cheap for what they are, and documented for teenagers.

## Specs

| Spec | Value | Source |
|---|---|---|
| Module | 3 inch wheel, all-steel drive gears, 133 × 133 mm with its tabs, 171.5 mm high, 1.72 kg with a NEO motor | [1] |
| Comes with | two wheels, an absolute encoder on the steering, gears for three drive speeds; **no motors, controllers or frame** | [1] |
| Drive motor | NEO: 2.6 N·m stall at 105 A, 473 rpm per volt, 425 g; or NEO Vortex with another shaft | [1][2] |
| Steering motor | NEO 550, through a 46.42:1 gear | [1] |
| Controller | SPARK MAX: 5.5 to 24 V, 30 V at the very most, 60 A continuous; one for each motor | [3] |

**What one module costs** on 2026-12-23: the module $275 [1], a NEO $50 [2], a NEO 550 $30 [4] and two SPARK MAX at $100 each [3]:
**$555**, so $1,665 for three and $2,220 for four, before a frame.

## Using it

- **Without the competition's controller:** the SPARKs talk CAN. YOR drives them from its computer, MABEL from a Teensy 4.1. REV itself
  supports only the competition's own controller [3].
- **Three or four?** Three modules save a quarter of the money, and always touch the floor. Four stand wider, which helps a tall robot.
- **Calibrate the steering** with the tool in the box; the zero is kept in the SPARK MAX [1].

## Traps

- **24 V is the ceiling, not the middle.** The SPARK MAX is rated for 24 V and breaks above 30 V [3]. A full "24 V" LiFePO4 pack has
  29.2 V. Stop charging earlier, about 28 V, and leave room for the energy of braking.
- **The wheels do not hold with the power off.** Brake mode needs the controller alive, so a base on a slope rolls.
- **Steered wheels scrub the floor as they turn,** so their count drifts. Combine it with a lidar or an IMU:
  [Choose a SLAM system](../../guides/choose-a-slam-system.md).
- **Two motors for each wheel** means six or eight controllers, cables and things to fail.

## Alternatives

- Two [hub motors](zltech-zllg65.md) and casters: about a fifth of the price, if the robot may turn on the spot instead of driving
  sideways.
- SDS MK4 modules with Kraken motors, as on [TidyBot++](../../robots/tidybot.md): stronger and dearer.
- Omni wheels on servos, as on [LeKiwi](../../robots/lekiwi.md): sideways driving for robots of a few kilograms.
- Compared in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

## Sources

1. [REV: 3 in MAXSwerve module, REV-21-3005](https://www.revrobotics.com/rev-21-3005/), accessed 2026-12-23
2. [REV: NEO brushless motor V1.1](https://www.revrobotics.com/rev-21-1650/), accessed 2026-12-23
3. [REV: SPARK MAX motor controller](https://www.revrobotics.com/rev-11-2158/), accessed 2026-12-23
4. [REV: NEO 550 brushless motor](https://www.revrobotics.com/rev-21-1651/), accessed 2026-12-23
