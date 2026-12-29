---
type: part
name: Seeed XIAO boards
summary: "All 24 XIAO boards in one table, with pins, radio, power and price: which one to take for micro-ROS, a servo bus, CAN motors, a balancing toy, a remote control or a tiny camera, how many motors with encoders fit on 11 pins, and the traps of battery, antenna and start."
tags: [esp32, arduino, micro-ros, can-bus, stm32, low-cost]
keywords: [xiao, seeed, seeed-studio, seeeduino-xiao, xiao-esp32s3, xiao-esp32c3, xiao-esp32c5, xiao-esp32c6, xiao-nrf52840, xiao-nrf54l15, xiao-nrf54lm20a, xiao-rp2040, xiao-rp2350, xiao-mg24, xiao-samd21, xiao-ra4m1, xiao-stm32c5, xiao-ch32x035, xiao-robot-kit, ble, thread, zigbee, nfc, lsm6ds3tr-c, deep-sleep, lithium-cell, charger, castellated, zephyr, micropython, platformio]
kind: [board, robot-controller]
alternatives: [espressif-esp32-s3, raspberry-pi-rp2040, pjrc-teensy-4-1, st-nucleo-f446re]
evidence: researched
last_verified: 2026-12-29
---

# Seeed XIAO boards

A XIAO is a microcontroller board of 21 x 17.8 mm, about the size of a thumbnail. Many chips come in this one shape, with the same 14 holes in the same order, so one carrier board
takes them all. It suits a robot that is small, or one that needs a small brain in an arm, a wheel or a remote control.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Microcontroller board**

| Model | Axes | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Pins | Logic (V) | Supply (V) | Charges with (mA) | Asleep (µA) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XIAO ESP32-S3 (113991114) | — | 2 | 240 | 512 | 8,192 | 8 | 11 | 3.3 | 5 | 100 | 18.4 | 2.2 | 21 × 17.8 × 5 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$6.74](https://www.seeedstudio.com/XIAO-ESP32S3-p-5627.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) | Antenna in the box, none on the board. Mass, sleep and charge are from its data sheet of November 2026; the shop says 14 µA and 50 mA. No reading of the battery |
| XIAO ESP32-S3 Plus (102010671) | — | 2 | 240 | 512 | 16,384 | 8 | 20 | 3.3 | 5 | 100 | 19.4 | 2.2 | 21 × 17.8 × 5 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$7.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32S3-Plus-p-6361.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) | The nine extra pins are half-holes between the usual ones, for a board of your own and not for a pin header. Seeed says that the camera board of the Sense does not fit; SparrowFlight flies with one on it. Sleep is from its data sheet; the shop says 33.5 µA |
| XIAO ESP32-S3 Sense (113991115) | — | 2 | 240 | 512 | 8,192 | 8 | 11 | 3.3 | 5 | 100 | 2,280 | 4 | 21 × 17.8 × 15 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$18.90](https://www.seeedstudio.com/XIAO-ESP32S3-Sense-p-5639.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) | Out of stock in all three warehouses on 2026-12-29. New ones carry the OV5640 with a fixed focus, some still the OV3660. The camera board draws over 2 mA asleep |
| XIAO ESP32-C3 (113991054) | — | 1 | 160 | 400 | 4,096 | — | 11 | 3.3 | 5 | 380 | 44 | — | 21 × 17.8 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$4.41](https://www.seeedstudio.com/Seeed-XIAO-ESP32C3-p-5431.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/) | Antenna in the box, none on the board. Charges fast: take a cell of 400 mAh or more. D0, D8 and D9 decide how it starts. No reading of the battery |
| XIAO ESP32-C6 (113991254) | — | 1 | 160 | 512 | 4,096 | — | 11 | 3.3 | 5 | 120 | 15 | — | 21 × 17.8 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth, thread, zigbee | [$5.20](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32C6-p-5884.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/) | Has a second, slow core of 20 MHz. Two CAN controllers. The program switches to a plugged antenna. The charge current is computed on its circuit diagram. No reading of the battery |
| XIAO ESP32-C5 (100010048) | — | 1 | 240 | 384 | 8,192 | 8 | 11 | 3.3 | 5 | 200 | 15 | — | 21 × 17.8 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth, thread, zigbee | [$6.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32C5-p-6609.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_esp32c5_getting_started/) | Two controllers for CAN FD. Antenna in the box, none on the board. Asleep it draws 375 µA on USB. The charge current is computed on its circuit diagram. micro-ROS does not name this chip |
| XIAO nRF52840 (102010448) | — | 1 | 64 | 256 | 1,024 | — | 11 | 3.3 | 5 | 50-100 | 5 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$9.90](https://www.seeedstudio.com/Seeed-XIAO-BLE-nRF52840-p-5201.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/XIAO_BLE/) | 2 MB of flash beside the chip. Its 3.3 V converter gives 250 mA. Asleep it draws less than 5 µA, says the maker |
| XIAO nRF52840 Plus (102010672) | — | 1 | 64 | 256 | 1,024 | — | 20 | 3.3 | 5 | 50-100 | 5 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$10.40](https://www.seeedstudio.com/Seeed-Studio-XIAO-nRF52840-Plus-p-6359.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/XIAO_BLE/) | The nine extra pins are half-holes between the usual ones. D16 reads the battery, and D14 and D15 are those of NFC |
| XIAO nRF52840 Sense (102010469) | 6 | 1 | 64 | 256 | 1,024 | — | 11 | 3.3 | 5 | 50-100 | 5 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$15.90](https://www.seeedstudio.com/Seeed-XIAO-BLE-Sense-nRF52840-p-5253.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/XIAO_BLE/) | Motion sensor LSM6DS3TR-C, on an I2C bus of its own, so it takes no pin |
| XIAO nRF52840 Sense Plus (102010694) | 6 | 1 | 64 | 256 | 1,024 | — | 20 | 3.3 | 5 | 50-100 | 5 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$16.40](https://www.seeedstudio.com/Seeed-Studio-XIAO-nRF52840-Sense-Plus-p-6360.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/XIAO_BLE/) | Motion sensor LSM6DS3TR-C and a microphone. D16 reads the battery |
| XIAO nRF54L15 (101991421) | — | 1 | 128 | 256 | 1,524 | — | 16 | 3.3 | 5 | 200 | 3 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$9.90](https://www.seeedstudio.com/XIAO-nRF54L15-p-6493.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_nrf54l15_sense_getting_started/) | Has a RISC-V helper core. Asleep 2.96 µA on average, read off a picture of the maker. Version 1.2 has other pads on the back than the first |
| XIAO nRF54L15 Sense (101991422) | 6 | 1 | 128 | 256 | 1,524 | — | 14 | 3.3 | 5 | 200 | 3 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$15.90](https://www.seeedstudio.com/XIAO-nRF54L15-Sense-p-6494.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_nrf54l15_sense_getting_started/) | Its motion sensor, an LSM6DS3TR-C, shares D11 and D12. The program must turn the sensor off for the figure asleep |
| XIAO nRF54LM20A (100023651) | — | 1 | 128 | 512 | 2,036 | — | 28 | 3.3 | 5 | 150 | — | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$9.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-nRF54LM20A-p-6841.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_nrf54lm20a_getting_started/) | 8 MB of flash beside the chip. Antenna in the box, none on the board. The program sets the charge current; the figure is that of its board file in Zephyr. The product selector counts 20 pins |
| XIAO nRF54LM20A Sense (100018440) | 6 | 1 | 128 | 512 | 2,036 | — | 28 | 3.3 | 5 | 150 | 4.8 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee, NFC | [$15.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-nRF54LM20A-Sense-p-6840.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_nrf54lm20a_getting_started/) | Motion sensor LSM6DS3TR-C, on pins of its own. 0.33 µA in the mode for shipping. The program sets the charge current |
| XIAO RP2040 (102010428) | — | 2 | 133 | 264 | 2,048 | — | 11 | 3.3 | 5 | — | — | — | 21 × 17.8 | UART, I2C, SPI, USB | [$3.90](https://www.seeedstudio.com/XIAO-RP2040-v1-0-p-5026.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/XIAO-RP2040/) | No charger. It runs from a cell on its pads, but the maker warns to plug in no USB while the cell is there |
| XIAO RP2040 Plus (100059977) | — | 2 | 133 | 264 | 2,048 | — | 26 | 3.3 | 5 | 200 | — | — | 21 × 17.8 | UART, I2C, SPI, USB | [$4.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-RP2040-Plus-p-6932.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/XIAO-RP2040/) | Of the 15 extra pins nine are half-holes between the usual ones and six are pads on the back. The charge current is computed on its circuit diagram |
| XIAO RP2350 (102010550) | — | 2 | 150 | 520 | 2,048 | — | 19 | 3.3 | 5 | 160 | 50 | — | 21 × 17.8 | UART, I2C, SPI, USB | [$4.90](https://www.seeedstudio.com/Seeed-XIAO-RP2350-p-5944.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/getting-started-xiao-rp2350/) | Eight of the pins are pads on the back. Reads the voltage of its cell. The charge current is computed on its circuit diagram |
| XIAO STM32C5 (100036669) | 6 | 1 | 144 | 256 | 1,024 | — | 16 | 3.3 | 5 | 200 | — | — | 21 × 17.8 | UART, I2C, SPI, CAN, USB | [$9.90](https://www.seeedstudio.com/XIAO-STM32C5-p-7011.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_stm32c5_getting_started/) | New in 2026. 16 MB of flash beside the chip. Three of the 16 pins, D13 to D15, belong to the transceiver. Its resistor of 120 Ω is on; cut a bridge to turn it off. No radio, and no Arduino yet: Zephyr, STM32CubeIDE or MicroPython |
| XIAO RA4M1 (102010551) | — | 1 | 48 | 32 | 256 | — | 19 | 3.3 | 5 | 150 | 42.6 | — | 21 × 17.8 | UART, I2C, SPI, CAN, USB | [$5.90](https://www.seeedstudio.com/Seeed-XIAO-RA4M1-p-5943.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/getting_started_xiao_ra4m1/) | Eight of the pins are pads on the back. CAN needs a transceiver. Reads the voltage of its cell. The charge current is computed on its circuit diagram |
| XIAO MG24 (102010590) | — | 1 | 78 | 256 | 1,536 | — | 19 | 3.3 | 5 | 200 | 1.95 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee | [$7.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-MG24-p-6247.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_mg24_getting_started/) | 4 MB of flash beside the chip, on the pins D15 to D17. The maker says 22 pins and counts three for power. The charge current is computed on its circuit diagram |
| XIAO MG24 Sense (102010610) | 6 | 1 | 78 | 256 | 1,536 | — | 19 | 3.3 | 5 | 200 | 1.95 | — | 21 × 17.8 | UART, I2C, SPI, USB, bluetooth, thread, zigbee | [$10.90](https://www.seeedstudio.com/Seeed-XIAO-MG24-Sense-p-6248.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_mg24_getting_started/) | Its motion sensor, an LSM6DS3TR-C, shares D13 and D14, and its flash D15 to D17 |
| XIAO SAMD21 (102010328) | — | 1 | 48 | 32 | 256 | — | 11 | 3.3 | 5 | — | — | — | 21 × 17.8 | UART, I2C, SPI, USB | [$5.40](https://www.seeedstudio.com/Seeeduino-XIAO-Arduino-Microcontroller-SAMD21-Cortex-M0-p-4426.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Seeeduino-XIAO/) | No charger, and its pads VIN and GND are no place for a lithium cell. No reset button: two pads to touch with a wire. Newer XIAOs cost less and do more |
| XIAO SAMD21 Plus (100031394) | — | 1 | 48 | 32 | 256 | — | 27 | 3.3 | 5 | 200 | — | — | 21 × 17.8 | UART, I2C, SPI, USB | [$5.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-SAMD21-Plus-p-6933.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Seeeduino-XIAO/) | The 16 extra pins are half-holes between the usual ones and pads on the back. Its 3.3 V converter gives 200 mA |
| XIAO CH32X035 (100093279) | — | 1 | 48 | 20 | 62 | — | 18 | 3.3 | 5 | 200 | — | — | 21 × 17.8 × 4 | UART, I2C, SPI, USB | [$1](https://www.seeedstudio.com/Seeed-Studio-XIAO-CH32X035-p-7083.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao-ch32x035-getting-started/) | New in December 2026. The first 1,000 are sold, says the shop, and orders wait; a parcel is billed as 1 kg. Programs may use 46 KB of the flash. Needs a script of the maker in the Arduino IDE |

**Robot controller**

| Model | Axes | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XIAO Robot Board (100025987) | 6 | 2 | 240 | 512 | 16,384 | 8 | 3.3 | 5 | 65 × 72 × 10 | USB, UART, I2C, PWM, quadrature encoder, Wi-Fi, bluetooth | [$29.90](https://www.seeedstudio.com/XIAO-Robot-Board-p-7055.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_robot_kit_getting_started/) | New in late 2026. Runs from USB with 5 V or from two lithium cells in a row, 7.4 V. Motors get 5 V, so N20 motors for 6 V fit and 12 V ones do not. With two motors, two servos and wheels it is the XIAO Robot Kit, at twice the price |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| XIAO ESP32-S3 (113991114) | [STEP](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/seeed-studio-xiao-esp32s3-3d_model.zip); [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/xiao_esp32s3.step), by sin1’s studio | 20.96 × 17.78 × 1.25 | none for screws | 3.21 above, 0 below | 1.53 past the left edge |
| XIAO ESP32-S3 Sense (113991115) | [STEP](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/seeed-studio-xiao-esp32s3-sense-3d_model.zip) | 20.96 × 17.78 × 1.25 | none for screws | 12.72 above, 0 below | 3.11 past the left edge, 0.3 past the right edge. With the camera board on it |
| XIAO ESP32-C3 (113991054) | [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/xiao_esp32c3.step), by sin1’s studio | 17.78 × 20.96 × 1 | none for screws | 3.26 above, 0 below | 1.51 past the lower edge. Heights of small parts are estimated by the author |
| XIAO nRF52840 Sense (102010469) | [STEP](https://files.seeedstudio.com/wiki/XIAO-BLE/seeed-studio-xiao-nrf52840-3d-model.zip) | 20.96 × 17.78 × 1.25 | none for screws | 3.21 above, 0 below | 1.53 past the left edge |
| XIAO RP2040 (102010428) | [STEP](https://files.seeedstudio.com/wiki/XIAO-RP2040/res/seeed-studio-xiao-rp2040-3d-model.zip); [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/xiao_rp2040.step), by sin1’s studio | 17.5 × 21 × 1.2 | none for screws | 3.21 above, 0 below | 1 past the upper edge. The file draws it 17.5 mm wide, its page says 17.8 |
| XIAO SAMD21 (102010328) | [STEP](https://files.seeedstudio.com/wiki/Seeeduino-XIAO/res/seeeduino-xiao-samd21-3d-model.zip) | 21.3 × 17.9 × 1.2 | none for screws | 3.3 above, 0.01 below | 1.3 past the right edge |
<!-- models:end -->

**How to read the table.** Each price is for one board without its pin rows soldered on, from the warehouse in China; from the one in the USA most cost a little more. The board with pins soldered on costs
more: the SAMD21 a fifth more. "Charges with" and "Asleep" are empty where the maker says nothing. "CAN" means that the chip has a controller. **Only the STM32C5 has a transceiver too:** the others need
[one of these](../communication/can.md). A line below without a source number is the wiki's own advice, or follows from the figures.

## Which one

| You build | Take | Why, and what to know |
|---|---|---|
| **A robot that is a ROS 2 node over Wi-Fi** | **ESP32-S3**, or the **Plus** when 11 pins are too few | two cores and a floating-point unit. micro-ROS is tested on the chips S3, C3 and C6 [19], not on the C5 |
| **Feetech servos on one wire** | **XIAO Bus Servo Adapter**, which has an ESP32-C3 in it | one serial port moves the whole arm: [servo adapters](../motor-drivers/servo-adapter.md) |
| **Joint motors on CAN, on a cable to the computer** | **STM32C5** | the wires of the bus go straight onto its pads, CAN FD too [15]. The program must pull D15 low, or the transceiver stays in standby. It has no radio |
| **Joint motors on CAN, with Wi-Fi** | **ESP32-S3** for classic CAN up to 1 Mbit/s, **ESP32-C5** for CAN FD, each with a transceiver | the S3 has one controller for CAN 2.0, the C5 two for CAN FD [18] |
| **A toy that balances** | **nRF52840 Sense** | its motion sensor sits on a bus of its own and takes no pin [7]. Steered by phone over Bluetooth. Its chip counts one wheel encoder only, the second needs interrupts; the nRF54L15 Sense counts two. The MG24 Sense is cheaper, but its sensor shares two pins |
| **A small drone** | **ESP32-S3** and a motion sensor beside it | that is what the open firmwares run on: [which one](../../guides/choose-a-flight-firmware-for-an-esp32.md). [SparrowFlight](../../robots/sparrowflight.md) flies on the Plus |
| **A remote control on a small cell** | **ESP32-C6** when the robot has an ESP32, **nRF52840** when it speaks Bluetooth | the C6 has its antenna on the board and draws 15 µA asleep, the nRF52840 less than 5 µA [5][7] |
| **A tiny camera** | **ESP32-S3 Sense** | [what it can and cannot see](../sensors/esp32-camera.md). It was sold out on 2026-12-29 |
| **Four motors with encoders on a USB cable** | **RP2040 Plus** | 26 pins, and state machines that count the encoders. No radio |
| **A small rover without a board of your own** | **XIAO Robot Board** | drivers, plugs, motion sensor and charger are on it [17] |

**Leave out:** the SAMD21, unless old code needs it, and the RA4M1, unless you want the chip of an Arduino Uno R4 in small. The CH32X035 is fine for a button box that is made a hundred times.

## What the boards differ in

| Board | Antenna | Analog pins | Serial, I2C, SPI | CAN controllers | Counts wheel encoders | Floating point | Reads its own cell |
|---|---|---|---|---|---|---|---|
| ESP32-S3, and Sense | plug only | 9 | 1, 1, 1 | 1, CAN 2.0 | 4 | yes | no |
| ESP32-S3 Plus | plug only | 13, three of them not with Wi-Fi | 2, 1, 2 | 1, CAN 2.0 | 4 | yes | with two resistors, on D16 |
| ESP32-C3 | plug only | 4, D3 is unreliable | 1, 1, 1 | 1, CAN 2.0 | no counter | no | no |
| ESP32-C6 | on the board, and a plug | 3, and 3 on pads | 1, 1, 1 | 2, CAN 2.0 | 4 | no | no |
| ESP32-C5 | plug only | 1, and 4 on pads | 1, 1, 1 | 2, CAN FD | 4 | no | yes |
| nRF52840, all four | on the board only | 6 | 1, 1, 1; the Plus 2, 1, 2 | — | 1 | yes | yes |
| nRF54L15, and Sense | on the board, and a plug | 4 | 1, 2, 1; the Sense 1, 1, 1 | — | 2 | yes | yes |
| nRF54LM20A, and Sense | plug only | 9 | 1, 1, 1 | — | 2 | yes | yes, by its power chip |
| MG24, and Sense | on the board, and a plug | 19 | 2, 1, 2 | — | in its timers | yes | yes |
| RP2040 | no radio | 4 | 1, 1, 1; the Plus 1, 2, 1 | — | in its state machines | no | only the Plus |
| RP2350 | no radio | 3 | 2, 2, 2 | — | in its state machines | yes | yes |
| STM32C5 | no radio | 4 | 1, 1, 1 | 2, CAN FD | in its timers | yes | yes |
| RA4M1 | no radio | 6; its pin list marks 8 | 2, 2, 2; its pin list marks 3 UART | 1 | not looked up | yes | yes |
| SAMD21 | no radio | 11 | 1, 1, 1; the Plus 1, 2, 1 | — | no counter found | no | only the Plus |
| CH32X035 | no radio | 10 | 1, 1, 1 | — | not looked up | no | yes |

The buses are those that Seeed names on the pins [2-16]; CAN, counters and floating point are from the data sheets of the chips [18][23]. Seeed's own pages do not always agree on the pins: its selector says 11 for the nRF54L15 and the MG24
and 20 for the nRF54LM20A [1], where the pin lists show 16, 19 and 28.

## How far 11 pins go

A motor with an encoder takes four pins: two for the driver and two for the encoder.

| You want | Pins | Fits on |
|---|---|---|
| two motors with encoders and one I2C bus | 10 | the ESP32-S3, C6 or RP2040; one pin is left. Not the ESP32-C3: it has no counter, and three of its pins must stay quiet at the start |
| the same with two hobby servos | 12 | a Plus, the RP2350 |
| three motors with encoders and I2C | 14 | a Plus, the RP2350 |
| four motors with encoders and I2C | 18 | the ESP32-S3 Plus: all four counters are then used, and all eight channels of its LED PWM unless the motor PWM helps. Easier on the RP2040 Plus |
| two motors with encoders, four servos, motion sensor, one serial port, a button and light | 20 | the ESP32-S3 Plus, to the last pin: this is Seeed's own robot board [17] |

- **"11 PWM pins" are not 11 signals.** The LED PWM of the C3, C5 and C6 has six channels, that of the S3 eight. The motor PWM (MCPWM) adds six on the C5 and C6 and two units on the S3; the C3 has none [18].
- **Save pins with a bus:** Feetech servos take two pins for all of them, and a [PCA9685](../motors/pwm-servo.md) drives 16 hobby servos over I2C.
- **The extra pins of a Plus are half-holes between the usual ones,** and pads on the back. No pin row reaches them: plan a carrier board, or solder thin wires.

## Which software runs

| Board | Arduino | PlatformIO [20] | Zephyr [21] | MicroPython [22] |
|---|---|---|---|---|
| ESP32-C3, C6, S3 | yes | official; the S3 Plus Seeed's | yes | official |
| ESP32-C5 | yes, from 3.3.5 | Seeed's | yes | official |
| nRF52840 | yes, two cores | Seeed's | yes | official |
| nRF54L15, nRF54LM20A | by one volunteer | Seeed's, with Zephyr | yes | Seeed's own file |
| RP2040, RP2350 | yes | Seeed's | yes | official |
| SAMD21 | yes | official | yes | official |
| MG24 | yes | Seeed's | yes | Seeed's own file |
| RA4M1 | yes | Seeed's | yes | Seeed's own file |
| STM32C5 | no | Seeed's, with Zephyr | yes | Seeed's own file |
| CH32X035 | after a script of Seeed | Seeed's | no | no |

- **"Seeed's"** is its own platform for PlatformIO, fetched from GitHub [20]. Write a version behind the address, such as `#1.2.1`, or an update can change your build.
- **ESP-IDF** runs on every ESP32 board. The STM32C5 also has a guide for STM32CubeIDE.
- **micro-ROS:** in ESP-IDF on the S3, C3 and C6. The library for PlatformIO names no XIAO; of these chips it has the Pico (RP2040) and Pico 2 (RP2350), over USB serial. That for Arduino lists the SAMD21 and the RP2040 as added by a volunteer, with a second
  chip for Wi-Fi [19]. For the RP2040 and RP2350 start from its library for the Pico. On any other XIAO [write a framed serial link](../../../skills/fw-serial-can/SKILL.md). More in [Choose an MCU](../../guides/choose-an-mcu-and-firmware-stack.md).

## Traps

**The cell**

- **Swapped wires kill the board.** The pads have no protection against it, says the data sheet of the S3 [3]. And the pads are not at the same place on each XIAO: on the S3, its Sense and the C3 minus is the one nearer to the USB plug; on the S3 **Plus**, the C5 and the C6 the two lie side by side,
  minus on the side of D8 and plus on the side of D5 [3]. Read the signs on your board, not on a picture of another one.
- **The charge current is fixed.** The C3 charges with 380 mA [4]. That is nearly four times what a cell of 100 mAh should get. Take a cell with at least as many mAh as the table shows mA. Only the nRF52840 can choose, 50 or 100 mA [7], and the
  nRF54LM20A by program.
- **The 5V pin is dead on a cell** [2][5]. A servo or a sensor that needs 5 V then needs [a converter](../power/voltage-converter.md) of its own.
- **Feeding 5 V into the 5V pin needs a diode** between your supply and the pin, its cathode at the pin. Without it a USB cable and your supply push against each other [2][3].
- **Beside motors the cell sags.** The converter on the board only lowers the voltage. Seeed asks for 3.3 V or more at the pads of an S3 [3]; a motor that starts can pull a small cell below that, and the board restarts:
  [what helps](../power/voltage-converter.md#33-v-from-one-cell-beside-motors).
- **C3, C6, S3 and Sense cannot see how full the cell is.** Solder two equal resistors, of 200 kΩ each, from plus over an analog pin to minus [4]. On the C3 take D1 or D2: Seeed's example uses D0, a pin that
  should be high at the start [18]. The two draw about 10 µA all the time (computed).
- **nRF52840: keep P0.14 low while it charges.** High, it lets the pin that reads the cell rise to its limit of 3.6 V, which can burn it [7].
- **RP2040 without Plus: never USB and a cell together** [10]. **SAMD21 without Plus: no lithium cell at all** on its pads [13].

**The start**

- **A part on the wrong pin stops the board from starting.** On the C3 these are D0, D8 and D9 [4]. Put nothing there that pulls them to ground at the start. The C5, C6 and S3 have no such pin on their edge: the chip reads D2 and D3 of the C5 and D2 of the S3
  too, but only for SDIO or to decide how a debugger is joined [3][18].
- **D6 talks at the start.** The C3 sends text there when it wakes up [4], and D6 is the same serial output on the other ESP32 boards. A motor driver on that pin twitches.
- **The board is not found by the computer?** First try another USB cable: some only carry power. Then hold BOOT while you plug it in; on the nRF52840 press the reset button twice.

**The radio**

- **"Plug only" means: without the little antenna in the box there is hardly any range.** Snap it on before the first test.
- **C6: the program chooses the antenna.** The Arduino core turns on the one on the board [24]. In ESP-IDF set GPIO3 low yourself, then GPIO14 low for the one on the board or high for the plug [5].
- **A metal or carbon frame round the board** shuts in an antenna that sits on it. Then take a board with a plug.

**The rest**

- **3.3 V only.** 5 V on a pin destroys it; 3.6 V is the limit on the S3 [3].
- **A pin gives about 8 mA** on the S3 [3]. That lights an LED. A motor, a relay or a solenoid needs a [driver](../motor-drivers/dc-motor-driver.md).
- **What the 3.3 V pin can feed** differs: 250 mA for board and sensors together on the nRF52840 [7], 650 mA from a cell on the S3 [3].
- **Heat:** an S3 Sense that streamed for an hour was 63.6 °C warm at its back, with two heat sinks 53.5 °C, in a room of 27 °C, measured by Seeed [2]. Leave air behind the board.
- **The Sense never really sleeps.** Its camera board draws over 2 mA [3]: a cell of 500 mAh is empty in about nine days (computed), the plain S3 alone would need three years. For a long life on a cell take the camera board off.
- **The nRF54L15 comes in two versions.** On V1.2 some pads on the back have moved [8]. Read the print on the board before you draw a carrier board. An older one may not start from a cell alone while the program uses the serial port to the USB chip: turn that port off [8].
- **MG24: a program that sleeps deeply can lock you out.** It has no BOOT button. Tie D1 to ground, press reset, and upload again [12].

## Boards that a XIAO plugs into

| For | Board | Know before |
|---|---|---|
| Feetech servos | [Bus Servo Driver Board, or the Adapter with the C3](../motor-drivers/servo-adapter.md) | its supply goes straight to the servos |
| classic CAN on any XIAO | [CAN Bus Expansion Board](../communication/can.md) | takes the SPI pins and D7. With an S3, C3, C5, C6 or RA4M1 a bare transceiver is cheaper and enough |
| two CAN FD buses with a screen | [XIAO Console for CAN](../communication/can.md) | a finished tool, not a part of the robot |
| RS485 | [RS485 Breakout Board](../communication/rs485.md) | 250 kbit/s. It sits on D4 and D5, the pins of I2C |
| a face or a remote control | [Round Display](../displays-audio/screen.md) | screen, touch, clock and card slot sit on the pins of SPI and I2C and on some more: look up which ones stay free |
| first trials without solder | Expansion Base, with a small OLED, a card slot, a buzzer and Grove plugs; or the Grove Shield, with eight Grove plugs and a charger | [which sensors fit its plugs](../communication/sensor-plug.md). Buy the XIAO with its pins soldered on. The Expansion Base is not for the nRF54 and MG24, says the shop, and a cell on its plug does not feed a C5 [6] |

Seeed sells no motor or stepper driver in this shape, apart from the Robot Board. Take [any small driver](../motor-drivers/dc-motor-driver.md) and wire it. The board with 16 more pins, the IO Expander, is no longer sold.

**On a carrier board of your own** the XIAO is soldered flat by its half-holes, or stands in two rows of sockets. Seeed gives the circuit diagrams, and the footprints for KiCad, for free [2].
[Aero Hand Open](../../robots/aero-hand-open.md) does it so. When it pays: [make or buy](../../guides/make-or-buy-a-controller-board.md).

## Alternatives

- [ESP32-S3 on a larger board](espressif-esp32-s3.md): 36 pins on two rows of pins, no solder.
- [FireBeetle 2 and Beetle](dfrobot-boards.md) of DFRobot: the same chips with a plug for the lithium cell, twice the pins or a coin's size.
- [Raspberry Pi Pico and Pico 2](raspberry-pi-rp2040.md): the same chips as the RP2040 and RP2350 with 26 pins, and micro-ROS supports the Pico.
- [Teensy 4.1](pjrc-teensy-4-1.md): three CAN buses and four encoders at 600 MHz.
- [NUCLEO-F446RE](st-nucleo-f446re.md): STM32 with a debugger on the board.
- [All of them compared](../../guides/choose-an-mcu-and-firmware-stack.md).

## Sources

1. [Seeed Studio: XIAO selector, 23 boards](https://www.seeedstudio.com/xiao-series-page/products/), accessed 2026-12-29
2. [Seeed Studio: XIAO ESP32-S3, getting started](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/), with [the whole series compared](https://wiki.seeedstudio.com/SeeedStudio_XIAO_Series_Introduction/), accessed 2026-12-29
3. [Seeed Studio: XIAO ESP32-S3 series, data sheet of November 2026](https://files.seeedstudio.com/wiki/XIAO/Seeed_Studio_XIAO_ESP32-S3_Series_Datasheet-26.11.3.pdf), accessed 2026-12-29
4. [Seeed Studio: XIAO ESP32-C3, getting started](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/), and [its pins D6, D8 and D9](https://wiki.seeedstudio.com/exp32c3_d9_d6_d8/), accessed 2026-12-29
5. [Seeed Studio: XIAO ESP32-C6, getting started](https://wiki.seeedstudio.com/xiao_esp32c6_getting_started/), and [its circuit diagram](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32C6/XIAO_ESP32_C6_v1.0_SCH_260114.pdf), accessed 2026-12-29
6. [Seeed Studio: XIAO ESP32-C5, getting started](https://wiki.seeedstudio.com/xiao_esp32c5_getting_started/), and [its circuit diagram](https://files.seeedstudio.com/wiki/XIAO_ESP32C5/res/Seeed_Studio_XIAO_ESP32C5.pdf), accessed 2026-12-29
7. [Seeed Studio: XIAO nRF52840 series, getting started](https://wiki.seeedstudio.com/XIAO_BLE/), [its circuit diagram V1.2](https://files.seeedstudio.com/wiki/XIAO-BLE/Res/260828_XIAO_nRF52840.pdf) and [a warning on charging](https://wiki.seeedstudio.com/battery_charging_considerations/), accessed 2026-12-29
8. [Seeed Studio: XIAO nRF54L15, getting started](https://wiki.seeedstudio.com/xiao_nrf54l15_sense_getting_started/), and [its current asleep](https://wiki.seeedstudio.com/xiao_nrf54l15_sense_power_consumptions/), accessed 2026-12-29
9. [Seeed Studio: XIAO nRF54LM20A, getting started](https://wiki.seeedstudio.com/xiao_nrf54lm20a_getting_started/), and [its board file in Zephyr](https://github.com/zephyrproject-rtos/zephyr/tree/main/boards/seeed/xiao_nrf54lm20a), accessed 2026-12-29
10. [Seeed Studio: XIAO RP2040 series](https://wiki.seeedstudio.com/XIAO-RP2040/), and [the circuit diagram of the Plus](https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040-Plus_SCH.pdf), accessed 2026-12-29
11. [Seeed Studio: XIAO RP2350](https://wiki.seeedstudio.com/getting-started-xiao-rp2350/), and [its circuit diagram](https://files.seeedstudio.com/wiki/XIAO-RP2350/res/Seeed-Studio-XIAO-RP2350-v1.0.pdf), accessed 2026-12-29
12. [Seeed Studio: XIAO MG24, getting started](https://wiki.seeedstudio.com/xiao_mg24_getting_started/), and [its circuit diagram](https://files.seeedstudio.com/wiki/XIAO_MG24/Getting_Start/XIAO_MGM240S_KICAD_Prj.pdf), accessed 2026-12-29
13. [Seeed Studio: XIAO SAMD21 series](https://wiki.seeedstudio.com/Seeeduino-XIAO/), and [the circuit diagram of the Plus](https://files.seeedstudio.com/wiki/Seeeduino-XIAO/res/202004620_XIAO-SAMD21Plus_260422.pdf), accessed 2026-12-29
14. [Seeed Studio: XIAO RA4M1](https://wiki.seeedstudio.com/getting_started_xiao_ra4m1/), accessed 2026-12-29
15. [Seeed Studio: XIAO STM32C5, getting started](https://wiki.seeedstudio.com/xiao_stm32c5_getting_started/), and [its circuit diagram](https://files.seeedstudio.com/wiki/XIAO_STM32C5/res/Seeed-Studio-XIAO-STM32C5-v1.0.pdf), accessed 2026-12-29
16. [Seeed Studio: XIAO CH32X035, getting started](https://wiki.seeedstudio.com/xiao-ch32x035-getting-started/), accessed 2026-12-29
17. [Seeed Studio: XIAO Robot Kit and Robot Board](https://wiki.seeedstudio.com/xiao_robot_kit_getting_started/), accessed 2026-12-29
18. Espressif's data sheets: [ESP32-S3 v2.2](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf), [ESP32-C3 v2.5](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf), [ESP32-C5 v1.5](https://www.espressif.com/sites/default/files/documentation/esp32-c5_datasheet_en.pdf), [ESP32-C6 v1.6](https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf), accessed 2026-12-29
19. micro-ROS: [component for ESP-IDF](https://github.com/micro-ROS/micro_ros_espidf_component/tree/jazzy), [library for Arduino](https://github.com/micro-ROS/micro_ros_arduino/tree/jazzy), [library for PlatformIO](https://github.com/micro-ROS/micro_ros_platformio), accessed 2026-12-29
20. [Seeed Studio: platform-seeedboards for PlatformIO, release 1.2.1](https://github.com/Seeed-Studio/platform-seeedboards), and PlatformIO's own [boards with an ESP32](https://github.com/platformio/platform-espressif32/tree/develop/boards), accessed 2026-12-29
21. [Zephyr: Seeed's boards](https://github.com/zephyrproject-rtos/zephyr/tree/main/boards/seeed), accessed 2026-12-29
22. [MicroPython: its ports, with the boards of each](https://github.com/micropython/micropython/tree/master/ports), accessed 2026-12-29
23. Data sheets of the other chips: [nRF52840](https://files.seeedstudio.com/wiki/XIAO-BLE/nRF52840_PS_v1.5.pdf), [nRF54L15](https://files.seeedstudio.com/wiki/XIAO_nRF54L15/Getting_Start/Nordic_nRF54L15_Datasheet_v1.0.pdf), [nRF54LM20A](https://files.seeedstudio.com/wiki/XIAO_nRF54LM20A/getting_start/RES/nRF54LM20A_nRF54LM20B_Datasheet_v1.0.pdf), [EFR32MG24](https://files.seeedstudio.com/wiki/XIAO_MG24/Getting_Start/mg24-group-datasheet.PDF) with [its reference manual](https://files.seeedstudio.com/wiki/XIAO_MG24/Getting_Start/efr32xg24_rm.pdf), [STM32C5A3](https://www.st.com/resource/en/datasheet/stm32c5a3cg.pdf), [CH32X035](https://files.seeedstudio.com/wiki/XIAO-CH32X035/downloads/getting-started/CH32X035DS0.PDF), accessed 2026-12-29
24. [Arduino core for the ESP32: what the XIAO ESP32-C6 does at the start](https://github.com/espressif/arduino-esp32/blob/master/variants/XIAO_ESP32C6/variant.cpp), accessed 2026-12-29
