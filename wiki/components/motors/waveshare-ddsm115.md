---
type: part
name: Waveshare DDSM115 direct-drive wheel
summary: A 101 mm rubber wheel with motor, driver and encoder inside, 0.96 N·m rated at 115 rpm on 18 V over RS485; two of them drive a robot of up to about 10 kg without gears, noise or a motor board.
tags: []
keywords: [waveshare, ddsm115, ddsm210, ddsm315, ddsm350, dfrobot, m0601, direct-drive, hub-motor, wheel, rs485, mobile-base]
kind: hub-motor
alternatives: [zltech-zllg, hoverboard-hub-motor, dc-gear-motor]
evidence: researched
last_verified: 2026-12-23
---

# Waveshare DDSM115 direct-drive wheel

A small wheel that is its own motor: no gearbox, with the driver, a Hall sensor and a 4,096-count encoder inside [1]. It closes the gap
between toy gear motors and the 3 kg hub motors of delivery robots. DFRobot sells what looks like the same
motor as the M0601: its torque and speed are the same [4].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rated torque (N·m) | Stall torque (N·m) | Peak torque (N·m) | Rated speed (rpm) | No-load speed (rpm) | Supply (V) | Rated current (A) | Peak current (A) | Stall current (A) | Counts a turn | Wheel (mm) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DDSM115 | Waveshare | 0.96 | 2.0 | — | 115 | 200 | 12-24 | 1.25 | — | 2.7 | 4,096 | 101 | 765 | RS485 | [$64.99](https://www.waveshare.com/ddsm115.htm), 2026-12-24 | [2026-12-23](https://www.waveshare.com/ddsm115.htm) | Rated at 18 V |
| DDSM350-CT | Waveshare | 1.1 | — | 3 | 270 | 350 | 24-36 | 2.2 | 5.8 | — | 4,096 | 110 | 1,286 | CAN, UART | [$109.99](https://www.waveshare.com/ddsm350-ct.htm), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/DDSM350-CT) | Rated at 24 V |
| M0601 | DFRobot | 0.96 | 2.0 | — | 115 | 200 | 18 | 1.25 | — | 2.7 | 4,096 | 102 | — | RS485 | [$64.50](https://www.dfrobot.com/product-3077.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-3077.html) | — |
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

**What a pair pulls** (computed): 38 N rated and 79 N for a moment, at 0.61 m/s. That moves about 12 kg on carpet up a wheelchair ramp,
with the rule in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

**Its family.** The smaller DDSM210 gives a quarter of the torque. The DDSM350-CT runs on 24 to 36 V, speaks CAN or serial (UART),
and has an emergency-stop input on its plug [3].

## Using it

- **Wiring:** two plugs, one for power and one for RS485 [2]. A PC needs a USB-to-RS485 adapter; a microcontroller needs an RS485
  transceiver.
- **Set the ID of each wheel alone** on the bus; it is kept without power [2].
- **Acceleration** is a field in every speed command, so gentle starts need no code of your own [2].

## Traps

- **The brake is electric.** It works in speed mode, with the power on [2]. A parked robot on a slope rolls away when the power goes.
- **The wheel is a tyre, not a hub.** You cannot fit an omni or mecanum wheel on it.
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
