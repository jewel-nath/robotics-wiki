---
type: part
name: REV 3 in MAXSwerve module
summary: A 1.7 kg metal wheel module that drives and steers, from US school robotics, sold without its motors, which with their controllers double the price; three or four of them make a base that moves in any direction and carries a two-armed robot.
tags: []
keywords: [rev-robotics, maxswerve, swerve, neo, neo-550, neo-vortex, spark-max, spark-flex, frc, holonomic, mobile-base]
kind: [swerve-module, bldc-motor]
alternatives: [zltech-zllg, hoverboard-hub-motor]
evidence: researched
last_verified: 2026-12-23
---

# REV 3 in MAXSwerve module

One motor turns the wheel, a second one steers it. A base on such modules drives sideways and turns while it moves, on plain rubber wheels.
[MABEL](../../robots/mabel.md) uses three, [YOR](../../robots/yor.md) four. They are made for robots of the FIRST competition in the US, so they
are strong, cheap for what they are, and documented for teenagers.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Swerve module**

| Model | Wheel (mm) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| 3 in MAXSwerve module (REV-21-3005) | 76 | 1,720 | 133 × 133 × 171.5 | — | [$275](https://www.revrobotics.com/rev-21-3005/), 2026-12-24 | [2026-12-24](https://www.revrobotics.com/rev-21-3005/) | Mass with a NEO motor |

**BLDC motor**

| Model | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Speed constant (rpm/V) | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NEO V1.1 (REV-21-1650) | 2.6 | 5,676 | 12 | 105 | 473 | 42 | 425 | Ø60 × 58.25 | — | [$42.50](https://www.revrobotics.com/rev-21-1650/), 2026-12-24 | [2026-12-24](https://www.revrobotics.com/rev-21-1650/) | No longer made; the shop sells the rest at a lower price |
| NEO 550 (REV-21-1651) | 0.97 | 11,000 | 12 | 100 | 917 | 42 | 142 | Ø35 × 44.5 | — | [$30](https://www.revrobotics.com/rev-21-1651/), 2026-12-24 | [2026-12-24](https://www.revrobotics.com/rev-21-1651/) | — |

**BLDC motor driver**

| Model | Supply (V) | Channels | Rated current (A) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| SPARK MAX (REV-11-2158) | 5.5-24 | 1 | 60 | CAN, PWM, USB | [$100](https://www.revrobotics.com/rev-11-2158/), 2026-12-23 | [2026-12-23](https://www.revrobotics.com/rev-11-2158/) | Supply 30 V at the very most |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| 3 in MAXSwerve module (REV-21-3005) | [STEP](https://revrobotics.com/content/cad/REV-21-3005.STEP) |
| NEO V1.1 (REV-21-1650) | [STEP](https://revrobotics.com/content/cad/REV-21-1650-V1.1.STEP) |
| NEO 550 (REV-21-1651) | [STEP](https://www.revrobotics.com/content/cad/REV-21-1651.STEP) |
| SPARK MAX (REV-11-2158) | [STEP](https://www.revrobotics.com/content/cad/REV-11-2158.STEP) |
<!-- models:end -->

## Specs

| Spec | Value | Source |
|---|---|---|
| Module | all-steel drive gears; its width and length count the tabs | [1] |
| Comes with | two wheels, an absolute encoder on the steering, gears for three drive speeds; **no motors, controllers or frame** | [1] |
| Drive motor | NEO, made for 12 V, or NEO Vortex with another shaft | [1][2] |
| Steering motor | NEO 550, through a 46.42:1 gear | [1] |
| Controller | SPARK MAX, one for each motor | [3] |

**Count the whole wheel.** One module needs a NEO, a NEO 550 and two SPARK MAX. Together they cost about as much again as the module, and
the frame comes on top.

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

- Two [hub motors](zltech-zllg.md) and casters: about a fifth of the price, if the robot may turn on the spot instead of driving
  sideways.
- SDS MK4 modules with Kraken motors, as on [TidyBot++](../../robots/tidybot.md): stronger and dearer.
- Omni wheels on servos, as on [LeKiwi](../../robots/lekiwi.md): sideways driving for robots of a few kilograms.
- Compared in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

## Sources

1. [REV: 3 in MAXSwerve module, REV-21-3005](https://www.revrobotics.com/rev-21-3005/), accessed 2026-12-23
2. [REV: NEO brushless motor V1.1](https://www.revrobotics.com/rev-21-1650/), accessed 2026-12-23
3. [REV: SPARK MAX motor controller](https://www.revrobotics.com/rev-11-2158/), accessed 2026-12-23
