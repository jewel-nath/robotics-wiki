---
type: part
name: Encoders
summary: "Sensors for the angle or the turns of a shaft: a magnet over a chip for joints, a ring on a wheel shaft, a disc on a fast motor. Which one keeps its zero after power-off, how fine it is, and why the supply voltage decides which board can read it."
tags: [ros2-control, sensor-fusion, torque-control]
keywords: [encoder, magnetic-encoder, optical-encoder, quadrature, absolute, incremental, as5600, as5047p, amt102, aedt-9810, cancoder, through-bore, hall, odometry, cpr, ppr, simplefoc, sen0038, sen0230, tt-motor, measuring-wheel, dfrobot]
kind: encoder
alternatives: [dc-gear-motor, feetech-sts3215, odrive]
evidence: researched
last_verified: 2026-12-24
---

# Encoders

They tell a motor driver where the rotor is, a joint where it stands, and a wheel how far it has rolled. Many motors have one inside already:
[bus servos](../motors/feetech-sts3215.md), [hub motors](../motors/waveshare-ddsm115.md) and
[gear motors with an encoder](../motors/dc-gear-motor.md). Buy one only for a shaft that has none.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Angle error (°) | Logic (V) | Supply (V) | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AS5600 board (6357) | Adafruit | 0.4 | — | 3.3-5 | 4,096 | — | — | I2C, analog | [$5.95](https://www.adafruit.com/product/6357), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/6357) | Always address 0x36. 12 bits. The magnet is not in the box. Out of stock at the maker's shop on 2026-12-24 |
| AS5047P-TS_EK_AB | ams OSRAM | — | — | 3.3-5 | 16,384 | — | — | SPI, quadrature encoder, PWM | — | [2026-12-24](https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf) | Takes 3.0 to 3.6 V or 4.5 to 5.5 V, by how it is wired, and nothing between. 14 bits over SPI. Discontinued at DigiKey, without a price there, on 2026-12-24. The chip belongs to Infineon now |
| Through Bore Encoder V2 | REV Robotics | 0.5 | 3.3 | 3.3-5 | 8,192 | 23 | — | quadrature encoder, PWM | [$48](https://www.revrobotics.com/rev-11-3174/), 2026-12-24 | [2026-12-24](https://www.revrobotics.com/rev-11-3174/) | The full angle comes as a pulse of 12 bits, 1,000 times a second. For 1/2 inch hexagon shafts, with inserts for others. Up to 10,000 rpm |
| CANcoder | CTR Electronics | — | — | 6-16 | — | — | — | CAN | [$73.49](https://store.ctr-electronics.com/products/cancoder), 2026-12-24 | [2026-12-24](https://store.ctr-electronics.com/products/cancoder) | The price is without wires; with wires it costs more. CAN 2.0 and CAN FD. The maker's own software reads it. Not for a 24 V supply |
| AMT102-V | Same Sky (once CUI Devices) | — | — | 3.6-5.5 | 8,192 | — | — | quadrature encoder | [$36.29](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/AMT102-V/827015), 2026-12-24 | [2026-12-24](https://cdn.automationdirect.com/static/manuals/surestepmanual/amt10datasheet.pdf) | 2,048 lines, computed times 4; small switches set 16 sizes from 48. Its signals are nearly as high as its supply, so 5 V needs a level shifter to a 3.3 V board |
| AEDT-9810-Z00 | Broadcom | — | — | 4.5-5.5 | 20,000 | — | — | quadrature encoder | [$51.50](https://www.digikey.com/en/products/detail/broadcom-limited/AEDT-9810-Z00/5357137), 2026-12-24 | [2026-12-24](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/1917/AEDT-981x.pdf) | 5,000 lines, computed times 4. The disc is not in the box and must sit exactly. The supply range is the shop's. Up to 12,000 rpm |
| Magnetic Encoder Pair Kit (3081) | Pololu | — | — | 2.7-18 | 12 | — | — | quadrature encoder | [$9.95](https://www.pololu.com/product/3081), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/3081) | Counts of the motor's own shaft: times the gear ratio for the wheel. For two motors |
| Encoder kit for TT motors (SEN0038) | DFRobot | — | — | 5 | 20 | — | — | Gravity, digital | [$5.90](https://www.dfrobot.com/product-98.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0038) | For two motors. One signal: it does not tell forward from backward. By its circuit diagram the signal is as high as the supply: 5 V, too much for a 3.3 V pin. On a 65 mm wheel one count is 1 cm (computed) |
| Shaft encoder, 400 lines (SEN0230) | DFRobot | — | — | 5 | 1,600 | 234 | Ø39 × 36.5 | quadrature encoder | [$25](https://www.dfrobot.com/product-1601.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0230) | Up to 5,000 rpm. Open outputs: without a pull-up resistor no signal comes; two of 10 kΩ are in the box. Counts from zero after each start |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| AS5600 board (6357) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/6357%20AS5600%20Magnetic%20Sensor/6357%20AS5600%20Magnetic%20Sensor.step), licence MIT | 25.4 × 17.78 × 1.57 | 4 × Ø2.5, 20.32 × 12.7 apart, the first at (2.54, 2.54) | 2.96 above, 0 below | — |
| Through Bore Encoder V2 | [STEP](https://www.revrobotics.com/content/cad/REV-11-3174.STEP) | — | — | — | — |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Absolute or not

| Kind | After power-on | Take it for | Here |
|---|---|---|---|
| **Absolute** | knows its angle at once | joints, steered wheels, brushless motors | AS5600, AS5047P, REV, CANcoder |
| **Incremental** | counts from zero; it needs an end switch or a push to a stop | driven wheels, fast motors | AMT102-V, AEDT-9810, Pololu's kit |

An absolute one knows the angle within one turn, not how many turns there were. Behind a gearbox put it on the output shaft, or find the zero at each start.

## Which one

| Job | Take | Why |
|---|---|---|
| A first brushless motor, a slow joint | AS5600 | cheap, and a glued-on magnet is all the mechanics. [Berkeley Humanoid Lite](../../robots/berkeley-humanoid-lite.md) has one in each joint |
| Legs and other fast motors | AS5047P | made for up to 28,000 rpm [1]. [Stanford Doggo](../../robots/stanford-doggo.md) has one for each motor |
| A shaft that goes through the sensor | REV Through Bore V2 | bearing, inserts and case are part of it |
| A steered wheel on a CAN bus | CANcoder | [TidyBot++](../../robots/tidybot.md) has one for each caster |
| The back shaft of any motor | AMT102-V | a sleeve for each shaft from 2 to 8 mm is in the box |
| Plain TT motors that you have already | DFRobot's kit SEN0038 | a slotted disc on the back shaft, for two motors. Only 20 counts a turn, and no direction [6] |
| A measuring wheel, a slow axis | DFRobot SEN0230 | a closed metal case with a shaft of its own, 1,600 counts, cheaper than an AMT102-V [7] |
| The finest torque control | AEDT-9810 | in the motors of [Solo](../../robots/odri-solo.md) and [TriFinger](../../robots/trifinger.md) |

## Using it

- **Buy the right magnet.** North and south must lie side by side across the disc. Many round magnets have them on the two flat faces, and
  those do not work lying flat [2].
- **Centre it.** For the AS5047P Infineon counts with a magnet that is at most 0.5 mm off the middle, and still gives up to 1.2° of error [1]. A printed
  holder that sits on the shaft's bearing helps.
- **Lines, pulses and counts.** A maker's 2,048 lines are 8,192 counts, because both edges of both signals count [3]. The rows above have counts.
- **Pick a chip that can count.** At 3,000 rpm an AMT102-V gives about 410,000 counts a second (computed). Use the counter inside an ESP32, STM32
  or Teensy, not a program that is called for each edge.
- **In ROS 2** the wheels' counts become odometry in [ros2_control](../../../skills/ros2-control/SKILL.md).

## Traps

- **5 V signals on a 3.3 V board.** The AMT102-V runs on 3.6 to 5.5 V and its high level is only 0.8 V below that [3]. The AEDT-9810 wants 5 V too. Put
  a level shifter between, or read them with a driver that is made for 5 V.
- **The SEN0038 pushes 5 V into its signal wire,** by its circuit diagram [8]. Put a level shifter or two resistors before an ESP32, a Pico or a Raspberry Pi.
- **No signal at all from the SEN0230?** Its outputs only pull down: each needs a resistor to plus [7]. Tie that resistor to 3.3 V, and a 3.3 V board can read it although the encoder runs on 5 V (our conclusion, not tried).
- **Nothing between 3.3 and 5 V.** The AS5047P and the AS5600 chip take 3.0 to 3.6 V or 4.5 to 5.5 V, by two ways of wiring [1][4].
  Adafruit's AS5600 board has a regulator and does not care.
- **All AS5600 have the same address,** 0x36 [5]. Two on one I2C bus need a multiplexer, or read their analog output.
- **Old notes say ams.** The AS5047P and AS5600 now belong to Infineon, which says that their qualifications stay as they were [1].
- **A slipping wheel still counts.** Join the wheels with an [IMU](imu.md) before you trust the heading.

## Alternatives

- **A motor with its encoder inside:** less to align. See [Choose a joint motor](../../guides/choose-a-joint-motor.md).
- **No encoder at all:** a stepper that never loses a step, with an end switch, is enough for a slow lift.

## Sources

1. [Infineon (once ams OSRAM): AS5047P data sheet](https://www.infineon.com/row/public/documents/24/49/infineon-as5047p-datasheet-en.pdf), accessed 2026-12-24
2. [Adafruit: AS5600 board](https://www.adafruit.com/product/6357), accessed 2026-12-24
3. [Same Sky: AMT10 data sheet, at AutomationDirect](https://cdn.automationdirect.com/static/manuals/surestepmanual/amt10datasheet.pdf), accessed 2026-12-24
4. [Infineon (once ams OSRAM): AS5600 data sheet](https://www.infineon.com/row/public/documents/24/49/infineon-as5600-datasheet-en.pdf), accessed 2026-12-24
5. [Adafruit: AS5600 guide, pins and address](https://learn.adafruit.com/adafruit-as5600-magnetic-angle-sensor/pinouts), accessed 2026-12-24
6. [DFRobot wiki: encoders for TT motors](https://wiki.dfrobot.com/sen0038), accessed 2026-12-29
7. [DFRobot wiki: shaft encoder with 400 lines](https://wiki.dfrobot.com/sen0230), accessed 2026-12-29
8. [DFRobot: circuit diagram of the SEN0038](https://dfimg.dfrobot.com/wiki/17471/SEN0038_encoder-kit_schematics_1.0.pdf), accessed 2026-12-29
