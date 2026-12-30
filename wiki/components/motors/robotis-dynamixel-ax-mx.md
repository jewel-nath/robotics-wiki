---
type: part
name: "Older Dynamixel servos: AX, MX and XL-320"
summary: "The Dynamixel servos in older open robots such as Poppy and Blossom: AX-12A, MX-28, MX-64 and XL-320. Buy them to build or repair those robots; for a new design ROBOTIS itself points from the AX-12A to the XL430."
tags: []
keywords: [robotis, dynamixel, ax-12, ax-12a, mx-28, mx-64, xl-320, protocol-1, protocol-2, poppy, blossom, bioloid, smart-servo, repair]
kind: bus-servo
alternatives: [robotis-dynamixel-x, feetech-sts3215]
evidence: researched
last_verified: 2026-12-24
---

# Older Dynamixel servos: AX, MX and XL-320

Many open robots of the 2010s are built around these: [Poppy](../../robots/poppy-humanoid.md) has MX-28, MX-64 and AX-12 servos,
[Blossom](../../robots/blossom.md) five XL-320. They can still be bought, but new designs take the [X series](robotis-dynamixel-x.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dynamixel AX-12A | 1.5 | 59 | 9-12 | 1.5 | 254 | — | 54.6 | 32 × 50 × 40 | TTL bus | [$57.39](https://robotis.us/products/dynamixel-ax-12a), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/ax_series/ax-12a/) | Torque and speed at 12 V. Turns 300°, in steps of 0.29° |
| Dynamixel MX-28 | 2.5 | 55 | 10-14.8 | 1.4 | 193 | 4,096 | 72 | 35.6 × 50.6 × 35.5 | TTL bus, RS485 | [$298.89](https://robotis.us/products/dynamixel-mx-28t), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/mx_series/mx-28/) | Torque, speed and current at 12 V. The price is that of the MX-28T, with the TTL plug |
| Dynamixel MX-64 | 6.0 | 63 | 10-14.8 | 4.1 | 200 | 4,096 | 135 | 40.2 × 61.1 × 41 | TTL bus, RS485 | [$425.39](https://robotis.us/products/dynamixel-mx-64at), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/mx_series/mx-64-2/) | Torque, speed and current at 12 V. Mass and price are those of the MX-64AT, with the TTL plug |
| Dynamixel XL-320 | 0.39 | 114 | 6-8.4 | 1.1 | 238 | — | 16.7 | 24 × 36 × 27 | TTL bus | [$29](https://store-usa.arduino.cc/products/dynamixel-xl-320), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl320/) | Torque and speed at 7.4 V. Turns 300°, in steps of 0.29°. Out of stock at this shop on 2026-12-24 |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Dynamixel MX-28 | [STEP](https://en.robotis.com/service/download.php?no=121) |
| Dynamixel MX-64 | [STEP](https://en.robotis.com/service/download.php?no=140) |
| Dynamixel XL-320 | [STEP](https://en.robotis.com/service/download.php?no=151) |
<!-- models:end -->

## What replaces them

| Old servo | Look at | Difference |
|---|---|---|
| AX-12A | XL430-W250, which ROBOTIS calls its direct replacement [1] | about the same torque, half the price, a full turn and 4,096 steps |
| MX-28 | XM430-W210 or XM430-W350 | more torque, nearly the same price, smaller; the holes are elsewhere |
| MX-64 | XM540-W270 | stronger, smaller, a little dearer |
| XL-320 | XL330-M288 | more torque and force control, but 5 V instead of 7.4 V |

Only the first line is ROBOTIS's word. The others are the wiki's own, from the figures of both. **A new servo has another case,** so the printed
parts around it change too.

## Using it

- **Find out the protocol first.** The AX-12A speaks Dynamixel protocol 1.0 [1], the XL-320 protocol 2.0 [2]. An MX comes with 1.0 and can get
  2.0 with new firmware [3]. That firmware also moves the addresses in its memory, so a robot's old program no longer fits.
- **Adapter:** ROBOTIS no longer makes the USB2Dynamixel and names the U2D2 in its place [3]: [Servo adapters](../motor-drivers/servo-adapter.md).
- **T or R:** as on the X series, T has the three-pin TTL plug and R the RS485 one.

## Traps

- **The XL-320 has a lower supply than the others:** 6 to 8.4 V [2]. The 12 V bus of an AX or MX is too much for it.
- **The AX-12A and XL-320 turn 300° and count in steps of 0.29°** [1][2]. They cannot be used as an exact joint.
- **The MX-28 has no force control,** not even with protocol 2.0 [5]. The MX-64 with protocol 2.0 has it [4].

## Alternatives

- [Dynamixel X](robotis-dynamixel-x.md) for a new robot from the same maker.
- [Feetech STS3215](feetech-sts3215.md): much cheaper, and strong enough for most arms of that size.

<!-- papers:start -->
## Papers

- **[RealAnt](../../papers/small-walkers.md#realant),** 2020: Build a robot that learns by trying from servos with a torque limit and a thermometer, halve their torque, and keep it light with short legs.
<!-- papers:end -->

## Sources

1. [ROBOTIS Docs: AX-12A](https://docs.robotis.com/docs/dxl/model_reference/ax_series/ax-12a/), accessed 2026-12-24
2. [ROBOTIS Docs: XL-320](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl320/), accessed 2026-12-24
3. [ROBOTIS Docs: MX-28](https://docs.robotis.com/docs/dxl/model_reference/mx_series/mx-28/), accessed 2026-12-24
4. [ROBOTIS Docs: MX-64 with protocol 2.0](https://docs.robotis.com/docs/dxl/model_reference/mx_series/mx-64-2/), accessed 2026-12-24
5. [ROBOTIS Docs: MX-28 with protocol 2.0](https://docs.robotis.com/docs/dxl/model_reference/mx_series/mx-28-2/), accessed 2026-12-24
