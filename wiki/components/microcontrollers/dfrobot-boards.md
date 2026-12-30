---
type: part
name: "DFRobot boards: FireBeetle, Beetle, Romeo"
summary: "DFRobot's own small boards: FireBeetle 2 with every newer ESP32 and a charger, the coin-sized Beetles, the Romeo boards with motor drivers and the Edge101 with CAN and RS485 in a metal box - which one to take, which cell each may charge, and why four motors, a camera and a screen do not fit together."
tags: [esp32, arduino, micro-ros, can-bus, low-cost]
keywords: [dfrobot, firebeetle, firebeetle-2, beetle, romeo, romeo-esp32-s3, romeo-mini, edge101, esp32-e, esp32-s3, esp32-c3, esp32-c5, esp32-c6, esp32-p4, rp2040, rp2350, samd21, gc2145, gdi, gravity, lithium-cell, charger, deep-sleep, solar, motor-driver, dfr0654, dfr0975, dfr1075, dfr1117, dfr1222, dfr1172, dfr0994, dfr1063, dfr0886, dfr0225, mind-plus]
kind: [board, robot-controller, board-with-screen]
alternatives: [seeed-xiao, espressif-esp32-s3, raspberry-pi-rp2040, waveshare-esp32-s3-touch-lcd-1-54]
evidence: researched
last_verified: 2026-12-29
---

# DFRobot boards: FireBeetle, Beetle, Romeo

Small boards with an ESP32 or another chip, most of them with a plug and a charger for one lithium cell. They suit a small robot, a remote control or a sensor node, and lessons with DFRobot's Gravity sensors.
The lesson boards with a large screen are on [their own page](dfrobot-unihiker.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Microcontroller board**

| Model | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Pins | Logic (V) | Supply (V) | Charges with (mA) | Asleep (µA) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FireBeetle 2 ESP32-E, 4 MB (DFR0654) | 2 | 240 | 520 | 4,096 | — | 18 | 3.3 | 5 | — | — | 23 | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth | [$8.90](https://www.dfrobot.com/product-2195.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0654) | With pin rows soldered on it is the DFR0654-F, a dollar dearer. It takes 500 µA all the time until you cut a bridge on it. Its page then says 2 mA asleep, that of its sister with 16 MB 13 µA |
| FireBeetle 2 ESP32-E, 16 MB (DFR1139) | 2 | 240 | 520 | 16,384 | 2 | 17 | 3.3 | 5 | — | 13 | 23.4 | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth | [$12.90](https://www.dfrobot.com/product-2837.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1139) | 13 µA asleep only after you cut a bridge on it; the colour light then works only on USB |
| FireBeetle 2 ESP32-UE, 16 MB (DFR1140) | 2 | 240 | 520 | 16,384 | 2 | 17 | 3.3 | 5 | — | 13 | 23.4 | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth | [$12.90](https://www.dfrobot.com/product-2841.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1140) | No antenna on the board. 13 µA asleep only after you cut a bridge on it |
| FireBeetle 2 ESP32-S3, 16 MB, with camera (DFR0975) | 2 | 240 | 512 | 16,384 | 8 | 26 | 3.3 | 5 | 1,000 | — | — | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, dvp | [$19.90](https://www.dfrobot.com/product-2676.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0975) | Charges with 1 A: only for a cell of 1,000 mAh or more. Camera GC2145, 2 megapixels, 80° wide. Since version 1.2, which is sold now, the camera has supplies of its own; before it a program had to switch on a power chip first |
| FireBeetle 2 ESP32-S3-U, 16 MB, with camera (DFR0975-U) | 2 | 240 | 512 | 16,384 | 8 | 26 | 3.3 | 5 | 1,000 | — | — | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, dvp | [$20.90](https://www.dfrobot.com/product-2677.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0975) | Out of stock on 2026-12-29. Camera and antenna are in the box |
| FireBeetle 2 ESP32-S3, 4 MB (DFR1145) | 2 | 240 | 512 | 4,096 | — | 26 | 3.3 | 5 | — | — | 23.4 | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth | [$9.90](https://www.dfrobot.com/product-2836.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1145) | No PSRAM and no plug for a camera. 5 V on its pin VCC runs it but does not charge the cell |
| FireBeetle 2 ESP32-C6 (DFR1075) | 1 | 160 | 512 | 4,096 | — | 19 | 3.3 | 5 | 500 | 36 | — | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, thread, zigbee | [$6.90](https://www.dfrobot.com/product-2771.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1075) | Only 14 left on 2026-12-29. 36 µA is that of version 1.2, the first had 16. Its pin VCC takes a 5 V solar panel. Reads the voltage of its cell |
| FireBeetle 2 ESP32-C5, 4 MB (DFR1222) | 1 | 240 | 384 | 4,096 | — | 18 | 3.3 | 5 | 500 | 21 | — | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, thread, zigbee | [$7.90](https://www.dfrobot.com/product-2976.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1222) | With a board of sensor plugs $9.90. Takes a solar panel of 4.5 to 6 V. A second 3.3 V pin is off until the program switches it on. micro-ROS does not name this chip |
| FireBeetle 2 ESP32-C5-U, 4 MB (DFR1287) | 1 | 240 | 384 | 4,096 | — | 18 | 3.3 | 5 | 500 | 21 | — | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, thread, zigbee | [$8.40](https://www.dfrobot.com/product-3144.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1287) | The antenna in the box is for 2.4 GHz only, so for 5 GHz buy another |
| FireBeetle 2 ESP32-C5, 16 MB (DFR1289) | 1 | 240 | 384 | 16,384 | 8 | 17 | 3.3 | 5 | 500 | 23 | — | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, thread, zigbee | [$11.90](https://www.dfrobot.com/product-3184.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1289) | New in December 2026. With a board of sensor plugs $13.90 |
| FireBeetle 2 ESP32-C5-U, 16 MB (DFR1288) | 1 | 240 | 384 | 16,384 | 8 | 17 | 3.3 | 5 | 500 | 23 | — | 60 × 25.4 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, thread, zigbee | [$11.90](https://www.dfrobot.com/product-3183.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1288) | New in December 2026. The antenna in the box is for 2.4 GHz only, so for 5 GHz buy another |
| FireBeetle 2 ESP32-P4 (DFR1172) | 2 | 360 | 768 | 16,384 | 32 | 24 | 3.3 | 5 | — | — | — | 60 × 25.4 | UART, I2C, SPI, I2S, USB C, Wi-Fi, bluetooth, CSI, DSI, SDIO | [$18.50](https://www.dfrobot.com/product-2915.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1172) | No plug and no charger for a battery, and still 31.5 mA in its deepest sleep. The camera works from ESP-IDF and MicroPython, not from Arduino. Chip version 1.0. A second chip, an ESP32-C6, makes the Wi-Fi |
| FireBeetle 2 M0, SAMD21 (DFR0652) | 1 | 48 | 32 | 256 | — | 25 | 3.3 | 5 | — | — | — | 60 × 25.4 | UART, I2C, SPI, USB C | [$8.90](https://www.dfrobot.com/product-2095.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0652) | 16 MB of flash beside the chip. Charging and sleep: the shop says 300 mA and 30 µA, the maker's wiki 500 mA and 10 µA. An ESP32-C6 costs less and does more |
| Beetle ESP32-C3 (DFR0868) | 1 | 160 | 400 | 4,096 | — | 13 | 3.3 | 5 | 400 | — | — | 25 × 20.5 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth | [$7.90](https://www.dfrobot.com/product-2566.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0868) | A second small board with the holes spread out and a plug for a screen is in the bag. The C6 is cheaper and newer |
| Beetle ESP32-C6 (DFR1117) | 1 | 160 | 512 | 4,096 | — | 13 | 3.3 | 5 | 500 | 37 | — | 25 × 20.5 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, thread, zigbee | [$5.90](https://www.dfrobot.com/product-2778.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1117) | 37 µA is that of version 1.1, the first had 14. Charges with 0.5 A: only for a cell of 500 mAh or more |
| Beetle RP2040 (DFR0959) | 2 | 133 | 264 | 2,048 | — | 8 | 3.3 | 5 | — | — | — | 27 × 20 × 4.9 | UART, I2C, SPI, USB C | [$6.90](https://www.dfrobot.com/product-2615.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0959) | Only 8 pins and no charger |
| Beetle RP2350 (DFR1188) | 2 | 150 | 520 | 2,048 | — | 11 | 3.3 | 5 | 500 | — | — | 25 × 20.5 | UART, I2C, SPI, USB C | [$4.90](https://www.dfrobot.com/product-2913.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1188) | No radio. Reads the voltage of its cell. Half-holes on the edge, to solder it onto a board of your own |
| Edge101 (DFR0886) | 2 | 240 | 520 | 16,384 | — | 11 | 3.3 | 9-26 | — | — | 335 | 128 × 76 × 31 | CAN, RS485, ethernet, USB C, Wi-Fi, bluetooth, I2C, Gravity | [$57](https://www.dfrobot.com/product-2934.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0886) | Only 2 left on 2026-12-29. Takes a 24 V pack of 6 lithium cells, not one of 8 LiFePO4 cells, 29.2 V. The transceivers for both buses are on it, with 120 Ω for each. Classic CAN up to 1 Mbit/s, no CAN FD. The mass is that with the box |
| Edge101 with 4G (DFR1283) | 2 | 240 | 520 | 16,384 | — | 11 | 3.3 | 9-26 | — | — | 335 | 128 × 76 × 31 | CAN, RS485, ethernet, USB C, Wi-Fi, bluetooth, I2C, Gravity | [$67](https://www.dfrobot.com/product-3152.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-3152.html) | Out of stock on 2026-12-29. LTE Cat 1, up to 10 Mbit/s down and 5 up. No GPS |

**Board with a screen**

| Model | Screen (in) | Pixels | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Logic (V) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ESP32-S3 round touch display, 1.85 in, in a metal case (DFR1221) | 1.85 | 360 × 360 | 2 | 240 | 512 | 16,384 | 8 | 3.3 | 5 | 50 | Ø58 × 11 | USB C, Wi-Fi, bluetooth | [$32.90](https://www.dfrobot.com/product-2964.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1221) | Qi receiver, one microphone, a socket for headphones and no speaker. The maker names no battery. 520 KB of memory in the shop, 512 in the chip's data sheet |

**Robot controller**

| Model | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Pins | Logic (V) | Supply (V) | Channels | Rated current (A) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Romeo ESP32-S3 (DFR0994) | 2 | 240 | 512 | 16,384 | 8 | 27 | 3.3 | 5-24 | 4 | 2.5 | 90 × 75 | USB, USB C, Wi-Fi, bluetooth, UART, I2C, SPI, dvp, PWM | [$46.90](https://www.dfrobot.com/product-2743.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0994) | Motors 5 to 24 V, the board itself 7 to 24 V, joined by a jumper. No plugs for encoders and no IMU. The screen's plug uses the pins of motors 1 and 2. The size is read from its inches, 2.95 x 3.54 |
| Romeo Mini ESP32-C3 (DFR1063) | 1 | 160 | 400 | — | — | 9 | 3.3 | 5-12 | 2 | 1.7 | 47 × 38.5 | USB C, Wi-Fi, bluetooth, UART, I2C, analog, PWM, Gravity | [$19.90](https://www.dfrobot.com/product-2792.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1063) | Only 12 left on 2026-12-29. Three lithium cells are too much when full, 12.6 V. The serial plug shares two pins with the servos. What stands on the servo terminal stands on every digital plug too. The chip counts no wheel encoders in hardware |
| Romeo V2, ATmega32U4 (DFR0225) | — | — | — | — | — | — | 5 | 6-23 | 2 | 2 | 89 × 84 × 14 | USB, UART, I2C, analog, PWM, Gravity | [$26.90](https://www.dfrobot.com/product-844.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0225) | No radio, a socket for an XBee. Its 5 V give 2 A by the shop and 0.2 A by the maker's wiki, so feed servos from their own terminal. More than 5 V there also reaches the digital plugs for sensors |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| FireBeetle 2 ESP32-E, 16 MB (DFR1139) | [DXF](https://dfimg.dfrobot.com/wiki/20495/DFR1139_firebeetle-2-esp32-e-n16r2_cad_v1.0.zip) |
| FireBeetle 2 ESP32-S3, 16 MB, with camera (DFR0975) | [DXF](https://dfimg.dfrobot.com/wiki/20529/DFR0975_firebeetle-esp32-s3-ai-acceleration-board_cad_1.zip) |
| FireBeetle 2 ESP32-C5, 4 MB (DFR1222) | [DXF](https://dfimg.dfrobot.com/wiki/20190/DFR1222_firebeetle-2-esp32-c5_cad_V1.0.zip) |
| Beetle ESP32-C3 (DFR0868) | [DXF](https://dfimg.dfrobot.com/wiki/22768/DFR0868_beetle-esp32-c3_cad_V1.0.zip), two versions in the zip: V2.0 has a button on each side of the USB plug, V1.0 has none. Look which one you have |
| Romeo ESP32-S3 (DFR0994) | [DXF](https://dfimg.dfrobot.com/wiki/22811/DFR0994_romeo-esp32-s3_cad_V1.0.zip) |
<!-- models:end -->

**How to read the table.** "Charges with" and "Asleep" are empty where the maker says nothing. "CAN" means that the chip has a controller: only the Edge101 has a transceiver too, the others need
[one of these](../communication/can.md). A line below without a source number is the wiki's own advice, or follows from the figures.

## The names

| Name | It is |
|---|---|
| **FireBeetle 2** | 60 x 25.4 mm, with a charger, a plug for a cell and a flat plug "GDI" for DFRobot's own screens. The P4 has no charger |
| **FireBeetle** without the 2 | the first series, still sold, with other pins. Leave it for old projects |
| **Beetle** | as large as a coin, 25 x 20.5 mm |
| **Romeo** | with drivers for DC motors |
| -U, -UE | a plug for an antenna in place of one on the board |
| N4, N16R8 | 4 MB of flash; 16 MB of flash and 8 MB of PSRAM |

## Which one

| You build | Take | Why, and what to know |
|---|---|---|
| **A small robot that is a ROS 2 node over Wi-Fi** | **FireBeetle 2 ESP32-S3**, 4 MB | two cores, floating point, 26 pins. micro-ROS is tested on the ESP32, S3, C3, C6 and P4, [not on the C5](../../guides/choose-an-mcu-and-firmware-stack.md#which-esp32) |
| **A car with four motors that you drive by its picture** | **Romeo ESP32-S3** | camera, drivers and 5 V for servos on one board. It counts no wheels by itself: [below](#the-romeo-esp32-s3-has-too-few-pins) |
| The smallest two-wheeler | Romeo Mini ESP32-C3 | 1.7 A for each motor. One core, no floating point, no counter for encoders |
| **A two-wheeler with encoders, IMU and lidar** | none of them | a [General Driver](espressif-esp32.md#the-general-driver-for-robots) or a [XIAO Robot Board](seeed-xiao.md) has more on it for less money than the Romeo |
| Motors on CAN and an RS485 gripper, 24 V, no PC near | Edge101 | both transceivers are on it, insulated [9]. A classic ESP32, so no CAN FD |
| A sensor on a cell and the sun | FireBeetle 2 ESP32-C6 or C5 | a chip for solar panels is on it [3][4] |
| A remote control on a small cell | Beetle ESP32-C6 | the cheapest with radio and charger. [A XIAO ESP32-C6](seeed-xiao.md) draws less than half as much asleep |
| Many robots in one hall | FireBeetle 2 ESP32-C5 | the only chip here with Wi-Fi at 5 GHz |
| An eye on a cable-free robot | [AI Camera Module](../sensors/esp32-camera.md) | runs from 1 to 3 cells, infrared light on it |
| A face | the [boards with two microphones](waveshare-esp32-s3-touch-lcd-1-54.md) | cheaper than the round display here, and they talk without a separate loudspeaker |

**Against a XIAO:** a FireBeetle has twice the pins, a real plug for the cell and mounting holes. A [XIAO](seeed-xiao.md) is a quarter of its size, comes with more chips and draws less asleep.

**Leave out for a new robot:** the Romeo V2, Romeo BLE and Romeo BLE mini. Their 8-bit chips have no Wi-Fi and are too small for micro-ROS, and they cost more than the Romeo Mini. They are for lessons that exist already.

## Which cell

A lithium cell should have at least as many mAh as the charger gives mA.

| Board | Charger | Smallest cell |
|---|---|---|
| **FireBeetle 2 ESP32-S3, 16 MB** | **1 A** [1] | 1,000 mAh |
| FireBeetle 2 C5 and C6; Beetle C6 and RP2350 | 0.5 A [3][4][5] | 500 mAh |
| Beetle ESP32-C3 | 0.4 A [6] | 400 mAh |
| FireBeetle 2 M0 | 0.3 A by the shop, 0.5 A by the maker's wiki | 500 mAh, to be safe |
| FireBeetle 2 ESP32-E | about 0.6 A (computed from the circuit diagrams: chip TP4056X with 2 kΩ [14]) | 600 mAh |
| FireBeetle 2 ESP32-S3, 4 MB | no current is named, but it has the same charging chip as the board with 1 A [1][2] | 1,000 mAh, to be safe |
| FireBeetle 2 ESP32-P4, Beetle RP2040, Romeo, round display | no charger is named | |

- **Look at plus and minus of the plug before the first time.** Cells of other makers often have them the other way round, and the board does not survive it.
- **5 V on the pin `VCC` runs an S3 board but does not charge its cell** [1][2]. On the C6 the same pin, and on the C5 the one called `VIN`, takes a solar panel and does charge [3][4].
- **Asleep is not the chip's figure.** The ESP32-E takes 500 µA until you cut a thin bridge on it [7]. The C6 boards got worse with a new version: 16 to 36 µA for the FireBeetle, 14 to 37 µA for the Beetle [3][5].
- **The P4 never really sleeps:** 31.5 mA [8]. Do not run it from a small cell.

## The Romeo ESP32-S3 has too few pins

It drives four motors and feeds servos with 5 V, 2 A [10]. The maker names 2.5 A for a motor and not for how long, so plan with less. But everything shares the pins of one chip:

| You plug in | Pins it takes [10] | Consequence |
|---|---|---|
| four motors | 12, 13, 14, 21, 9, 10, 47, 11 | always, in the way that the jumpers stand |
| the camera | 14 pins | none is a motor's, so both work together |
| **a screen on the plug GDI** | 12, 13, 14 and 21 among others | **the pins of motors 1 and 2: screen or four motors** |
| four encoders | eight more | with motors and camera nine are left, and the start button, the memory card and the serial port hang on most of them (counted from the maker's list) |

- **So it is a car to steer by hand, not one that knows how far it drove.** For odometry leave the camera out, or take a board with a chip for the encoders.
- **Two supplies:** the motors 5 to 24 V, the board 7 to 24 V. The jumper JP1 joins them [10]. With one battery leave it on, with two take it off first.
- **A 24 V pack is above its limit:** 6 lithium-ion cells have 25.2 V when full (computed).
- **3 cells are above that of the Romeo Mini:** 12.6 V against 12 V.
- **On the Romeo Mini the terminal "Servo" feeds the plus of every digital plug** [15]: with more than 5 V there, take the sensors off those plugs first.

## The camera boards

- **All of DFRobot's boards with an ESP32-S3 and a camera carry the GC2145.** It makes no JPEG itself, so the chip must: [at most 13 pictures a second](../sensors/esp32-camera.md#which-sensor) at 640 x 480, with one core busy. The plug of the FireBeetle takes an OV2640 too [1], which makes JPEG by itself.
- **Above 1024 x 768 it needs a slower clock,** says Espressif, or the driver reports an overflow [11].
- **Stripes in the picture:** several owners of the FireBeetle 2 ESP32-S3 reported them from 2023 to 2025, with other cameras too, and found no full cure [12]. Since then version 1.2 has another supply for the camera [1]. We found nobody who says whether it cured them.
- **Old examples begin with the power chip AXP313A.** Only boards up to version 1.1 have it [1]. Read the version on the board before you copy a program.
- **The P4 takes the flat cameras of a Raspberry Pi,** from ESP-IDF, and by the maker's examples from MicroPython too, but not from Arduino [8]. It carries version 1.0 of the chip, with 360 MHz: newer ones run at 400.

## Traps

- **The number on the board is not the number of the pin.** DFRobot prints D0 to D13. In Arduino write `D2`, not `2`, on an ESP32 FireBeetle [13].
- **The shield for sensor plugs fits two of them.** The maker names only the ESP32-E and the M0 for the [IO shield](../communication/sensor-plug.md) [13], and sells the C5 with a shield of its own.
- **The second 3.3 V pin of the C5 is off** until the program sets pin 0 high [4]. A sensor there looks dead.
- **Edge101:** 9 to 26 V suits 6 lithium-ion cells, not 8 LiFePO4 cells with 29.2 V when full.
- **Few in the shop.** On 2026-12-29 the Romeo Mini, the FireBeetle C6 and the Edge101 were down to the last pieces, and the FireBeetle S3 with an antenna plug and the AI Camera Module were sold out. Ask before you plan a class with them.

## Alternatives

- [XIAO boards](seeed-xiao.md): smaller, more chips, and a robot board with drivers.
- [ESP32-S3](espressif-esp32-s3.md): Espressif's own board, with more pins and no charger.
- [Raspberry Pi Pico](raspberry-pi-rp2040.md): when no radio is needed.
- Compared in [Choose an MCU and firmware stack](../../guides/choose-an-mcu-and-firmware-stack.md) and [Make or buy a controller board](../../guides/make-or-buy-a-controller-board.md).

## Sources

1. [DFRobot wiki: FireBeetle 2 ESP32-S3, 16 MB](https://wiki.dfrobot.com/dfr0975), accessed 2026-12-29
2. [DFRobot wiki: FireBeetle 2 ESP32-S3, 4 MB](https://wiki.dfrobot.com/dfr1145), accessed 2026-12-29
3. [DFRobot wiki: FireBeetle 2 ESP32-C6](https://wiki.dfrobot.com/dfr1075), accessed 2026-12-29
4. [DFRobot wiki: FireBeetle 2 ESP32-C5](https://wiki.dfrobot.com/dfr1222), accessed 2026-12-29
5. [DFRobot wiki: Beetle ESP32-C6](https://wiki.dfrobot.com/dfr1117) and [Beetle RP2350](https://wiki.dfrobot.com/dfr1188), accessed 2026-12-29
6. [DFRobot wiki: Beetle ESP32-C3](https://wiki.dfrobot.com/dfr0868), accessed 2026-12-29
7. [DFRobot wiki: FireBeetle 2 ESP32-E](https://wiki.dfrobot.com/dfr0654), accessed 2026-12-29
8. [DFRobot: FireBeetle 2 ESP32-P4](https://www.dfrobot.com/product-2915.html) and [its wiki](https://wiki.dfrobot.com/dfr1172), accessed 2026-12-29
9. [DFRobot: Edge101](https://www.dfrobot.com/product-2934.html) and [its wiki](https://wiki.dfrobot.com/dfr0886), accessed 2026-12-29
10. [DFRobot wiki: Romeo ESP32-S3](https://wiki.dfrobot.com/dfr0994), accessed 2026-12-29
11. [Espressif: questions about cameras](https://docs.espressif.com/projects/esp-faq/en/latest/application-solution/camera-application.html), accessed 2026-12-29
12. [DFRobot forum: noisy image on the FireBeetle 2 ESP32-S3](https://www.dfrobot.com/forum/topic/321643) and [one owner's sum](https://www.dfrobot.com/forum/topic/333050), accessed 2026-12-29
13. [DFRobot wiki: IO shield for FireBeetle 2](https://wiki.dfrobot.com/dfr0762), accessed 2026-12-29
14. DFRobot: circuit diagrams of the FireBeetle 2 ESP32-E, [4 MB](https://dfimg.dfrobot.com/wiki/23249/DFR0654_firebeetle-2-esp32-e_schematics_v1.0.pdf) and [16 MB](https://dfimg.dfrobot.com/wiki/20495/DFR1139_firebeetle-2-esp32-e-n16r2_schematics_v1.0.pdf), accessed 2026-12-29
15. [DFRobot wiki: Romeo Mini](https://wiki.dfrobot.com/dfr1063), accessed 2026-12-29
