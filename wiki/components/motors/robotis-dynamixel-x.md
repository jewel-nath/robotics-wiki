---
type: part
name: ROBOTIS Dynamixel X series
summary: ROBOTIS's smart servos from the 18 g XL330 (0.5 N·m stall at 5 V) to the 165 g XM540 (10.6 N·m at 12 V), with an absolute encoder, one bus for all and current control on most models; the usual motor of research hands, desk arms and teaching robots.
tags: [robotis, dynamixel, xl330, xc330, xl430, xc430, xm430, xm540, u2d2, serial-bus-servo, smart-servo, current-control, protocol-2, dynamixel-sdk]
category: actuator
subcategory: serial-bus-servo
maker: ROBOTIS
model: Dynamixel X series
specs: {stall_torque_nm: "0.52 (XL330-M288, 5 V) to 10.6 (XM540-W270, 12 V)", speed_rpm: "30 to 103", voltage_v: "5 or 12 by model", mass_g: "18 to 165", encoder_counts: 4096, baud: "9600 to 4500000", ids: "0-252"}
interfaces: [ttl-bus, rs485]
cost: {usd: 27.49, qty: 1, as_of: 2026-12-23, source: "https://robotis.us/products/dynamixel-xl330-m288-t"}
where_to_buy:
  - {seller: ROBOTIS US, url: "https://robotis.us/products/dynamixel-xl330-m288-t", as_of: 2026-12-23}
datasheet: "https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/"
alternatives: [feetech-sts3215, damiao-dm-j, pwm-servo]
evidence: researched
last_verified: 2026-12-23
---

# ROBOTIS Dynamixel X series

Smart servos with motor, gears, driver and a 12-bit absolute encoder in one case, chained on one bus [1]. They suit hands, desk arms,
heads and small wheeled robots. You pay for documents, current control and years of software.

## Specs

At the recommended voltage. Read the name as series, size, gear ratio and plug: XM430-W350-**T** has the three-pin TTL plug, **R** the
four-pin RS-485 one.

| Model | Supply | Stall torque | No load | Mass | Gears | Feels force | Price |
|---|---|---|---|---|---|---|---|
| XL330-M288 [1] | 3.7 to 6 V, best 5 V | 0.52 N·m, 1.47 A | 103 rpm | 18 g | plastic | yes | $27.49 [7] |
| XC330-M288 [2] | 3.7 to 6 V, best 5 V | 0.93 N·m, 1.80 A | 81 rpm | 23 g | metal | yes | $103.39 [8] |
| **XL430-W250** [3] | 6.5 to 12 V | 1.4 N·m at 11.1 V, 1.3 A | 57 rpm | 57 g | plastic | no | $27.50 [11] |
| XC430-W240 [4] | 6.5 to 14.8 V | 1.9 N·m at 12 V, 1.4 A | 70 rpm | 65 g | metal | no | |
| XM430-W350 [5] | 10 to 14.8 V | 4.1 N·m at 12 V, 2.3 A | 46 rpm | 82 g | metal | yes | $310.39 [12] |
| XM540-W270 [6] | 10 to 14.8 V | 10.6 N·m at 12 V, 4.4 A | 30 rpm | 165 g | metal | yes | $482.89 [13] |

"Feels force" means that the motor takes a torque command. ROBOTIS gives stall torque only, so plan with about a third of it. Prices are
from ROBOTIS's US shop on 2026-12-23, with the T plug. The XL430 is the best value here; the metal XM models cost ten times as much.

## Using it

- **Adapter:** the U2D2 links a PC to both kinds of bus, up to 6 Mbps, for $36.92 [14]. **It does not feed the servos;** they need
  their own supply [9].
- **Software:** the [DynamixelSDK](https://github.com/ROBOTIS-GIT/DynamixelSDK) for C++, Python and more, and ROBOTIS's own hardware
  interface for [ros2_control](../../software/manipulation/ros2-control.md) [10]. From a microcontroller:
  [OpenCR](../microcontrollers/robotis-opencr.md) has the plugs on the board.
- **Current-based position mode** holds a place with a limit on its force: good for fingers and grippers [1][5].
- **The manual moved.** ROBOTIS is closing the e-Manual site; its pages are now at docs.robotis.com, so old links will break [1].

## Traps

- **5 V and 12 V models look alike in a list.** An XL330 takes 6 V at most [1]. Never put it on the bus of a 12 V arm.
- **The XL430 and XC430 cannot limit their torque by current** [3][4]. A gripper on them pushes until it stalls. Take an XL330, XC330 or
  XM430 for fingers.
- **Plastic gears in the XL330 and XL430** [1][3] suit light loads; shocks strip them. The XC models have metal gears.
- **Do not plug or unplug a servo while the bus has power** [9].
- **No brake:** arms drop when torque goes off, as on [ALOHA](../../robots/aloha.md).

## Alternatives

- [Feetech STS3215](feetech-sts3215.md): 2.9 N·m stall for about $17, with less control and thinner documents.
- [Damiao DM-J](damiao-dm-j.md): for shoulders and elbows of a kilogram-class arm. At about $120 the smallest costs less than an XM430
  and gives 3 N·m all day.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

## Sources

1. [ROBOTIS Docs: XL330-M288](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/), accessed 2026-12-23
2. [ROBOTIS Docs: XC330-M288](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-m288/), accessed 2026-12-23
3. [ROBOTIS Docs: XL430-W250](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl430-w250/), accessed 2026-12-23
4. [ROBOTIS e-Manual: XC430-W240](https://emanual.robotis.com/docs/en/dxl/x/xc430-w240/), accessed 2026-12-23
5. [ROBOTIS Docs: XM430-W350](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm430-w350/), accessed 2026-12-23
6. [ROBOTIS Docs: XM540-W270](https://docs.robotis.com/docs/dxl/model_reference/x_series/xm_series/xm540-w270/), accessed 2026-12-23
7. [ROBOTIS US: XL330-M288-T](https://robotis.us/products/dynamixel-xl330-m288-t), accessed 2026-12-23
8. [ROBOTIS US: XC330-M288-T](https://robotis.us/products/dynamixel-xc330-m288-t), accessed 2026-12-23
9. [ROBOTIS Docs: U2D2](https://docs.robotis.com/docs/parts/interface/u2d2/), accessed 2026-12-23
10. [dynamixel_hardware_interface README](https://github.com/ROBOTIS-GIT/dynamixel_hardware_interface), accessed 2026-12-23
11. [ROBOTIS US: XL430-W250-T](https://robotis.us/products/dynamixel-xl430-w250-t), accessed 2026-12-23
12. [ROBOTIS US: XM430-W350-T](https://robotis.us/products/dynamixel-xm430-w350-t), accessed 2026-12-23
13. [ROBOTIS US: XM540-W270-T](https://robotis.us/products/dynamixel-xm540-w270-t), accessed 2026-12-23
14. [ROBOTIS US: U2D2](https://robotis.us/products/u2d2), accessed 2026-12-23
