---
type: part
name: Espressif ESP32-S3
summary: Espressif's dual-core 240 MHz microcontroller with 2.4 GHz Wi-Fi, Bluetooth LE, native USB, one CAN (TWAI) controller and four pulse counters; the usual pick for a small wireless robot that talks to a host over Wi-Fi or USB.
tags: [micro-ros, can-bus, esp32, iot, arduino, edge-ai]
keywords: [walking-policy, neural-network, esp-nn, simd, quadruped, esp32-s3, espressif, wifi, bluetooth-le, twai, can, usb, psram, devkitc-1, esp-idf]
kind: [chip, board]
alternatives: [espressif-esp32, raspberry-pi-rp2040, pjrc-teensy-4-1, st-nucleo-f446re, arduino-mega-2560]
evidence: researched
last_verified: 2026-12-30
---

# Espressif ESP32-S3

A dual-core Xtensa LX7 microcontroller with 2.4 GHz Wi-Fi and Bluetooth LE [1]. It suits small
wireless robots (desk robots, hands, servo quadrupeds) linked to a host over Wi-Fi or USB.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Microcontroller chip**

| Model | Cores | Clock (MHz) | Memory (KB) | Pins | Logic (V) | Supply (V) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| ESP32-S3 | 2 | 240 | 512 | 45 | 3.3 | 3.0-3.6 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth, SDIO | [$1.85](https://www.digikey.com/en/products/detail/espressif-systems/ESP32-S3/15822445), 2026-12-25 | [2026-11-27](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) | The price is that of the bare chip without flash. Some variants have flash or PSRAM in the package |

**Microcontroller board**

| Model | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Pins | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ESP32-S3-DevKitC-1-N32R16V | 2 | 240 | 512 | 32,768 | 16 | 36 | 3.3 | 5 | 62.74 × 25.4 | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$19.95](https://www.adafruit.com/product/5364), 2026-11-27 | [2026-11-27](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html) | Three of the 36 pins serve the memory. It can be fed 3.3 V instead |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| ESP32-S3-DevKitC-1-N32R16V | [DXF](https://dl.espressif.com/dl/schematics/esp_idf/DXF_ESP32-S3-DevKitC-1_V1.1_20220429.dxf) |
<!-- models:end -->

## Specs

| Spec | Value | Source |
|---|---|---|
| Reference board | ESP32-S3-DevKitC-1-N32R16V, with the ESP32-S3-WROOM-2 module | [2][3] |
| Core, radio | Xtensa LX7; single-precision FPU. Wi-Fi 802.11b/g/n and Bluetooth 5 LE (no Bluetooth Classic) | [1] |
| Memory | Chip: flash or PSRAM in the package only on some variants. Board: octal flash and octal PSRAM (1.8 V). Other current variant: N16R8, with 16 MB and 8 MB; N8 and N8R2 are end of life. Octal-PSRAM chips are rated to 65 °C ambient, 85 °C with PSRAM ECC on | [1][2] |
| Logic and power | Inputs at most VDD + 0.3 V, so not 5 V tolerant. Board: USB (either port), the 5V pin or the 3V3 pin, one at a time | [1][2] |
| GPIO | On the headers, GPIO35-37 serve the octal memory | [1][2] |
| PWM and timers | LED PWM, 8 channels; 2 MCPWM units, each with 3 timers, 3 operators and capture; four 54-bit timers | [1] |
| Encoder inputs | Pulse counter: 4 units, each with 2 channels (edge input plus direction control), so one quadrature encoder per unit | [1] |
| ADC | Two 12-bit SAR ADCs, 20 channels; ADC2 cannot run while Wi-Fi does | [1] |
| UART, I2C, SPI, CAN | 3 UART, 2 I2C, 2 general-purpose SPI; 1 TWAI controller, CAN 2.0, external transceiver needed | [1] |
| USB | Native port: full-speed USB OTG (USB 1.1) and USB Serial/JTAG on GPIO19/20. UART port: bridge, up to 3 Mbps. Both micro-USB | [1][2][3] |

## Using it

- **Toolchains:** [ESP-IDF](../../software/firmware/esp-idf.md), [Arduino](../../software/firmware/arduino.md) and
  [PlatformIO](../../software/firmware/platformio.md) (board `esp32-s3-devkitc-1`, either framework) [5].
- **micro-ROS:** the Jazzy ESP-IDF component is tested on the S3 (ESP-IDF v5.2 to v6.0), over Wi-Fi
  UDP by default or UART as a custom transport [8]. The board lists name only "Espressif ESP32":
  UART, Wi-Fi UDP and Ethernet UDP on the micro-ROS site [6]; UART and Wi-Fi UDP in
  `micro_ros_setup` [7]. None documents USB. See [micro-ROS](../../software/firmware/micro-ros.md).
- **Host link and wiring:** the UART port's bridge or the native USB serial device [1][2], or Wi-Fi.
  TWAI needs a 3.3 V [CAN transceiver](../communication/can.md); a single supply should give 500 mA or more [1].

## A small network on the chip

**A learned walk runs on an ESP32-S3 alone.** Two robot dogs do it 50 times a second, with no computer on board:

| Network, from inputs to outputs | One step | Robot |
|---|---|---|
| 86-128-64-8 | 0.40 ms | MiNI-Q, 270 g, measured by its makers [11] |
| **86-128-128-8** | **0.59 ms,** 150 KB of memory; about 4 ms without the vector instructions | the same, this one walks [11] |
| 86-256-128-8 | 1.15 ms | the same [11] |
| 450-128-128-64-12 and 45-512-256-128-12 | fits into the 20 ms; the time is not published | [Mini Pupper 4](../../robots/mini-pupper.md), walking and getting up [12] |

- **How MangDang made room:** voice, wake word and music stop while a policy runs, which frees about 700 KB of PSRAM. Weights are rounded to 16 bits, 0.01° off at worst; with 8 bits it was 2.3° [12]. A run with the radio off can be chosen, so that no packet interrupts it.
- **The network has a task of its own** just below the 5 ms task that talks to the servos. An answer that takes longer comes a tick later, and one trains with that delay [12].
- **Pictures are another size of job.** A person detector takes 54 ms, and YOLO11n at 192 x 192 needs 0.57 to 0.72 s, measured by Espressif [13]. An ESP32-P4 needs 73 ms and 0.25 to 0.32 s: about twice as fast with the large network and no faster with the small one.
- **On a P4, one task for each core:** with ESP-IDF 5.x up to 5.4.4 and 5.5.5, two tasks on one core that both use the vector unit can spoil each other's results [13].
- **Speech on the chip:** with 8 MB octal PSRAM and 16 MB flash, an ESP32-S3 runs wake words, 300 fixed commands and echo cancellation ([ESP-SR](../../software/firmware/esp-sr.md)), and even open-vocabulary English STT and neural TTS ([Oído and Ito](../../robot-learning/models/oido.md)): see [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md).
- When this is enough and when not: [the brain of a small walking robot](../../guides/choose-the-brain-of-a-small-walking-robot.md).

## Classic ESP32

The first ESP32 is still the better buy for Bluetooth Classic, wired Ethernet, more than four hardware encoders, or firmware written for
it: [Classic ESP32](espressif-esp32.md) has the comparison, its boards and its traps. It has 16 LED PWM channels against the S3's 8; both have
one TWAI [1][4]. The micro-ROS component also lists the newer ESP32-C6 and ESP32-P4 [8]. The whole family side by side: [which ESP32](../../guides/choose-an-mcu-and-firmware-stack.md#which-esp32).

## Traps

- **Will not boot after wiring.** GPIO0, 3, 45 and 46 are strapping pins, latched at reset [1];
  keep driver inputs and pull resistors off them. Hold Boot and press Reset for download mode [2].
- **Pins that look free are not.** GPIO35-37 serve the octal memory [2]; GPIO19/20 are USB [1].
- **Battery reading fails with Wi-Fi on.** ADC2 cannot run with Wi-Fi: use ADC1, GPIO1-10 [1].
- **Does not always start with a joystick or battery divider connected.** For the first 5 ms an analog pin must be at most
  1.4 V or above 2.0 V; a joystick at rest gives 1.65 V. Espressif wrote this down in November 2026 [9]. Power that part
  from a pin or a switch that the firmware turns on after the start, or lower its voltage.
- **Resets when servos or motors move.** Give servos their own supply; power the board one way only [2]. On one lithium cell beside motors it needs a [buck-boost converter](../power/voltage-converter.md#33-v-from-one-cell-beside-motors).
- **A control loop is slower than expected.** The usual instruction cache of 16 KB is too small for a loop with an estimator: [how to make it fast](../../../skills/fw-mcu/references/esp-idf.md#a-fast-control-loop-on-the-s3).
- **PSRAM missing in PlatformIO.** `esp32-s3-devkitc-1` describes the N8, with 8 MB flash and no
  PSRAM [5]: set your variant's flash size and octal PSRAM, or that memory goes unused.

**On a board of your own:** [the rules for power, reset, USB and the antenna](../../../skills/pcb-esp32-board/SKILL.md), and
[what such a board costs](../../guides/make-or-buy-a-controller-board.md). JLCPCB's cheap "Economic" assembly takes none of the
ESP32-S3 modules; of the common ESP32 modules only the ESP32-C3-WROOM-02 may go there [10].

## Alternatives

- [Classic ESP32](espressif-esp32.md): Bluetooth Classic, Ethernet, eight pulse counters.
- [Seeed XIAO ESP32-S3](seeed-xiao.md): the same chip on 21 x 17.8 mm, with 11 or 20 pins and a charger.
- [Raspberry Pi RP2040](raspberry-pi-rp2040.md): cheaper, no radio; PIO for many servos.
- [Teensy 4.1](pjrc-teensy-4-1.md): far faster; three CAN, Ethernet, four quadrature decoders.
- [STM32 Nucleo-F446RE](st-nucleo-f446re.md): the STM32Cube and Zephyr route, with CAN; no radio.
- [Arduino Mega 2560](arduino-mega-2560.md): 5 V AVR for shield-based builds and old code.
- [ROBOTIS OpenCR](robotis-opencr.md): Dynamixel ports and an IMU on the board [6].
- Compared in [Choose an MCU and firmware stack](../../guides/choose-an-mcu-and-firmware-stack.md).

<!-- papers:start -->
## Papers

- **[Around the World](../../papers/small-walkers.md#around-the-world),** 2026: Fit stiffness, damping, friction and rotor inertia on one leg in a stand, train with that, and run a network of 128 by 128 on an ESP32-S3: it takes 0.6 ms.
<!-- papers:end -->

## Sources

1. [ESP32-S3 Series Datasheet v2.2](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf), accessed 2026-11-27
2. [ESP32-S3-DevKitC-1 v1.1 user guide, with its dimension drawing](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html), accessed 2026-11-27
3. [Adafruit: ESP32-S3-DevKitC-1, ESP32-S3-WROOM-2, 32MB flash, 16MB PSRAM](https://www.adafruit.com/product/5364), accessed 2026-11-27
4. [ESP32 Series Datasheet v5.3](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf), accessed 2026-11-27
5. [PlatformIO docs: Espressif ESP32-S3-DevKitC-1-N8](https://docs.platformio.org/en/latest/boards/espressif32/esp32-s3-devkitc-1.html), accessed 2026-11-27
6. [micro-ROS: Supported Hardware](https://micro.vulcanexus.org/docs/overview/hardware/), accessed 2026-11-27
7. [micro_ros_setup README, kilted and jazzy branches](https://github.com/micro-ROS/micro_ros_setup), accessed 2026-11-27
8. [micro_ros_espidf_component README, jazzy branch](https://github.com/micro-ROS/micro_ros_espidf_component/tree/jazzy), accessed 2026-11-27
9. [ESP32-S3 hardware design guidelines v1.9, section ADC](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html), accessed 2026-12-24
10. [JLCPCB parts library: "PCBA type" on each module's page, for example the ESP32-C3-WROOM-02-N4](https://jlcpcb.com/partdetail/C2934560), accessed 2026-12-24
11. [Flores Alvarez and others: Around the World, table V and appendix I-C](https://arxiv.org/abs/2610.02728), accessed 2026-12-30
12. [minipupper-4-mcu: policies on the robot, docs/RL.md at `0a36d62`](https://github.com/mangdangroboticsclub/minipupper-4-mcu/blob/0a36d62/docs/RL.md), accessed 2026-12-30
13. [Espressif: ESP-NN, README with the measured models](https://github.com/espressif/esp-nn), accessed 2026-12-30
