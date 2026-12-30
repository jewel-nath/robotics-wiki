---
type: part
name: ST NUCLEO-F446RE
summary: ST's Nucleo-64 board for the STM32F446RE, a 180 MHz Cortex-M4F with two CAN controllers, hardware encoder timers and an onboard ST-LINK debugger; the wiki's STM32 reference board, from the F4 family the Atlas's STM32 robots use.
tags: [micro-ros, can-bus, rtos, stm32]
keywords: [mcu, stm32f4, nucleo, cortex-m4, can, bxcan, st-link, stm32cube, zephyr, freertos]
kind: board
alternatives: [pjrc-teensy-4-1, espressif-esp32-s3, robotis-opencr, arduino-mega-2560, raspberry-pi-rp2040]
evidence: researched
last_verified: 2026-11-27
---

# ST NUCLEO-F446RE

ST's Nucleo-64 board for the STM32F446RE: a 180 MHz Cortex-M4 with FPU, two CAN controllers and an
onboard ST-LINK [debugger](../../lab-tools/measuring/debugger-usb-uart.md), with Arduino Uno and ST morpho headers [1]. It suits robots with CAN
motor drivers or quadrature encoders that talk to a Linux computer over USB or CAN. It is the
wiki's STM32 reference: [Crazyflie](../../robots/crazyflie.md) and
[ElectronBot](../../robots/electronbot.md) run STM32F405s from the same F4 family, and
TurtleBot3's [OpenCR](robotis-opencr.md) an STM32F7, so the same STM32Cube tools apply.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | Pins | Logic (V) | Supply (V) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NUCLEO-F446RE | 1 | 180 | 128 | 512 | 50 | 3.3 | 5 | UART, I2C, SPI, CAN, USB | [$18.82](https://www.digikey.com/en/products/detail/stmicroelectronics/NUCLEO-F446RE/5347712), 2026-11-27 | [2026-11-27](https://docs.zephyrproject.org/latest/boards/st/nucleo_f446re/doc/index.html), a user's figures | Runs from 3.3 V or 7-12 V too. The figures stand in the Zephyr documents |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| NUCLEO-F446RE | [Drawing](https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf), figure 5 on page 16. ST has no 3D file of it |
<!-- models:end -->

## Specs

| Spec | Value | Source |
|---|---|---|
| Core, memory | Cortex-M4 with FPU; Zephyr's board files run it at 84 MHz unless you change them | [1][6] |
| Logic, supply | Chip supply 1.7-3.6 V; check each pin's 5 V tolerance in ST's datasheet. Board power from the ST-LINK USB port or an external 3.3 V, 5 V or 7-12 V source | [1] |
| Timers, encoders | 2 advanced-control, 10 general-purpose and 2 basic timers; hardware quadrature decoding (Zephyr driver `st,stm32-qdec`) | [1] |
| ADC, DAC | Three 12-bit ADCs over 16 channels; one 12-bit DAC with 2 channels | [1] |
| UART, I2C, SPI | 4 USART + 2 UART, 3, 4 | [1] |
| CAN | 2 bxCAN controllers, logic level only; CAN1 TX/RX on D14/D15 of connector CN5 | [1] |
| USB | ST-LINK/V2-1 for flashing, SWD debug and serial; the chip also has OTG FS and HS | [1] |
| Board | Arduino Uno V3 and ST morpho headers (every MCU pin); no radio | [1] |

## Using it

- **STM32Cube and Arduino.** Configure the chip in STM32CubeMX and build in STM32CubeIDE, the
  project type the micro-ROS STM32 utilities plug into [4]. The STM32duino core lists the board
  as `NUCLEO_F446RE` since core 1.1.1 [5]; see [Arduino](../../software/firmware/arduino.md).
- **[Zephyr](../../software/firmware/zephyr.md)** board `nucleo_f446re`, flashed with `west flash` through
  STM32CubeProgrammer, OpenOCD or J-Link [1]. **[PlatformIO](../../software/firmware/platformio.md)**
  `board = nucleo_f446re` (`ststm32`), with Arduino, STM32Cube, Zephyr and other frameworks [6].
- **[micro-ROS](../../software/firmware/micro-ros.md): community support only.** The `micro_ros_setup`
  README lists the F446RE under FreeRTOS (STM32CubeMX) and Zephyr, as community supported [2]. The
  micro-ROS hardware page leaves it out and lists the NUCLEO-F446ZE, a 144-pin board with the
  same chip, as community supported on FreeRTOS over UART [3].
- **micro-ROS in a CubeMX project.** `micro_ros_stm32cubemx_utils` builds the library in Docker
  and offers UART (DMA or interrupt), USB CDC and UDP-over-LwIP transports; under FreeRTOS the
  task needs over 10 kB of stack, and the README calls it not ready for production [4].
- **Linking to Linux.** The ST-LINK USB port doubles as a serial port: Zephyr's UART2 console is
  read from `/dev/ttyACM0` [1]. For CAN, add a [transceiver](../communication/can.md) and a USB-CAN adapter on the Linux side.

## Traps

- **CAN that never acknowledges.** bxCAN pins are logic level: add a transceiver (Zephyr pairs
  the board with an RS485 CAN shield [1]), terminate both bus ends, and check with `candump`.
- **Half speed under Zephyr.** The board files clock the core at 84 MHz from the PLL [1]; raise it
  in the devicetree if a control loop needs 180 MHz.
- **5 V signals.** Not every pin tolerates 5 V: check ST's pin table before wiring 5 V encoders.
- **Community-only micro-ROS** [2][3]: expect to fix micro-ROS build problems yourself.

## Alternatives

- **Other Nucleo boards.** NUCLEO-G474RE keeps the Nucleo-64 layout with a 170 MHz Cortex-M4, CAN
  FD, op-amps and comparators, for a board that drives motors itself [5][7]. An H7 Nucleo-144 such
  as NUCLEO-H743ZI2 [5] suits heavier firmware; both micro-ROS lists include the H743ZI [2][3].
- [Teensy 4.1](pjrc-teensy-4-1.md): faster, with official micro-ROS over USB, UART, Ethernet [3].
- [ESP32-S3](espressif-esp32-s3.md) for Wi-Fi; [RP2040](raspberry-pi-rp2040.md), cheaper [3].
- [OpenCR](robotis-opencr.md): an STM32F7 with Dynamixel ports, an IMU and power outputs.
- [Arduino Mega 2560](arduino-mega-2560.md): 5 V logic and RAMPS, but 8-bit and without CAN.
- Compared in [Choose an MCU and firmware stack](../../guides/choose-an-mcu-and-firmware-stack.md).

## Sources

1. [Zephyr docs: ST Nucleo F446RE](https://docs.zephyrproject.org/latest/boards/st/nucleo_f446re/doc/index.html), accessed 2026-11-27
2. [micro_ros_setup README, kilted branch](https://github.com/micro-ROS/micro_ros_setup), accessed 2026-11-27
3. [micro-ROS docs: supported hardware](https://micro.vulcanexus.org/docs/overview/hardware/), accessed 2026-11-27
4. [micro_ros_stm32cubemx_utils README, kilted branch](https://github.com/micro-ROS/micro_ros_stm32cubemx_utils), accessed 2026-11-27
5. [STM32duino: supported boards](https://stm32duino.github.io/dev/supported-boards/), accessed 2026-11-27
6. [PlatformIO docs: nucleo_f446re board](https://docs.platformio.org/en/latest/boards/ststm32/nucleo_f446re.html), accessed 2026-11-27
7. [Zephyr docs: ST Nucleo G474RE](https://docs.zephyrproject.org/latest/boards/st/nucleo_g474re/doc/index.html), accessed 2026-11-27
