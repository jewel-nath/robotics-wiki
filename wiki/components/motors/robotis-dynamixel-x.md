---
type: part
name: ROBOTIS Dynamixel X series
summary: ROBOTIS's smart servos from the 18 g XL330 (0.5 N·m stall at 5 V) to the 165 g XM540 (10.6 N·m at 12 V), with an absolute encoder, one bus for all and current control on most models; the usual motor of research hands, desk arms and teaching robots.
tags: [torque-control]
keywords: [robotis, dynamixel, xl330, xc330, xl430, xc430, xm430, xm540, u2d2, serial-bus-servo, smart-servo, current-control, protocol-2, dynamixel-sdk]
kind: bus-servo
alternatives: [feetech-sts3215, damiao-dm-j, pwm-servo]
evidence: researched
last_verified: 2026-12-23
---

# ROBOTIS Dynamixel X series

Smart servos with motor, gears, driver and a 12-bit absolute encoder in one case, chained on one bus [1]. They suit hands, desk arms,
heads and small wheeled robots. You pay for documents, current control and years of software.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Bus servo**

| Model | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dynamixel XL330-M288-T | 0.52 | 103 | 3.7-6 | 1.47 | 288.4 | 4,096 | 18 | 20 × 34 × 26 | TTL bus | [$27.49](https://robotis.us/products/dynamixel-xl330-m288-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/) | Torque, speed and current at 5 V |
| Dynamixel XC330-M288-T | 0.93 | 81 | 3.7-6 | 1.8 | 288.35 | 4,096 | 23 | 20 × 34 × 26 | TTL bus | [$103.39](https://robotis.us/products/dynamixel-xc330-m288-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-m288/) | Torque, speed and current at 5 V |
| Dynamixel XL430-W250-T | 1.4 | 57 | 6.5-12 | 1.3 | 258.5 | 4,096 | 57 | 28.5 × 46.5 × 34 | TTL bus | [$27.50](https://robotis.us/products/dynamixel-xl430-w250-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl430-w250/) | Torque, speed and current at 11.1 V |
| Dynamixel XC430-W240-T | 1.9 | 70 | 6.5-14.8 | 1.4 | 245.22 | 4,096 | 65 | 28.5 × 46.5 × 34 | TTL bus | [$137.89](https://robotis.us/products/dynamixel-xc430-w240-t), 2026-12-24 | [2026-12-24](https://emanual.robotis.com/docs/en/dxl/x/xc430-w240/) | Torque, speed and current at 12 V |
| Dynamixel XM430-W350 | 4.1 | 46 | 10-14.8 | 2.3 | 353.5 | 4,096 | 82 | 28.5 × 46.5 × 34 | TTL bus, RS485 | [$310.39](https://robotis.us/products/dynamixel-xm430-w350-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm430-w350/) | Torque, speed and current at 12 V. T has the TTL plug, R the RS485 one; the price is that of the T |
| Dynamixel XM540-W270 | 10.6 | 30 | 10-14.8 | 4.4 | 272.5 | 4,096 | 165 | 33.5 × 58.5 × 44 | TTL bus, RS485 | [$482.89](https://robotis.us/products/dynamixel-xm540-w270-t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm540-w270/) | Torque, speed and current at 12 V. T has the TTL plug, R the RS485 one; the price is that of the T |

**Servo adapter**

| Model | Bus or plug | Price | Read |
|---|---|---|---|
| U2D2 | USB, TTL bus, RS485 | [$36.92](https://robotis.us/products/u2d2), 2026-12-23 | [2026-12-23](https://docs.robotis.com/docs/parts/interface/u2d2/) |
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

"Feels force" means that the motor takes a torque command. ROBOTIS gives stall torque only, so plan with about a third of it. Prices are
from ROBOTIS's US shop, with the T plug. The XL430 is the best value here; the metal XM models cost ten times as much.

## Using it

- **Adapter:** the U2D2 links a PC to both kinds of bus, up to 6 Mbps [7]. **It does not feed the servos;** they need
  their own supply [7].
- **Software:** the [DynamixelSDK](https://github.com/ROBOTIS-GIT/DynamixelSDK) for C++, Python and more, and ROBOTIS's own hardware
  interface for [ros2_control](../../software/manipulation/ros2-control.md) [8]. From a microcontroller:
  [OpenCR](../microcontrollers/robotis-opencr.md) has the plugs on the board.
- **Bus:** 9,600 baud to 4 or 4.5 Mbaud by model, IDs 0 to 252 [1][3].
- **Current-based position mode** holds a place with a limit on its force: good for fingers and grippers [1][5].
- **The manual moved.** ROBOTIS is closing the e-Manual site; its pages are now at docs.robotis.com, so old links will break [1].

## Traps

- **5 V and 12 V models look alike in a list.** An XL330 takes 6 V at most [1]. Never put it on the bus of a 12 V arm.
- **The XL430 and XC430 cannot limit their torque by current** [3][4]. A gripper on them pushes until it stalls. Take an XL330, XC330 or
  XM430 for fingers.
- **Plastic gears in the XL330 and XL430** [1][3] suit light loads; shocks strip them. The XC models have metal gears.
- **Do not plug or unplug a servo while the bus has power** [7].
- **No brake:** arms drop when torque goes off, as on [ALOHA](../../robots/aloha.md).

## Alternatives

- [Feetech STS3215](feetech-sts3215.md): 2.9 N·m stall for less than an XL330, with less control and thinner documents.
- [Damiao DM-J](damiao-dm-j.md): for shoulders and elbows of a kilogram-class arm. The smallest costs less than half of an XM430
  and gives 3 N·m all day.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

## Sources

1. [ROBOTIS Docs: XL330-M288](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/), accessed 2026-12-23
2. [ROBOTIS Docs: XC330-M288](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-m288/), accessed 2026-12-23
3. [ROBOTIS Docs: XL430-W250](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl430-w250/), accessed 2026-12-23
4. [ROBOTIS e-Manual: XC430-W240](https://emanual.robotis.com/docs/en/dxl/x/xc430-w240/), accessed 2026-12-23
5. [ROBOTIS Docs: XM430-W350](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm430-w350/), accessed 2026-12-23
6. [ROBOTIS Docs: XM540-W270](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm540-w270/), accessed 2026-12-23
7. [ROBOTIS Docs: U2D2](https://docs.robotis.com/docs/parts/interface/u2d2/), accessed 2026-12-23
8. [dynamixel_hardware_interface README](https://github.com/ROBOTIS-GIT/dynamixel_hardware_interface), accessed 2026-12-23
