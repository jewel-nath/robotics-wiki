---
type: part
name: Voltage converters
summary: "Boards that make a steady 5 V, 12 V or 19 V from a robot's battery: when stepping down is enough and when it must step up too, which one feeds a Raspberry Pi 5, a Jetson or a mini PC, and why the amps in the name are not the amps you get."
tags: [power-design, raspberry-pi, jetson]
keywords: [voltage-converter, dc-dc, buck, boost, buck-boost, step-down, step-up, regulator, bec, ubec, 5v, 12v, 19v, pololu, d36v50f5, d36v50f12, d42v110f5, s13v30f5, u3v70a, mini-box, dcdc-usb, powerstream, ups-hat, raspberry-pi-5, nuc, dropout]
kind: converter
alternatives: [battery]
evidence: researched
last_verified: 2026-12-24
---

# Voltage converters

The battery's voltage falls while the robot works. A converter holds one voltage for one kind of load. Take one for the computer and another
for the servos, as the [guide](../../guides/size-the-power-and-the-emergency-stop.md#6-one-converter-for-each-kind-of-load) explains.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Supply (V) | Output (V) | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D36V50F5 (4091) | Pololu | 5.5-50 | 5 | 5.5 | — | — | 25.4 × 25.4 × 9.5 | — | [$44.95](https://www.pololu.com/product/4091), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4091) | 3.5 to 8 A, by the input voltage. Pololu rations its stock and takes back orders |
| D42V110F5 (5671) | Pololu | 5-60 | 5 | 11 | — | — | 31.8 × 43.2 × 9 | — | [$69.95](https://www.pololu.com/product/5671), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/5671) | 8 to 15 A, by the input voltage. Pololu rations its stock and takes back orders |
| S13V30F5 (4082) | Pololu | 2.8-22 | 5 | 3 | — | — | 22.9 × 22.9 × 9.7 | — | [$17.95](https://www.pololu.com/product/4082), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4082) | 2 to 4 A, by the input voltage. Pololu rations its stock and takes back orders |
| UBEC 5V 3A (1385) | Adafruit | 6-16 | 5 | 3 | 5 | — | — | — | [$9.95](https://www.adafruit.com/product/1385), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/1385) | In the shop's own test it fell to 4.7 V at 3 A from 9 V |
| DC-DC power module 25W (DFR0205) | DFRobot | 3.6-25 | 3.3-25 | 5 | — | — | 51.4 × 46.5 × 22 | screw terminal | [$8.50](https://www.dfrobot.com/product-752.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-752.html) | 5 A at 5 V. It only steps down |
| UPS HAT (E) | Waveshare | — | 5 | 6 | — | — | 56 × 88 | USB c, USB, I2C | [$32.99](https://www.waveshare.com/ups-hat-e.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/ups-hat-e.htm) | The cells are not in the box. Tells the Pi over I2C how full they are |
| UBEC 10A-Car (2-6S) | Hobbywing | — | 6-8.4 | 10 | 15 | 34 | — | — | [$24.99](https://www.hobbywingdirect.com/products/ubec-10a), 2026-12-24 | [2026-12-24](https://www.hobbywingdirect.com/products/ubec-10a) | Gives 6.0, 7.4 or 8.4 V and never 5 V, so it is not for a Pi |
| D24V22F12 (2855) | Pololu | up to 36 | 12 | 2.2 | — | — | 17.8 × 17.8 × 8 | — | [$27.95](https://www.pololu.com/product/2855), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/2855) | Its input must stay above 12 V by a margin that grows with the load. Pololu rations its stock and takes back orders |
| D36V50F12 (4095) | Pololu | 13.3-50 | 12 | 4.5 | — | — | 25.4 × 25.4 × 9.5 | — | [$44.95](https://www.pololu.com/product/4095), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4095) | 2.3 to 6.5 A, by the input voltage. ToddlerBot uses two. Pololu rations its stock and takes back orders |
| DCDC-USB | Mini-Box | 6-34 | 5-24 | 10 | — | — | — | USB | [$69](https://www.mini-box.com/DCDC-USB), 2026-12-24 | [2026-12-24](https://www.mini-box.com/DCDC-USB) | 100 W at most, so about 5 A at 19 V (computed). Set by jumpers, or over USB in steps of 0.25 V; 19 V needs USB |
| DCDC-USB-200 | Mini-Box | 6-34 | 5-24 | 15 | — | — | 160 × 45 × 23 | USB | [$89](https://www.mini-box.com/DCDC-USB-200), 2026-12-24 | [2026-12-24](https://www.mini-box.com/DCDC-USB-200) | 160 W at most, so about 8 A at 19 V (computed). Set like the DCDC-USB |
| PST-DC/2419-5 | PowerStream | 18-30 | 19 | 5 | — | 1,500 | 300 × 88 × 42 | — | [$159.25](https://www.powerstream.com/dc24-19.htm), 2026-12-24 | [2026-12-24](https://www.powerstream.com/dc24-19.htm) | Cuts off when the input is too low or too high |
| U3V70A (2890) | Pololu | 2.9-20 | 4.5-20 | — | — | 3.9 | 40.6 × 15.2 × 5.5 | — | [$29.95](https://www.pololu.com/product/2890), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/2890) | It only steps up: the input must stay below the output. It takes 6 to 7 A from the pack for long, and the output has less. Pololu rations its stock and takes back orders |
<!-- models:end -->

## Down, up, or both?

Compare the output with the battery **full and empty**, not with the number on its label.

| The battery | You need | Take |
|---|---|---|
| is always above the output | step-down (buck): cheap, small, cool | most of the list |
| is always below | step-up (boost) | U3V70A |
| crosses it on the way from full to empty | both (buck-boost) | S13V30F5 for 5 V, DCDC-USB for 12 and 19 V |

A step-down converter also needs a margin above its output, the dropout voltage. That is why the [JPL rover](../../robots/jpl-open-source-rover.md)
asks for a 4-cell pack: its 12 V converter does not work well from a 12 V battery [1].

## Which one

| You feed | From | Take |
|---|---|---|
| Raspberry Pi 5 | 2 to 10 cells | D36V50F5, or D42V110F5 with SSD, cameras and lidar on its USB |
| Raspberry Pi 5 that must not go off | its own four cells | UPS HAT (E): it charges, feeds and reports the charge |
| Pi Zero, ESP32, a few micro servos | 2 or 3 cells | S13V30F5; Adafruit's UBEC for less |
| Dynamixel or Feetech servos on 12 V | 5 to 10 cells; 4 only until they fall to 13.3 V | D36V50F12, one for each arm: [ToddlerBot](../../robots/toddlerbot.md) has two |
| Strong hobby servos on 6 to 8.4 V | 2 to 6 cells | Hobbywing's UBEC |
| **Mini PC on 19 V, 65 W** | any pack of 2 to 8 cells | DCDC-USB, set to 19 V |
| **Mini PC on 19 V, 90 to 120 W** | the same | DCDC-USB-200 |
| **The same from 8 LiFePO4 cells** | 22 to 29 V, always above 19 V | the closed PowerStream box, up to 5 A |
| Jetson Orin Nano developer kit | 3 cells and more | the same as for 19 V. Its plug takes 9 to 20 V [2], so a steady 12 V does it too. A 3-cell pack without a converter is at that lower limit when it is empty. **Never a 24 V pack directly** |
| Jetson in a robot box | 24 V pack | no converter: Seeed's Robotics J401 board takes 19 to 54 V [3] |

## Using it

Lines without a source number are the wiki's own advice.

- **Count watts, not amps.** 25 W for a Raspberry Pi 5 are 5 A at 5 V. From a 12 V pack the converter takes about 2.3 A for it (computed with
  90 %).
- **A Raspberry Pi 5 wants 5.1 V and 5 A** [4]. A board on its pins or a plain USB-C lead does not tell it that 5 A are there, and then its USB ports
  get only 0.6 A. The setting is on [its page](../computers/raspberry-pi.md).
- **Measure before you connect.** Set every adjustable converter with a meter and no load, then mark the screw with a drop of paint.
- **Short, thick wires on the output.** At 5 A half a metre of 20 AWG there and back costs about 0.17 V (computed), and a Pi feels that.
- **Fuse the input** at its branch: [Fuses](fuse.md).

## Traps

- **The amps in the name are a middle value.** Pololu's D36V50F5 gives 3.5 to 8 A, by the input voltage [5]. Heat sets the limit: leave air
  round it.
- **5 V under load is less than 5 V.** Adafruit measured its UBEC at 4.7 V with 3 A from 9 V [6]. Enough for a microcontroller, too little for a Pi.
- **A BEC for model cars may have no 5 V at all.** Hobbywing's gives 6.0, 7.4 or 8.4 V [7]: the lowest already breaks a Pi.
- **The PC runs until the pack is half empty.** A 6-cell Li-ion pack goes from 25.2 V to about 18 V and crosses 19 V. That needs both ways.
- **Know the upper limit.** The DCDC-USB takes 34 V [8]. Eight Li-ion cells have 33.6 V when full, and a braking motor lifts that: too tight. Eight
  LiFePO4 cells leave room.
- **Servos on the computer's converter** pull it down when they start. It is the most common reason for a Pi that resets.
- **Waiting:** Pololu rations these boards and takes back orders (2026-12-24). Look at the stock before you draw one into your own circuit board.

## Alternatives

- **A power station or power bank** with the right outlets: [Batteries](battery.md).
- **Take a computer that eats the battery's voltage,** such as the robot box above.
- **On a circuit board of your own** a converter chip replaces the module: [Make or buy a controller board](../../guides/make-or-buy-a-controller-board.md).

## Sources

1. [JPL Open Source Rover: parts list](https://github.com/nasa-jpl/open-source-rover/blob/master/parts_list/README.md), accessed 2026-12-24
2. [NVIDIA: Jetson Orin Nano Developer Kit Carrier Board Specification, SP-11324-001 v1.3](https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/orin_nano/docs/jetson_orin_nano_devkit_carrier_board_specification_sp.pdf), accessed 2026-12-24
3. [Seeed Studio: reComputer Robotics J401](https://wiki.seeedstudio.com/recomputer_jetson_robotics_j401_getting_started/), accessed 2026-12-24
4. [Raspberry Pi documentation: power supply](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html), accessed 2026-12-24
5. [Pololu: D36V50F5](https://www.pololu.com/product/4091), accessed 2026-12-24
6. [Adafruit: UBEC 5 V, 3 A, with its own measurements](https://www.adafruit.com/product/1385), accessed 2026-12-24
7. [Hobbywing: UBEC 10A](https://www.hobbywingdirect.com/products/ubec-10a), accessed 2026-12-24
8. [Mini-Box: DCDC-USB](https://www.mini-box.com/DCDC-USB), accessed 2026-12-24
