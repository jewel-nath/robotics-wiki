---
type: part
name: Voltage converters
summary: "Boards that make a steady 5 V, 12 V or 19 V from a robot's battery: when stepping down is enough and when it must step up too, which one feeds a Raspberry Pi 5, a Jetson or a mini PC, and why the amps in the name are not the amps you get."
tags: [power-design, raspberry-pi, jetson]
keywords: [voltage-converter, dc-dc, buck, boost, buck-boost, step-down, step-up, regulator, bec, ubec, 5v, 12v, 19v, pololu, d36v50f5, d36v50f12, d42v110f5, s13v30f5, u3v70a, mini-box, dcdc-usb, powerstream, ups-hat, raspberry-pi-5, nuc, dropout, 3.3v, ldo, tps63802, tps63020, ap2112k, brownout, esp32, drone, dfr1202, dfr0831, dfr1015, dfr0946, dfrobot]
kind: converter
alternatives: [battery]
evidence: researched
last_verified: 2026-12-28
---

# Voltage converters

The battery's voltage falls while the robot works. A converter holds one voltage for one kind of load. Take one for the computer and another
for the servos, as the [guide](../../guides/size-the-power-and-the-emergency-stop.md#6-one-converter-for-each-kind-of-load) explains.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Supply (V) | Charges with (mA) | Output (V) | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D36V50F5 (4091) | Pololu | 5.5-50 | — | 5 | 5.5 | — | — | 25.4 × 25.4 × 9.5 | — | [$44.95](https://www.pololu.com/product/4091), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4091) | 3.5 to 8 A, by the input voltage. Pololu rations its stock and takes back orders |
| D42V110F5 (5671) | Pololu | 5-60 | — | 5 | 11 | — | — | 31.8 × 43.2 × 9 | — | [$69.95](https://www.pololu.com/product/5671), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/5671) | 8 to 15 A, by the input voltage. Pololu rations its stock and takes back orders |
| RSD-60G-12 | MEAN WELL | 9-36 | — | 12 | 5 | — | 290 | 128 × 60 × 25 | screw terminal | [$43.70](https://www.digikey.com/short/jnnh51), 2026-12-28 | [2026-12-28](https://www.meanwell.com/Upload/PDF/RSD-60/RSD-60-SPEC.PDF) | Holds the current at its limit when it is asked for more. Too much voltage at its output switches it off until the supply is taken away |
| Buck-boost converter 8-36 V to 12 V, 6 A (COM-18732) | SparkFun | 8-36 | — | 12 | 6 | — | 290 | 74 × 74 × 32 | — | [$24.95](https://www.sparkfun.com/buck-boost-dc-dc-converter-8-36v-to-12v-6a.html), 2026-12-28 | [2026-12-28](https://www.sparkfun.com/buck-boost-dc-dc-converter-8-36v-to-12v-6a.html) | Made by Wengao as WG8-36S1206: short circuit, overload and heat protection, watertight. SparkFun says 85 % of the power arrives, the maker 94 % |
| S13V30F5 (4082) | Pololu | 2.8-22 | — | 5 | 3 | — | — | 22.9 × 22.9 × 9.7 | — | [$17.95](https://www.pololu.com/product/4082), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4082) | 2 to 4 A, by the input voltage. Pololu rations its stock and takes back orders |
| UBEC 5V 3A (1385) | Adafruit | 6-16 | — | 5 | 3 | 5 | — | — | — | [$9.95](https://www.adafruit.com/product/1385), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/1385) | In the shop's own test it fell to 4.7 V at 3 A from 9 V |
| DC-DC power module 25W (DFR0205) | DFRobot | 3.6-25 | — | 3.3-25 | 5 | — | — | 51.4 × 46.5 × 22 | screw terminal | [$8.50](https://www.dfrobot.com/product-752.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-752.html) | 5 A at 5 V. It only steps down |
| UPS HAT (E) | Waveshare | — | — | 5 | 6 | — | — | 56 × 88 | USB C, USB, I2C | [$32.99](https://www.waveshare.com/ups-hat-e.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/ups-hat-e.htm) | The cells are not in the box. Tells the Pi over I2C how full they are |
| UBEC 10A-Car (2-6S) | Hobbywing | — | — | 6-8.4 | 10 | 15 | 34 | — | — | [$24.99](https://www.hobbywingdirect.com/products/ubec-10a), 2026-12-24 | [2026-12-24](https://www.hobbywingdirect.com/products/ubec-10a) | Gives 6.0, 7.4 or 8.4 V and never 5 V, so it is not for a Pi |
| D24V22F12 (2855) | Pololu | up to 36 | — | 12 | 2.2 | — | — | 17.8 × 17.8 × 8 | — | [$27.95](https://www.pololu.com/product/2855), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/2855) | Its input must stay above 12 V by a margin that grows with the load. Pololu rations its stock and takes back orders |
| D36V50F12 (4095) | Pololu | 13.3-50 | — | 12 | 4.5 | — | — | 25.4 × 25.4 × 9.5 | — | [$44.95](https://www.pololu.com/product/4095), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4095) | 2.3 to 6.5 A, by the input voltage. ToddlerBot uses two. Pololu rations its stock and takes back orders |
| DCDC-USB | Mini-Box | 6-34 | — | 5-24 | 10 | — | — | — | USB | [$69](https://www.mini-box.com/DCDC-USB), 2026-12-24 | [2026-12-24](https://www.mini-box.com/DCDC-USB) | 100 W at most, so about 5 A at 19 V (computed). Set by jumpers, or over USB in steps of 0.25 V; 19 V needs USB |
| DCDC-USB-200 | Mini-Box | 6-34 | — | 5-24 | 15 | — | — | 160 × 45 × 23 | USB | [$89](https://www.mini-box.com/DCDC-USB-200), 2026-12-24 | [2026-12-24](https://www.mini-box.com/DCDC-USB-200) | 160 W at most, so about 8 A at 19 V (computed). Set like the DCDC-USB |
| PST-DC/2419-5 | PowerStream | 18-30 | — | 19 | 5 | — | 1,500 | 300 × 88 × 42 | — | [$159.25](https://www.powerstream.com/dc24-19.htm), 2026-12-24 | [2026-12-24](https://www.powerstream.com/dc24-19.htm) | Cuts off when the input is too low or too high |
| U3V70A (2890) | Pololu | 2.9-20 | — | 4.5-20 | — | — | 3.9 | 40.6 × 15.2 × 5.5 | — | [$29.95](https://www.pololu.com/product/2890), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/2890) | It only steps up: the input must stay below the output. It takes 6 to 7 A from the pack for long, and the output has less. Pololu rations its stock and takes back orders |
| UPS HAT for Raspberry Pi 5, four 18650 cells (FIT0992) | DFRobot | 6-18 | 2300-3200 | 5 | 5 | — | — | 97.4 × 85 | barrel plug, USB, I2C | [$53](https://www.dfrobot.com/product-2840.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/fit0992) | The cells are not in the box. No cells with a protection board in them. It charges up to 3 A to 4.23 V a cell: fill all four places, for one cell that is too much. Never plug a supply into the Pi's own USB-C as well. Larger than the Pi |
| Buck converter 5 V, 16 A (DFR1202) | DFRobot | 6-24 | — | 5 | 16 | — | — | 30 × 26 × 8 | — | [$14.90](https://www.dfrobot.com/product-2907.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2907.html) | Up to 5 cells: a full pack of 6 is above its limit. 16 A only soldered onto a large copper field that takes the heat away. The maker gives no limit for use without one |
| Buck converter 5 V, 4 A, with six outputs (DFR0831) | DFRobot | 7-24 | — | 5 | 4 | — | — | 43.5 × 20.3 × 5.5 | PWM | [$4.90](https://www.dfrobot.com/product-2240.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0831) | 5 A only when it is cooled. Up to 5 cells. Within 0.1 V |
| Buck converter for 3.3, 5, 9 or 12 V (DFR1015) | DFRobot | 7.5-30 | — | 3.3-12 | 3 | — | — | 27 × 20 | — | [$5.30](https://www.dfrobot.com/product-2599.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2599.html) | Set to 5 V. One voltage at a time, 2.5 A at 9 V, up to 5 A at 5 V when it is cooled. The maker advises to stay under 24 V. Its lamp goes out when it has switched off |
| Buck-boost converter 1 to 33 V, 5 A (DFR0946) | DFRobot | 6-35 | — | 1-33 | 5 | — | — | 70 × 39 × 32 | screw terminal | [$8.90](https://www.dfrobot.com/product-2539.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2539.html) | At most 7 A in and 5 A out, both with a margin, says the maker. From 12 V that is about 75 W out (computed with 90 %). It names no protection. Measure the output before you connect a computer |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| D36V50F5 (4091); D36V50F12 (4095) | [STEP](https://www.pololu.com/file/0J1733/d36v50fx-step-down-voltage-regulator.step) | 25.4 × 25.4 × 1.58 | 3 × Ø2.18, at (2.16, 2.16), (23.24, 2.16), (23.24, 23.24) | 6.1 above, 1.8 below | — |
| D42V110F5 (5671) | [STEP](https://www.pololu.com/file/0J2219/d42v110fx-step-down-voltage-regulator.step) | 43.18 × 31.75 × 1.58 | 4 × Ø2.18, 38.86 × 25.4 apart, the first at (2.16, 4.19) | 6.1 above, 1.8 below | The height is that of the versions up to 12 V in the maker's drawing. The file draws the taller ones, 8 mm. Four more holes of this size at the lower edge are for the power wires |
| S13V30F5 (4082) | [STEP](https://www.pololu.com/file/0J1808/5v-step-up-step-down-voltage-regulator-s13v30f5.step) | 22.86 × 22.86 × 1.58 | 2 × Ø2.18, at (2.16, 2.16), (20.7, 2.16) | 8 above, 0 below | — |
| UPS HAT (E) | [STEP](https://files.waveshare.com/wiki/UPS-HAT-E/UPS_HAT_E_3D.zip) | 88 × 56 × 1.8 | 4 × Ø3, 81 × 49 apart, the first at (3.5, 3.5) | 57.6 above, 1.25 below | 5.71 past the upper edge. The height is with its four cells, which stand between two boards |
| D24V22F12 (2855) | [STEP](https://www.pololu.com/file/0J1413/d24v22fx-step-down-voltage-regulator.step) | 17.78 × 17.78 × 1.02 | 2 × Ø2.18, at (2.29, 15.49), (15.49, 2.29) | 6.1 above, 1.1 below | — |
| DCDC-USB | [STEP](https://resources.mini-box.com/online/PWR-DCDC-USB/PWR-DCDC-USB-mechanical-drawings.zip) | — | — | — | — |
| DCDC-USB-200 | [STEP](https://resources.mini-box.com/online/PWR-DCDC-USB-200/PWR-DCDC-USB-200-mechanical-drawings.zip) | — | — | — | — |
| U3V70A (2890) | [STEP](https://www.pololu.com/file/0J1561/step-up-voltage-regulator-u3v70x.step) | 40.64 × 15.24 × 1.58 | 2 × Ø2.18, at (2.16, 13.08), (38.48, 2.16) | 3.91 above, 0.01 below | Four more holes of this size are for the power wires |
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
| **A row of servos or lights on 5 V,** more than 10 A | 3 to 5 cells | DFR1202, up to 16 A. A bare board to solder onto a copper field, or it gets too hot |
| Six small servos on 5 V | 3 to 5 cells | DFR0831, 4 A, with a row of pins for their plugs |
| Raspberry Pi 5 that must not go off | its own four cells | UPS HAT (E): it charges, feeds and reports the charge. DFRobot's board for four 18650 cells does the same on 6 to 18 V, but costs more and is larger than the Pi |
| Pi Zero, ESP32, a few micro servos | 2 or 3 cells | S13V30F5; Adafruit's UBEC for less |
| Dynamixel or Feetech servos on 12 V | 5 to 10 cells; 4 only until they fall to 13.3 V | D36V50F12, one for each arm: [ToddlerBot](../../robots/toddlerbot.md) has two |
| Strong hobby servos on 6 to 8.4 V | 2 to 6 cells | Hobbywing's UBEC |
| LattePanda IOTA on 12 V, 24 W | 4 LiFePO4 cells | [none](../computers/lattepanda.md#which-battery). From 3 lithium-ion cells DCDC-USB, set to 12 V |
| **Mini PC on 19 V, 65 W** | any pack of 2 to 8 cells | DCDC-USB, set to 19 V |
| The same for a try-out on the bench, up to about 50 W | 3 to 7 cells | DFR0946: an eighth of the price, and no word of any protection. Not under a computer that you need |
| **Mini PC on 19 V, 90 to 120 W** | the same | DCDC-USB-200 |
| **The same from 8 LiFePO4 cells** | 22 to 29 V, always above 19 V | the closed PowerStream box, up to 5 A |
| Jetson Orin Nano developer kit | 3 cells and more | the same as for 19 V. Its plug takes 9 to 20 V [2], so a steady 12 V does it too. A 3-cell pack without a converter is at that lower limit when it is empty. **Never a 24 V pack directly** |
| Jetson in a robot box | 7 to 12 cells, or 8 LiFePO4 cells | no converter: Seeed's Robotics J401 board takes 19 to 54 V [3]. A 6-cell pack falls below 19 V before it is empty. [Other boxes and their packs](../computers/seeed-recomputer.md#which-battery) |

## 3.3 V from one cell, beside motors

The hardest small case: an ESP32 and four motors on one lithium cell, as on a [small drone](../../guides/choose-parts-for-a-small-indoor-drone.md).

- **What the chip asks:** an ESP32-S3 peaks at 340 mA when it sends in the oldest Wi-Fi mode, its supply must give 0.5 A, and it wants 3.0 to 3.6 V [10].
- **Below 3.0 V nothing warns you.** ESP-IDF resets the chip at 2.44 V by default [11]; in between it runs outside its limits. The level can be raised to 3.3 V.
- **A linear regulator has nothing left to regulate.** Motors that pull the cell to 3.0 V leave less than that behind an AP2112K, which loses 0.25 V at 0.6 A [12].
- **A buck-boost holds 3.3 V down to an empty cell:** a TPS63802 gives 2 A from 2.3 V up [13]; SparrowFlight flies with a TPS63020 [14].
- **Capacitors bridge microseconds, not the sag.** To feed 0.7 A for one millisecond with a drop of 0.3 V takes 2,300 µF (computed).
- **Builders report** resets from a silicon diode in the supply [15] and from a regulator of 500 mA [16].
- **Do not cure it by switching the low-voltage reset off.** That hides the fault, and the chip goes on with a voltage at which nothing is promised.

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
- **DFRobot's cheap ones end at 24 V** [17][18]. A full pack of 6 cells has 25.2 V. The DFR1015 takes 30 V, and its maker advises to stay under 24 [19].
- **Know the upper limit.** The DCDC-USB takes 34 V [8]. Eight Li-ion cells have 33.6 V when full, and a braking motor lifts that: too tight. Eight
  LiFePO4 cells leave room.
- **Servos push back.** An arm that is moved from outside, or stopped, lifts its 12 V. Closed converters such as Mean Well's switch off above about 14 to 16 V and stay off until their supply is taken away [9]: then the arm is dead in the middle
  of a task. Ask how a converter behaves, or put a shunt regulator beside the servos.
- **Five lithium cells are too many for an Orin Nano kit:** 21 V when full, and its plug ends at 20 V [2].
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
9. [Mean Well: RSD-60 series, data sheet, overload and over-voltage](https://www.meanwell.com/Upload/PDF/RSD-60/RSD-60-SPEC.PDF), accessed 2026-12-28
10. [ESP32-S3 Series Datasheet v2.2, table 5-7](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf), accessed 2026-12-28
11. [ESP-IDF v5.4: brown-out levels of the ESP32-S3](https://github.com/espressif/esp-idf/blob/v5.4/components/esp_system/port/soc/esp32s3/Kconfig.system), accessed 2026-12-28
12. [Diodes: AP2112 data sheet](https://www.diodes.com/assets/Datasheets/AP2112.pdf), accessed 2026-12-28
13. [Texas Instruments: TPS63802 data sheet](https://www.ti.com/lit/ds/symlink/tps63802.pdf), accessed 2026-12-28
14. [SparrowFlight: flight controller with a TPS63020](https://github.com/lileetung/SparrowFlight/tree/cf2ccd0670f4630827e3ad017ca45280a8501a91/hardware/flight-controller), accessed 2026-12-28
15. [ESP-Drone issue 85: resets when the motors start](https://github.com/espressif/esp-drone/issues/85), accessed 2026-12-28
16. [CircuitDigest: LiteWing, with its readers' comments](https://circuitdigest.com/wiki/litewing/), accessed 2026-12-28
17. [DFRobot: 5 V, 16 A converter](https://www.dfrobot.com/product-2907.html), accessed 2026-12-29
18. [DFRobot wiki: 5 V, 4 A converter](https://wiki.dfrobot.com/dfr0831), accessed 2026-12-29
19. [DFRobot: converter for four voltages](https://www.dfrobot.com/product-2599.html), accessed 2026-12-29
