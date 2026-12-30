---
type: part
name: ROBOTIS Dynamixel X series
summary: ROBOTIS's smart servos from the 18 g XL330 (0.5 N·m stall at 5 V) to the 165 g XM540 (10.6 N·m at 12 V), with an absolute encoder, one bus for all and current control on most models; the usual motor of research hands, desk arms and teaching robots.
tags: [torque-control]
keywords: [gear-failure, drop-test, quadruped, robotis, dynamixel, xl330, xc330, xl430, xc430, 2xl430, 2xc430, xm430, xm540, xh430, xh540, u2d2, serial-bus-servo, smart-servo, current-control, protocol-2, dynamixel-sdk]
kind: bus-servo
alternatives: [feetech-sts3215, damiao-dm-j, pwm-servo]
evidence: researched
last_verified: 2026-12-30
---

# ROBOTIS Dynamixel X series

Smart servos with motor, gears, driver and a 12-bit absolute encoder in one case, chained on one bus [1]. They suit hands, desk arms,
heads and small wheeled robots. You pay for documents, current control and years of software.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dynamixel XL330-M288-T | 0.52 | 103 | 3.7-6 | 1.47 | 288.4 | 4,096 | 18 | 20 × 34 × 26 | TTL bus | [$27.49](https://robotis.us/products/dynamixel-xl330-m288-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/) | Torque, speed and current at 5 V |
| Dynamixel XC330-M288-T | 0.93 | 81 | 3.7-6 | 1.8 | 288.35 | 4,096 | 23 | 20 × 34 × 26 | TTL bus | [$103.39](https://robotis.us/products/dynamixel-xc330-m288-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-m288/) | Torque, speed and current at 5 V |
| Dynamixel XL430-W250-T | 1.4 | 57 | 6.5-12 | 1.3 | 258.5 | 4,096 | 57 | 28.5 × 46.5 × 34 | TTL bus | [$27.50](https://robotis.us/products/dynamixel-xl430-w250-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl430-w250/) | Torque, speed and current at 11.1 V |
| Dynamixel XC430-W240-T | 1.9 | 70 | 6.5-14.8 | 1.4 | 245.22 | 4,096 | 65 | 28.5 × 46.5 × 34 | TTL bus | [$137.89](https://robotis.us/products/dynamixel-xc430-w240-t), 2026-12-24 | [2026-12-24](https://emanual.robotis.com/docs/en/dxl/x/xc430-w240/) | Torque, speed and current at 12 V |
| Dynamixel XM430-W350 | 4.1 | 46 | 10-14.8 | 2.3 | 353.5 | 4,096 | 82 | 28.5 × 46.5 × 34 | TTL bus, RS485 | [$310.39](https://robotis.us/products/dynamixel-xm430-w350-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm430-w350/) | Torque, speed and current at 12 V. T has the TTL plug, R the RS485 one; the price is that of the T |
| Dynamixel XM540-W270 | 10.6 | 30 | 10-14.8 | 4.4 | 272.5 | 4,096 | 165 | 33.5 × 58.5 × 44 | TTL bus, RS485 | [$482.89](https://robotis.us/products/dynamixel-xm540-w270-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm540-w270/) | Torque, speed and current at 12 V. T has the TTL plug, R the RS485 one; the price is that of the T |
| Dynamixel XL330-M077-T | 0.215 | 383 | 3.7-6 | 1.47 | 77.5 | 4,096 | 18 | 20 × 34 × 26 | TTL bus | [$27.49](https://robotis.us/products/dynamixel-xl330-m077-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m077/) | Torque, speed and current at 5 V |
| Dynamixel XC330-T288-T | 0.92 | 65 | 6.5-12 | 0.8 | 288.35 | 4,096 | 23 | 20 × 34 × 26 | TTL bus | [$103.39](https://robotis.us/products/dynamixel-xc330-t288-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-t288/) | Torque, speed and current at 11.1 V |
| Dynamixel XC430-W150-T | 1.6 | 106 | 6.5-14.8 | 1.4 | 159.59 | 4,096 | 65 | 28.5 × 46.5 × 34 | TTL bus | [$137.89](https://robotis.us/products/dynamixel-xc430-w150-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc430-w150/) | Torque, speed and current at 12 V |
| Dynamixel 2XL430-W250-T | 1.4 | 57 | 6.5-12 | 1.3 | 257.4 | 4,096 | 98.2 | 36 × 46.5 × 36 | TTL bus | [$149.39](https://robotis.us/products/dynamixel-2xl430-w250-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/2xl430-w250/) | Torque, speed and current of each axis, at 11.1 V |
| Dynamixel 2XC430-W250-T | 1.8 | 64 | 6.5-14.8 | 1.4 | 257.4 | 4,096 | 102 | 36 × 46.5 × 36 | TTL bus | [$298.89](https://robotis.us/products/dynamixel-2xc430-w250-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/2xc430-w250/) | Torque, speed and current of each axis, at 12 V |
| Dynamixel XM430-W210 | 3.0 | 77 | 10-14.8 | 2.3 | 212.6 | 4,096 | 82 | 28.5 × 46.5 × 34 | TTL bus, RS485 | [$310.39](https://robotis.us/products/dynamixel-xm430-w210-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm430-w210/) | Torque, speed and current at 12 V. The price is that of the T, with the TTL plug |
| Dynamixel XH430-V210-R | 2.6 | 52 | 24 | 0.7 | 212.6 | 4,096 | 82 | 28.5 × 46.5 × 34 | RS485 | [$413.89](https://robotis.us/products/dynamixel-xh430-v210-r), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xh_series/xh430-v210/) | — |
| Dynamixel XH540-V150-R | 6.4 | 60 | 24 | 2.4 | 152.3 | 4,096 | 165 | 33.5 × 58.5 × 44 | RS485 | [$632.39](https://robotis.us/products/dynamixel-xh540-v150-r), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xh_series/xh540-v150/) | — |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Dynamixel XL330-M288-T; Dynamixel XC330-M288-T; Dynamixel XL330-M077-T; Dynamixel XC330-T288-T | [STEP](https://en.robotis.com/service/download.php?no=1987) |
| Dynamixel XL430-W250-T | [STEP](https://en.robotis.com/service/download.php?no=773) |
| Dynamixel XC430-W240-T; Dynamixel XC430-W150-T | [STEP](https://en.robotis.com/service/download.php?no=1691) |
| Dynamixel XM430-W350; Dynamixel XM430-W210; Dynamixel XH430-V210-R | [STEP](https://en.robotis.com/service/download.php?no=158) |
| Dynamixel XM540-W270; Dynamixel XH540-V150-R | [STEP](https://en.robotis.com/service/download.php?no=2084) |
| Dynamixel 2XL430-W250-T | [STEP](https://en.robotis.com/service/download.php?no=1744) |
| Dynamixel 2XC430-W250-T | [STEP](https://en.robotis.com/service/download.php?no=1893) |
<!-- models:end -->

## Specs

Read the name as series, size, gear ratio and plug: XM430-W350-**T** has the three-pin TTL plug, **R** the four-pin RS-485 one.

| Model | Gears | Feels force |
|---|---|---|
| XL330-M288, best at 5 V | plastic [1] | yes [1] |
| XC330-M288, best at 5 V | metal [2] | yes [2] |
| **XL430-W250** | plastic [3] | no [3] |
| XC430-W240 | metal [4] | no [4] |
| XM430-W350 | metal [5] | yes [5] |
| XM540-W270 | metal [6] | yes [6] |
| 2XL430-W250, 2XC430-W250: two axes in one case | metal [9][10] | no [9][10] |
| XH430-V210, XH540-V150: for 24 V | metal [11][12] | yes [11][12] |

The letter before the gear figure is the supply: **M** is 5 V, **T** and **W** about 12 V, **V** 24 V. The gear figure is rounded: W210 is
212.6:1, faster and weaker than W350.

"Feels force" means that the motor takes a torque command. ROBOTIS gives stall torque only, so plan with about a third of it. Prices are
from ROBOTIS's US shop, with the T plug. The XL430 is the best value here; the metal XM models cost ten times as much.

## Using it

- **[Adapter](../motor-drivers/servo-adapter.md):** the U2D2 links a PC to both kinds of bus, up to 6 Mbps [7]. **It does not feed the servos;** they need
  their own supply [7].
- **Software:** the [DynamixelSDK](https://github.com/ROBOTIS-GIT/DynamixelSDK) for C++, Python and more, and ROBOTIS's own hardware
  interface for [ros2_control](../../software/manipulation/ros2-control.md) [8]. From a microcontroller:
  [OpenCR](../microcontrollers/robotis-opencr.md) has the plugs on the board.
- **Bus:** 9,600 baud to 4 or 4.5 Mbaud by model, IDs 0 to 252 [1][3].
- **Current-based position mode** holds a place with a limit on its force: good for fingers and grippers [1][5].
- **The manual moved.** ROBOTIS is closing the e-Manual site; its pages are now at docs.robotis.com, so old links will break [1].

## Traps

- **5 V and 12 V models look alike.** An XL330 or XC330-M takes 6 V at most [1][2], the XC330-**T**288 in the same case 6.5 to 12 V [13].
  Never put the first two on the bus of a 12 V arm.
- **The XL430 and XC430 cannot limit their torque by current** [3][4]. A gripper on them pushes until it stalls. Take an XL330, XC330 or
  XM430 for fingers.
- **Plastic gears in the XL330 and XL430** [1][3] suit light loads; shocks strip them. The XC models have metal gears. **In legs this has been tried:**
  - [Q8bot](../../robots/q8bot.md), 220 g on eight XL330-M077: gears broke in drops from 75 cm with the torque on and from 100 cm with it off, mostly one spur gear that can be changed [14]. 5,000 jumps on a stand did no harm [14].
  - [Micro Dog](../../robots/micro-dog.md), 960 g on twelve XL330-M288: good for walking and light jogging, says its maker. Beyond that buy spare gears, or take the XC330 [15].
- **It switches off when it is hot, and the leg gives way.** An XL430 that was held blocked in a learning robot stopped at 72 °C after about 30 minutes; the XM430 in the same test went on [16]. Log the temperature.
- **After too much current an XL330 stays without torque.** MiNI-Q, 270 g on eight of them, had this among the six failures of its 30 drop tests [17]. The program must notice it and switch the torque on again.
- **Do not plug or unplug a servo while the bus has power** [7].
- **No brake:** arms drop when torque goes off, as on [ALOHA](../../robots/aloha.md).

## Alternatives

- [Older Dynamixels](robotis-dynamixel-ax-mx.md): AX, MX and XL-320, to repair or build older robots.
- [Dynamixel Y and P](robotis-dynamixel-y-p.md): 5 to 26 N·m all day on 24 V, for large robots.
- [Feetech STS3215](feetech-sts3215.md): 2.9 N·m stall for less than an XL330, with less control and thinner documents.
- [Damiao DM-J](damiao-dm-j.md): for shoulders and elbows of a kilogram-class arm. The smallest costs less than half of an XM430
  and gives 3 N·m all day.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

<!-- papers:start -->
## Papers

- **[Around the World](../../papers/small-walkers.md#around-the-world),** 2026: Fit stiffness, damping, friction and rotor inertia on one leg in a stand, train with that, and run a network of 128 by 128 on an ESP32-S3: it takes 0.6 ms.
- **[The Open Ant](../../papers/small-walkers.md#the-open-ant),** 2026: Feed a robot that learns for hours from the mains through screwed terminals: a plug that shakes loose looks like a fault of the bus.
<!-- papers:end -->

## Sources

1. [ROBOTIS Docs: XL330-M288](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/), accessed 2026-12-23
2. [ROBOTIS Docs: XC330-M288](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-m288/), accessed 2026-12-23
3. [ROBOTIS Docs: XL430-W250](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl430-w250/), accessed 2026-12-23
4. [ROBOTIS e-Manual: XC430-W240](https://emanual.robotis.com/docs/en/dxl/x/xc430-w240/), accessed 2026-12-23
5. [ROBOTIS Docs: XM430-W350](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm430-w350/), accessed 2026-12-23
6. [ROBOTIS Docs: XM540-W270](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm540-w270/), accessed 2026-12-23
7. [ROBOTIS Docs: U2D2](https://docs.robotis.com/docs/parts/interface/u2d2/), accessed 2026-12-23
8. [dynamixel_hardware_interface README](https://github.com/ROBOTIS-GIT/dynamixel_hardware_interface), accessed 2026-12-23
9. [ROBOTIS Docs: 2XL430-W250](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/2xl430-w250/), accessed 2026-12-24
10. [ROBOTIS Docs: 2XC430-W250](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/2xc430-w250/), accessed 2026-12-24
11. [ROBOTIS Docs: XH430-V210](https://docs.robotis.com/docs/dxl/model_reference/x_series/xh_series/xh430-v210/), accessed 2026-12-24
12. [ROBOTIS Docs: XH540-V150](https://docs.robotis.com/docs/dxl/model_reference/x_series/xh_series/xh540-v150/), accessed 2026-12-24
13. [ROBOTIS Docs: XC330-T288](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-t288/), accessed 2026-12-24
14. [Q8bot paper: jumps, drops and repair](https://arxiv.org/abs/2508.01149), accessed 2026-12-30
15. [Micro Dog: a small note from the creator](https://github.com/moieboy9999/Micro_Dog/blob/main/A%20small%20note%20from%20the%20creator.md), accessed 2026-12-30
16. [The Open Ant paper, thermal test](https://arxiv.org/abs/2607.18488), accessed 2026-12-30
17. [Around the World paper: causes of the failures](https://arxiv.org/abs/2610.02728), accessed 2026-12-30
