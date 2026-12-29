---
type: part
name: SimpleFOCmini and a small brushless motor
summary: "The cheapest way to learn smooth brushless control: a thumb-sized driver for motors up to 2.5 A on 8 to 30 V, run by the open SimpleFOC library on an Arduino or ESP32, with a small motor that has its encoder on; for camera mounts, knobs and light wheels, not for arms."
tags: [arduino, esp32]
keywords: [simplefoc, simplefocmini, foc, brushless, bldc, gimbal-motor, drv8313, drv8316, as5600, dfrobot, dri0058, fit1034, 2804, fit1036, 4015, hollow-shaft]
kind: bldc-driver
alternatives: [odrive, mjbots-moteus]
evidence: researched
last_verified: 2026-12-24
---

# SimpleFOCmini and a small brushless motor

FOC (field-oriented control) turns a brushless motor smoothly at any speed, also very slowly. The [ODrive](odrive.md) does it for strong motors
with its own processor. This board only switches the current: your microcontroller does the thinking, with the
[SimpleFOC](https://docs.simplefoc.com/) library.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**BLDC motor driver**

| Model | Supply (V) | Channels | Peak current (A) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| SimpleFOCmini (DRI0058) | 8-30 | 1 | 2.5 | 26 × 21.5 | PWM | [$5.90](https://www.dfrobot.com/product-3013.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-3013.html) | The control runs on your microcontroller |

**BLDC motor**

| Model | Supply (V) | Rated current (A) | Peak current (A) | Speed constant (rpm/V) | Counts a turn | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 2804 brushless motor with AS5600 encoder (FIT1034) | 7.4-16 | 0.4 | 1 | 220 | 4,096 | Ø34.5 × 19.5 | I2C, PWM, analog | [$18.90](https://www.dfrobot.com/product-3005.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-3005.html) | About 0.03 N·m; the page does not say whether for a moment or all day |
| 4015 brushless motor with AS5600 encoder (FIT1036) | 12-36 | 1.4 | 4 | 61 | 4,096 | Ø45 × 26 | I2C, PWM, analog | [$29.90](https://www.dfrobot.com/product-3006.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-3006.html) | Current at 24 V; 0.65 A at 12 V. The shop gives 0.35 N·m rated and 0.3 N·m at most, which cannot both be true. From 61 rpm/V and 1.4 A follow about 0.2 N·m (computed). The encoder runs on 3.3 V |
<!-- models:end -->

## Which one

- **Driver:** the design is open and there are two versions. DFRobot's page gives 2.5 A and 8 to 30 V [1], which fits version 1 with the DRV8313
  chip. Version 2.3 has the DRV8316, up to 8 A, and measures the motor's current [2]. Ask the seller which one you get.
- **A stronger motor on the same board:** the 4015, FIT1036, with a hole for cables through its middle. At 12 V it takes 0.65 A, at 24 V 1.4 A [5]. Set the limit under the 2.5 A of the driver: the shop gives 4.8 Ω for the winding and 7.2 Ω for the phase, so 24 V could push 3.3 A or more through it (computed).
- **Motor:** one with a high resistance, sold for camera gimbals. The 2804 above has 5.1 Ω between two wires and a magnetic encoder on its
  back [3]. So at 12 V no more than 2.4 A can flow (computed), which the driver bears. A drone motor has far less resistance and asks for more.

## Using it

- **Wiring:** three PWM pins and one enable pin to the driver [2], and I2C to the AS5600 encoder [3]. Join the grounds.
- **In the code** SimpleFOC wants the number of pole pairs, 7 for the 2804 [3]. Its resistance and its 220 rpm/V help the control [4].
- **The library is free and kept up:** [SimpleFOC](https://github.com/simplefoc/Arduino-FOC) 2.4.0 of 2026-02-19, under MIT, for Arduino, ESP32, STM32, Teensy and RP2040. A program for one motor with an AS5600 was compiled here on 2026-12-25, not run on a motor: it fills
  71 % of an Arduino Uno's flash and 53 % of its memory, so an ESP32 leaves more room for your own code.
- **Set a voltage limit first,** a volt or two, and raise it while you feel how warm the motor gets (the wiki's own advice).

## Traps

- **Version 1 cannot measure current** [2]. So its "torque" is a voltage: a good feel, not a known force.
- **The motor is weak.** DFRobot gives it about 0.03 N·m [3], a hundredth of an [STS3215's](../motors/feetech-sts3215.md) stall torque. Without
  gears it moves a camera or a knob, not an arm.
- **The encoder runs on 3.3 V** [3]. Do not feed it from the 5 V pin of an Arduino Uno.
- **I2C is slow for a fast motor.** Several motors on one microcontroller need encoders on SPI.

## Alternatives

- [ODrive](odrive.md): for motors of tens of amps, with the control on the board.
- [Waveshare's DDSM wheels](../motors/waveshare-ddsm115.md): brushless motor, driver and encoder ready in one wheel.
- [Damiao DM-J](../motors/damiao-dm-j.md): the same idea finished as a joint, with gears.

## Sources

1. [DFRobot: SimpleFOCmini](https://www.dfrobot.com/product-3013.html), accessed 2026-12-24
2. [SimpleFOC docs: SimpleFOCMini, both versions compared](https://docs.simplefoc.com/simplefocmini), accessed 2026-12-24
3. [DFRobot: 2804 brushless motor with AS5600](https://www.dfrobot.com/product-3005.html), accessed 2026-12-24
4. [SimpleFOC docs: BLDC motor in code](https://docs.simplefoc.com/bldcmotor), accessed 2026-12-24
5. [DFRobot: 4015 brushless motor with AS5600](https://www.dfrobot.com/product-3006.html), accessed 2026-12-29
