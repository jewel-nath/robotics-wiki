---
type: part
name: Classic ESP32
summary: "The first ESP32 with two cores, Wi-Fi and Bluetooth Classic, on the DevKitC and the common 30- and 38-pin boards: when it is still right beside the ESP32-S3 and the C3 and C6, which pins to leave alone, and why an old sketch may no longer build."
tags: [esp32, micro-ros, arduino, iot, low-cost]
keywords: [classic-esp32, esp32-wroom-32, esp32-wroom-32e, esp-wroom-32, esp32-wrover, devkitc, devkit-v1, doit, nodemcu-32s, 30-pin, 38-pin, feather, esp32-c3, esp32-c6, bluetooth-classic, ethernet, twai, strapping-pins, gpio12, adc2, cp2102, ch340, general-driver-for-robots, tb6612fng, ina219]
kind: [board, chip, robot-controller]
alternatives: [espressif-esp32-s3, raspberry-pi-rp2040, pjrc-teensy-4-1]
evidence: researched
last_verified: 2026-12-24
---

# Classic ESP32

The chip that many small wireless robots were built on, and that thousands of examples are written for. For a new robot take the
[ESP32-S3](espressif-esp32-s3.md), unless one of the reasons below is yours.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Microcontroller board**

| Model | Maker | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Logic (V) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ESP32-DevKitC-32E (DevKitC V4) | Espressif | 2 | 240 | 520 | 4,096 | — | 3.3 | 5 | — | 54.3 × 27.94 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$10](https://www.digikey.com/en/products/detail/espressif-systems/ESP32-DEVKITC-32E/12091810), 2026-12-24 | [2026-12-24](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) | Micro-USB. The length counts the antenna, which stands 6 mm over the edge. It can be fed 3.3 V instead |
| ESP32E 30-pin board (DEV-32E-30P) | Maker's Pet | — | — | — | — | — | 3.3 | 5 | 8.7 | 47.4 × 28 × 13 | USB, Wi-Fi, bluetooth | [$9](https://makerspet.com/product/esp32e-30-pin-development-board/), 2026-12-24 | [2026-12-24](https://makerspet.com/product/esp32e-30-pin-development-board/) | Takes the place of the DOIT ESP32 DevKit V1, which many sellers copy. Micro-USB |
| ESP32 Feather V2 (5400) | Adafruit | 2 | 240 | — | 8,192 | 2 | 3.3 | — | 6 | 52.3 × 22.8 × 7.2 | UART, I2C, SPI, USB, Wi-Fi, bluetooth | [$19.95](https://www.adafruit.com/product/5400), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/5400) | — |
| ESP32-C3-DevKitM-1 | Espressif | 1 | 160 | 400 | 4,096 | — | 3.3 | 5 | — | — | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$9.95](https://www.adafruit.com/product/5337), 2026-12-24 | [2026-12-24](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html) | Micro-USB. The figures of the chip are from its data sheet |
| ESP32-C6-DevKitC-1-N8 | Espressif | 1 | 160 | 512 | 8,192 | — | 3.3 | 5 | — | — | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$9.95](https://www.adafruit.com/product/5672), 2026-12-24 | [2026-12-24](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitc-1/user_guide.html) | USB-C. The figures of the chip are from its data sheet. Out of stock at this shop on 2026-12-24 |

**Microcontroller chip**

| Model | Maker | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | Pins | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ESP32 | Espressif | 2 | 240 | 520 | — | 34 | 3.3 | 3.0-3.6 | — | UART, I2C, SPI, CAN, ethernet, Wi-Fi, bluetooth | [$1.84](https://www.digikey.com/en/products/result?keywords=ESP32-D0WD-V3), 2026-12-25 | [2026-12-24](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) | The price is that of the ESP32-D0WD-V3. Six of the pins can only read. The first versions of the chip are not recommended for new designs |
| ESP32-WROOM-32E-N4 | Espressif | 2 | 240 | 520 | 4,096 | 26 | 3.3 | 3.0-3.6 | 18 × 25.5 × 3.1 | UART, I2C, SPI, CAN, ethernet, Wi-Fi, bluetooth, SDIO | [$4.99](https://www.digikey.com/en/products/detail/espressif-systems/ESP32-WROOM-32E-N4/11613125), 2026-12-24 | [2026-12-24](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf) | — |

**Robot controller**

| Model | Maker | Axes | Supply (V) | Rated current (A) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| General Driver for Robots | Waveshare | 9 | 7-13 | — | 65 × 65 | USB, UART, I2C, TTL bus, Wi-Fi, bluetooth | [$27.99](https://www.waveshare.com/general-driver-for-robots.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/general-driver-for-robots.htm) | Two motors with encoders, or four in two pairs without. A TB6612FNG drives them: plan with 1 A a motor |
| BDC-30P, driver board for a 30-pin ESP32 | Maker's Pet | — | 6-10 | 3 | — | UART, quadrature encoder | [$35](https://makerspet.com/product/driver-board-for-esp32-doit-devkit-v1-brushed-dc-motors-and-lidar/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/driver-board-for-esp32-doit-devkit-v1-brushed-dc-motors-and-lidar/) | The ESP32 is sold apart. It makes 12 V for the motors, 3 A for both, from 6 to 10 V. Swapped battery wires can destroy it. With a jumper opened it takes up to 21 V, and the motors get 24 V |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| ESP32-DevKitC-32E (DevKitC V4) | [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/esp32_devkitc.step), by sin1’s studio | 27.94 × 48.26 × 1.6 | none for screws | 3.1 above, 8.54 below | 0.94 past the lower edge, 6.04 past the upper edge. Seen from the side with the module. The pins reach 8.54 mm out below. The author estimated the heights and the length of the pins. The antenna stands out at the upper edge |
| ESP32-WROOM-32E-N4 | [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/esp32_wroom32e.step), by sin1’s studio | 18 × 25.5 × 0.8 | none for screws | 2.3 above, 0 below | A module to solder, not to screw down |
| ESP32 Feather V2 (5400) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/5400%20ESP32%20Feather%20V2/5400%20ESP32%20Feather%20V2.step), licence MIT | 50.8 × 22.86 × 1.57 | 4 × Ø2.5 to 2.54, 45.72 × 17.78 apart, the first at (2.54, 2.54) | 4.8 above, 0 below | 1.1 past the left edge |
| ESP32-C3-DevKitM-1 | [DXF](https://dl.espressif.com/dl/schematics/DIMENSION_ESP32-C3-DEVKITM-1_V1_20200915AA.dxf) | — | — | — | — |
| ESP32-C6-DevKitC-1-N8 | [DXF](https://dl.espressif.com/dl/schematics/esp32-c6-devkitc-1-dimensions_v1.2.dxf) | — | — | — | — |
| General Driver for Robots | [STEP](https://files.waveshare.com/upload/8/8e/General_Driver_for_Robots_STEP.zip) | 65.01 × 65.02 × 0.41 | 4 × Ø3, 49 × 58 apart, the first at (3.51, 3.51) | 12.9 above, 9 below | 0.89 past the lower edge. The file draws the board 0.41 mm thick, so measure yours |
| BDC-30P, driver board for a 30-pin ESP32 | [STEP](https://github.com/makerspet/store/blob/main/BDC-30P/v1.1.1/BDC_30P_v111.step), licence Apache-2.0 | 56.4 × 53.2 × 1.6 | 5 × Ø3.2, at (3.45, 49.75), (12.96, 18.37), (12.96, 34.83), (52.95, 3.45), (52.95, 49.75) | 10.35 above, 2.35 below | 4.82 past the lower edge |
<!-- models:end -->

## When it is still right

| Reason | Classic ESP32 | ESP32-S3 | ESP32-C3, C6 |
|---|---|---|---|
| **Bluetooth Classic,** for old gamepads, serial links and audio | yes [1] | no, only LE [2] | no, only LE [3][4] |
| **Wired Ethernet** through a small chip beside it | yes [1] | no [2] | no [3][4] |
| **More than four encoders** counted in hardware | eight counters [1] | four [2] | none in the C3 [3] |
| **Firmware written for it** | OpenCat on [Petoi's](../../robots/petoi-nybble-bittle.md) robots, [Makerspet](../../robots/makerspet.md), [OpenBot](../../robots/openbot.md) | — | — |
| USB in the chip itself | no: a second chip on the board | yes | yes, for serial and debugging |
| Cores | two | two, newer | one |

**The C3 and C6** are small and cheap: right for a sensor, a remote control or one motor, not for a robot's balance loop beside Wi-Fi. For what speech fits on the classic ESP32, C3, S3 and P4, see [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md).

## Which board

- **DevKitC (38 pins):** Espressif's own, with its plans published [5]. Its pin rows are 25.4 mm apart, so on one breadboard almost no hole
  stays free beside it.
- **The 30-pin board** ("DevKit V1", first by DOIT): copied by many sellers. Robot carrier boards are made for it, as Makerspet's. **Count the pins
  before you order a carrier: 30 and 38 do not fit each other,** and their pins are in another order.
- **Feather V2:** USB-C and a charger for a small lithium battery [6].
- **For a board of your own** take the module ESP32-WROOM-32E. The first versions of the bare chip are not recommended for new designs [1].

## The General Driver for Robots

Waveshare's board for small rovers, in the table above, carries this chip. Its circuit diagram [10] says what the shop page leaves out:

- **Motors:** both outputs come from one TB6612FNG. Toshiba's limits for it are 1.2 A a motor on average and 3.2 A for a moment [11]; plan with 1 A.
- **With USB alone** the ESP32, the motion sensor and the encoders run, and the motors have no power. So a switch in the supply stops the wheels, but not the program:
  [what that can do](../../software/navigation/linorobot2.md#traps). USB and supply may be plugged in together: diodes keep them apart.
- **It stops when nobody commands it:** after 3 seconds without an order Waveshare's own program sets both speeds to zero, and the order `{"T":136,"cmd":500}` makes that half a second, until the next power-off [12]. Yahboom's and Hiwonder's boards for four motors: [compared](robot-control-boards.md).
- **It reads the voltage of its supply.** The current that it reads leaves out the motors and the bus servos: they branch off before the measuring resistor.

## Using it

- **Tools:** [ESP-IDF](../../software/firmware/esp-idf.md), [Arduino](../../software/firmware/arduino.md),
  [PlatformIO](../../software/firmware/platformio.md) and [micro-ROS](../../software/firmware/micro-ros.md) all know it.
- **Power it one way only:** USB, or the 5 V pin, or the 3.3 V pin. Two at once can damage the board or the supply [5].
- **Pins for motors and encoders:** GPIO 4, 13, 14, 16 to 19, 21 to 23, 25 to 27, 32 and 33. On boards with a WROVER module 16 and 17 are taken [5].

## Traps

- **It does not start with something on GPIO12.** A high level there at reset sets the flash memory to 1.8 V [1]. GPIO 0, 2, 5 and 15 are read at
  reset too. [OpenBot's](../../robots/openbot.md) guide names 5 and 12 for this fault.
- **GPIO 6 to 11 belong to the flash memory,** though the 38-pin board brings them out [5].
- **GPIO 34 to 39 can only read,** and have no pull-up inside [1].
- **An analog reading fails when Wi-Fi runs.** Wi-Fi uses the second converter, ADC2 [7]. Take GPIO 32 to 39.
- **An old Arduino sketch does not build.** Version 3 of Espressif's Arduino core took away `ledcSetup` and `ledcAttachPin`, which many motor
  sketches call [8]. OpenBot stays on 2.0.17 and Makerspet on 2.0.18.
- **The computer sees no port.** The board needs the driver of its USB chip: CP210x or FTDI on Espressif's boards [9], CH340 on many others.
- **Outputs are 3.3 V.** A driver that wants 5 V needs a level shifter.

## Alternatives

- [ESP32-S3](espressif-esp32-s3.md): USB in the chip, more memory, camera and screens.
- [Seeed XIAO](seeed-xiao.md): the C3, C5, C6 and S3 on boards of 21 x 17.8 mm, with a charger.
- [RP2040](raspberry-pi-rp2040.md): no radio on the Pico, but better at many servos and odd protocols.
- [Teensy 4.1](pjrc-teensy-4-1.md): for fast loops, with three CAN buses.
- Compared in [Choose an MCU and firmware stack](../../guides/choose-an-mcu-and-firmware-stack.md).

## Sources

1. [ESP32 Series Datasheet v5.3](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf), accessed 2026-12-24
2. [ESP32-S3 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf), accessed 2026-11-27
3. [ESP32-C3 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf), accessed 2026-12-24
4. [ESP32-C6 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf), accessed 2026-12-24
5. [ESP32-DevKitC V4 user guide, with its dimensions](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), accessed 2026-12-24
6. [Adafruit: ESP32 Feather V2](https://www.adafruit.com/product/5400), accessed 2026-12-24
7. [ESP-IDF v5.5 documentation: ADC oneshot mode](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/adc_oneshot.html), accessed 2026-12-24
8. [Arduino-ESP32: moving from 2.x to 3.0](https://github.com/espressif/arduino-esp32/blob/master/docs/en/migration_guides/2.x_to_3.0.rst), accessed 2026-12-24
9. [ESP-IDF documentation: connect the board](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/get-started/establish-serial-connection.html), accessed 2026-12-24
10. [Waveshare: circuit diagram of the General Driver for Robots](https://files.waveshare.com/upload/3/37/General_Driver_for_Robots.pdf), accessed 2026-12-25
11. [Toshiba: TB6612FNG](https://toshiba.semicon-storage.com/ap-en/semiconductor/product/motor-driver-ics/brushed-dc-motor-driver-ics/detail.TB6612FNG.html), accessed 2026-12-25
12. [Waveshare: ugv_base_general, the program for this board, GPL-3.0](https://github.com/waveshareteam/ugv_base_general), accessed 2026-12-29
