---
type: part
name: Feetech HLS series
summary: "Feetech's bus servos that hold a torque you set, from the 21 g HLS3606M (0.59 N·m stall at 6 V) to the HLS3930M in the size of the STS3215 (3.4 N·m at 12 V): for fingers and grippers that must not crush what they hold."
tags: [torque-control]
keywords: [feetech, hls3606m, hls3615m, hl-3615, hls3915m, hls3930m, hl-3606, hl-3915, hl-3930, cf35-12, constant-force, current-control, serial-bus-servo, gripper, hand]
kind: bus-servo
alternatives: [feetech-sts3215, robotis-dynamixel-x]
evidence: vendor-claim
last_verified: 2026-12-29
---

# Feetech HLS series

The bus servos of the STS family with one thing more: a mode that keeps the motor's current constant, so the servo pushes with the torque you
set and no harder [3]. That suits fingers and grippers.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Rated torque (N·m) | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Rated current (A) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HLS3606M (HL-3606-C001) | 0.15 | 0.59 | 111 | 4.5-7.4 | 0.35 | 1.3 | — | 4,096 | 20.6 | 23 × 12 × 27.5 | TTL bus | [$50](https://aifitlab.com/products/feetech-hl-3606-servo-motor), 2026-12-24 | [2026-12-24](https://www.feetechrc.com/720955) | Torque and speed at 6 V |
| HLS3615M (HL-3615-C002) | 0.08 | 0.25 | 290 | 5-8.4 | — | — | 96 | 4,096 | 35.8 | 34 × 20 × 23 | TTL bus | [$40](https://www.seeedstudio.com/Feetech-HLS3615M-C002-p-6704.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/Feetech-HLS3615M-C002-p-6704.html), a seller's figures | Torque and speed at 6 V. At 7.4 V 0.12 and 0.34 N·m, and 365 rpm. On back order on 2026-12-29 |
| HLS3915M (HL-3915-C001) | 0.44 | 1.39 | 100 | 4-14 | 0.5 | 1.5 | 320 | 4,096 | 35.8 | 20 × 34 × 23 | TTL bus | [$40](https://www.seeedstudio.com/Feetech-HLS3915M-C001-Servo-p-6661.html), 2026-12-29 | [2026-12-24](https://www.feetechrc.com/532111) | Torque and speed at 12 V |
| HLS3930M (HL-3930-C001) | 0.85 | 3.43 | 45 | 9-12.6 | 0.8 | 2.8 | 345 | 4,096 | 70.5 | 45.22 × 24.72 × 35 | TTL bus | — | [2026-12-24](https://www.feetechrc.com/705193) | Torque and speed at 12 V. Waveshare's CF35-12 has the same figures. No shop with a price was found on 2026-12-25 |
| HLS3950M (HL-3950-C001) | 1.23 | 4.9 | 75 | 9-12.6 | 0.6 | 2.4 | 345 | 4,096 | 74.5 | 45.22 × 24.72 × 35 | TTL bus | [$85](https://aifitlab.com/products/feetech-hl-3950-c001-servo-motor), 2026-12-27 | [2026-12-28](https://robonine.com/smart-serial-servo-motor-comparison-robotics/), a seller's figures | Figures as Robonine quotes the maker; the shop page links the maker's sheet. On Robonine's bench it pulled 6.2 N·m and took 6 A, more than twice the listed current. For a load that lasts the STS3250 is rated higher |
<!-- models:end -->

## Which one

| Servo | Rated torque, as Feetech writes it | For |
|---|---|---|
| HLS3606M | 1.5 kg·cm at 6 V [1] | fingers on tendons: [Aero Hand Open](../../robots/aero-hand-open.md) has seven |
| HLS3615M | 0.8 kg·cm at 6 V [5] | a trigger or a handle that must move fast: weak, but nearly 300 turns a minute |
| HLS3915M | 4.5 kg·cm at 12 V [2] | strong fingers and small wrists |
| HLS3930M | 8.7 kg·cm at 12 V [3] | the gripper of an arm with STS3215 servos: the same case |

The torques in the table above are converted from kg·cm (1 kg·cm = 0.0981 N·m). [MABEL's](../../robots/mabel.md) hands use the two larger ones.
Waveshare sells a servo named CF35-12 with the same torque, speed, current, gears and mass as the HLS3930M [4]; it does not say whose it is.
[MOSS](../../robots/moss.md) grips with it.

## Using it

- **Three ways to run it:** go to a position, hold a speed, or hold a current [3]. In the last one, write the torque to address 44 [3].
- **Bus and speed** are those of the STS servos: one half-duplex wire at 38,400 baud to 1 Mbaud [3]. So the same
  [adapters](../motor-drivers/servo-adapter.md) fit.
- **Start low.** The wiki's own advice: set a small torque first, close the gripper on something soft, then raise it.

## Traps

- **The supplies differ inside the family.** The HLS3606M takes 4.5 to 7.4 V [1], the HLS3930M 9 to 12.6 V [3]. Never put both on one supply.
- **Holding a torque is not measuring a force.** The servo knows its current. Gear friction stands between that and the fingertip.
- **Your software must know the mode.** A program written for the STS3215 moves it as a normal servo at best. Look for HLS in its list first.

## Alternatives

- [Feetech STS3215](feetech-sts3215.md): cheaper and known by more software, without the constant torque.
- [Dynamixel XL330 or XC330](robotis-dynamixel-x.md): current control, better documents and a ready ROS 2 interface.

## Sources

1. [Feetech: HL-3606-C001](https://www.feetechrc.com/720955), accessed 2026-12-24
2. [Feetech: HL-3915-C001](https://www.feetechrc.com/532111), accessed 2026-12-24
3. [Feetech: HL-3930-C001](https://www.feetechrc.com/705193), accessed 2026-12-24
4. [Waveshare: CF35-12 servo](https://www.waveshare.com/cf35-12.htm), accessed 2026-12-24
5. [Seeed: HL-3615-C002](https://www.seeedstudio.com/Feetech-HLS3615M-C002-p-6704.html), accessed 2026-12-29
