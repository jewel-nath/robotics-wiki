---
type: part
name: Waveshare DDSM direct-drive wheels
summary: A 101 mm rubber wheel with motor, driver and encoder inside, 0.96 N·m rated at 115 rpm on 18 V over RS485; two of them drive a robot of up to about 10 kg without gears, noise or a motor board; with its smaller, faster and larger sisters.
tags: []
keywords: [waveshare, ddsm115, ddsm210, ddsm315, ddsm350, ddsm400, lin, dfrobot, m0601, direct-drive, hub-motor, wheel, rs485, mobile-base, fit1001]
kind: hub-motor
alternatives: [zltech-zllg, hoverboard-hub-motor, dc-gear-motor]
evidence: researched
last_verified: 2026-12-28
---

# Waveshare DDSM direct-drive wheels

A small wheel that is its own motor: no gearbox, with the driver, a Hall sensor and a 4,096-count encoder inside [1]. It closes the gap
between toy gear motors and the 3 kg hub motors of delivery robots. DFRobot sells what looks like the same
motor as the M0601: its torque and speed are the same [4].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Hub motor**

| Model | Maker | Rated torque (N·m) | Stall torque (N·m) | Peak torque (N·m) | Rated speed (rpm) | No-load speed (rpm) | Supply (V) | Rated current (A) | Peak current (A) | Stall current (A) | Counts a turn | Wheel (mm) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DDSM115 | Waveshare | 0.96 | 2.0 | — | 115 | 200 | 12-24 | 1.25 | — | 2.7 | 4,096 | 101 | 765 | RS485 | [$64.99](https://www.waveshare.com/ddsm115.htm), 2026-12-24 | [2026-12-23](https://www.waveshare.com/ddsm115.htm) | Rated at 18 V |
| DDSM350-CT | Waveshare | 1.1 | — | 3 | 270 | 350 | 24-36 | 2.2 | 5.8 | — | 4,096 | 110 | 1,286 | CAN, UART | [$109.99](https://www.waveshare.com/ddsm350-ct.htm), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/DDSM350-CT) | Rated at 24 V |
| DDSM210 | Waveshare | 0.25 | 0.85 | — | 98 | 210 | 11-22 | 0.5 | — | 3 | 4,096 | — | 260 | UART | [$23.99](https://www.waveshare.com/ddsm210.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/ddsm210.htm) | Rated at 14.4 V |
| DDSM315 | Waveshare | 0.55 | 1.1 | — | 200 | 315 | 12-24 | 1.45 | — | 3.5 | 4,096 | — | 349 | RS485 | [$49.99](https://www.waveshare.com/ddsm315.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/ddsm315.htm) | Rated at 18 V |
| DDSM400 | Waveshare | 0.15 | 0.3 | — | 100 | 400 | 9-28 | 0.24 | — | 1 | 4,096 | — | 236 | lin | [$25.99](https://www.waveshare.com/ddsm400.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/ddsm400.htm) | Rated at 25.2 V |
| M0601 | DFRobot | 0.96 | 2.0 | — | 115 | 200 | 18 | 1.25 | — | 2.7 | 4,096 | 102 | — | RS485 | [$64.50](https://www.dfrobot.com/product-3077.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-3077.html) | — |

**Servo adapter**

| Model | Maker | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| DDSM Driver HAT (A) | Waveshare | 11-24 | 85 × 57 | USB, UART, RS485, Wi-Fi | [$21.99](https://www.waveshare.com/ddsm-driver-hat-a.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/ddsm-driver-hat-a.htm) | For DDSM115, DDSM210 and DDSM315; the supply must match the wheels. Board (B) is for the DDSM400 |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| DDSM115 | [STEP](https://files.waveshare.com/upload/c/c9/DDSM115_STEP.zip) | — | — | — | — |
| DDSM210 | [STEP](https://files.waveshare.com/wiki/DDSM210/DDSM210-step.zip), two versions in the zip: DDSM210.STEP with a wheel of 72.6 mm, and one of 2025-02-19 with 74.5 mm. Measure yours | — | — | — | — |
| DDSM315 | [STEP](https://files.waveshare.com/wiki/DDSM315/DDSM315_STEP.zip) | — | — | — | — |
| DDSM400 | [STEP](https://files.waveshare.com/wiki/DDSM400/DDSM400_STEP.zip) | — | — | — | — |
| DDSM Driver HAT (A) | [STEP](https://files.waveshare.com/wiki/DDSM-Driver-HAT-%28A%29/DDSM_Driver_HAT_%28A%29_STEP.zip) | 57.02 × 85.02 × 1.6 | 4 × Ø3, 49 × 58 apart, the first at (3.51, 23.51) | 12.06 above, 5.2 below | 0.94 past the lower edge |
<!-- models:end -->

## Specs

| Spec | Value | Source |
|---|---|---|
| Supply | 18 V rated (5 lithium cells) [1]; 12 to 24 V allowed [2] | |
| Size | the "115" is the speed, not the size: the tyre measures 101 mm in Waveshare's own CAD | [1] |
| Bus | RS485 at 115,200 baud, 10-byte frames with a checksum; an ID for each wheel | [2] |
| Modes | current, speed (the default) and position | [2] |
| Reports | speed, position, current, winding temperature, error codes | [2] |
| Protection | IP54, up to 50 dB | [1] |
| It switches itself off | at 3 A of supply current, 4.6 A in a phase or 5 s of stall, each time for 5 s; at 80 °C until it is below 75 °C | [2] |
| Speed command | whole rpm only, ±330. One rpm is 5.3 mm/s of floor (computed) | [2] |
| Position | 0 to 32,767 for one turn in the answer to a drive command; only 8 bits in the answer to a query. **No counter of turns** | [2][8] |
| Held by | three M2.5 screws on a circle of 15.2 mm, round a stub of 19 mm with a flat; from one side only. Thread 5 to 6 mm deep | [9][10] |

**What a pair pulls** (computed): 38 N rated and 79 N for a moment, at 0.61 m/s. That moves about 12 kg on carpet up a wheelchair ramp,
with the rule in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

**Its family.** Take the DDSM115 unless one of these fits better:

| Wheel | Talks over | For |
|---|---|---|
| DDSM210 | UART [5] | a robot of about 3 kg: a quarter of the torque |
| the same as DFRobot's FIT1001 | UART | torque, speed and count are those of the DDSM210, and it costs more. The shop sells version 2.0 for [11 to 28 V](https://www.dfrobot.com/product-2856.html), the wiki still describes the first one for 11 to 22 V: with an old one, or one of unknown version, stay under 22 |
| DDSM315 | RS485 [6] | faster driving: up to 200 rpm under load, half the torque |
| DDSM400 | LIN [6] | a light and fast car on any supply from 9 to 28 V |
| DDSM350-CT | CAN or serial (UART) [3] | more speed and torque on 24 to 36 V, with an emergency-stop input on its plug [3] |

## Using it

- **Wiring:** two plugs, one for power and one for RS485 [2]. A PC needs a [USB-to-RS485 adapter](../communication/rs485.md); a microcontroller needs an RS485
  transceiver.
- **A ready board:** Waveshare's DDSM Driver HAT (A) is an ESP32 that takes JSON commands over USB, serial or Wi-Fi. It has four plugs for the
  DDSM115 or DDSM315 and four for the DDSM210 [7]. The DDSM400 needs board (B), because of its LIN bus.
- **Set the ID of each wheel alone** on the bus; it is kept without power [2].
- **Acceleration** is a field in every speed command, so gentle starts need no code of your own [2]. Larger is gentler: about 3.6 ms for each rpm and each unit, and 0 is as hard as 1 (measured by a user on an unloaded M0601 [8]).
  It does not soften a stop: ramp down in your own code.
- **How often?** One command and its answer take about 3.2 ms with the motor's own delay, so two wheels on one bus can be asked about 150 times a second (computed from [2][11]). 50 to 100 times is a safe choice.
- **Clear the receive buffer before each question.** One user got about 15 % of the answers mixed up until he did; answers come in pieces of 2 to 3 bytes [11].
- **Ready drivers:** [b-dosymzhan/ddsm115_ros2](https://github.com/b-dosymzhan/ddsm115_ros2) for ros2_control on Humble (Apache-2.0) [11], [lazytatzv/ddsm115_driver](https://github.com/lazytatzv/ddsm115_driver) on Jazzy (its licence file says MIT, its README Apache). Both check the
  answers and stop when ROS stops commanding. We ran neither.

## Traps

- **It does not stop when the commands stop.** The motor has no time-out of its own: "if RS485 hardware/bus fails, wheels will continue to run according to the last command received" [12]. Waveshare's board has a heartbeat for this, which is **off**
  until you set it [13]. So whatever speaks to the wheels needs a watchdog of its own, and the robot needs a [stop that cuts the power](../power/emergency-stop.md). For DFRobot's M0601 some write that it coasts after 20 ms without a command; the maker's manual
  does not say so [8]. Test yours with the wheels in the air.
- **Slow driving is coarse.** 0.05 m/s would be 9.45 rpm, and you can order 9 or 10. Close a loop of your own over the position, or change between the two. "Smooth at 1 rpm" is a seller's word; nobody we found has measured it.
- **Holding a slope** at 0 rpm holds a speed, not a place, and its stall protection may let go after 5 s. Not documented: test it.
- **On a mains supply** a wheel that is turned from outside feeds current back and can switch the supply off; users add a diode and 2,200 µF [14]. A battery takes it.

- **The brake is electric.** It works in speed mode, with the power on [2]. A parked robot on a slope rolls away when the power goes.
- **The wheel is a tyre, not a hub.** You cannot fit an omni or mecanum wheel on it.
- **Four sisters, four buses.** A DDSM210, DDSM400 or DDSM350-CT does not work on the RS485 line of the DDSM115.
- **Left and right wheels turn opposite ways** for the same command. Negate one in code, once, in one place.
- **It carries about 10 kg at most in a pair on carpet.** Heavier robots need [ZLTECH's hub motors](zltech-zllg.md).

## Alternatives

- [DC gear motor](dc-gear-motor.md): cheaper in the small sizes, weaker or slower, with gear play; right for robots under 3 kg.
- [ZLTECH ZLLG65](zltech-zllg.md): six times the torque and four times the mass, for 25 to 50 kg robots.
- [Feetech STS3215](feetech-sts3215.md) as a wheel motor: as strong, but it turns at half the speed or less.

## Sources

1. [Waveshare: DDSM115 direct-drive servo motor](https://www.waveshare.com/ddsm115.htm), accessed 2026-12-23
2. [Waveshare wiki: DDSM115, wiring and protocol](https://www.waveshare.com/wiki/DDSM115), accessed 2026-12-23
3. [Waveshare docs: DDSM350-CT](https://docs.waveshare.com/DDSM350-CT), accessed 2026-12-24
4. [DFRobot: M0601 hub motor](https://www.dfrobot.com/product-3077.html), accessed 2026-12-23
5. [Waveshare: DDSM210](https://www.waveshare.com/ddsm210.htm), accessed 2026-12-24
6. [Waveshare: DDSM315, with a table of the whole family](https://www.waveshare.com/ddsm315.htm), accessed 2026-12-24
7. [Waveshare: DDSM Driver HAT (A)](https://www.waveshare.com/ddsm-driver-hat-a.htm), accessed 2026-12-24
8. [m0601-rs: the protocol, measured on one M0601](https://github.com/dougcalobrisi/m0601-rs/blob/main/docs/content/docs/protocol.md), accessed 2026-12-28
9. [Waveshare: DDSM115 drawing, DXF](https://files.waveshare.com/upload/a/a0/DDSM115_DXF.zip), accessed 2026-12-28
10. [Direct Drive Tech: manual of the M0601C, 16 pages](https://d2air1d4eqhwg2.cloudfront.net/media/files/a48110eb-432c-4083-a159-9e0f35913b23.pdf), accessed 2026-12-28
11. [ddsm115_ros2: driver, protocol, what went wrong](https://github.com/b-dosymzhan/ddsm115_ros2), accessed 2026-12-28
12. [ros_ddsm115_driver: README](https://github.com/belovictor/ros_ddsm115_driver), accessed 2026-12-28
13. [Waveshare wiki: DDSM Driver HAT (A), heartbeat](https://www.waveshare.com/wiki/DDSM_Driver_HAT_(A)), accessed 2026-12-28
14. [Simple Active Belt Tensioner: questions about its DDSM115](https://github.com/GeorgeWilkins/Simple-Active-Belt-Tensioner/blob/main/FAQ.md), accessed 2026-12-28
