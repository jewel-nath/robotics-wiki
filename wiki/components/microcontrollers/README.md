# Microcontrollers

Small chips and boards that run one program and drive pins. Not sure which one? Start with
[Choose an MCU and firmware stack](../../guides/choose-an-mcu-and-firmware-stack.md), or ask first whether to
[make or buy the board](../../guides/make-or-buy-a-controller-board.md).

<!-- index:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day. "Used in" counts a page's whole family and stands at its first model. A model without a link has no page of its own.

## Microcontroller chip

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [ESP32-S3](espressif-esp32-s3.md) | Espressif | The usual chip for a small wireless robot, with Wi-Fi, Bluetooth LE and native USB | cores 2, clock 240 MHz, memory 512 KB, pins 45, logic 3.3 V | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth, SDIO | — | [2026-11-27](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) | Some variants have flash or PSRAM in the package | [Aero Hand Open](../../robots/aero-hand-open.md), [Coglet](../../robots/coglet.md), [MOSS](../../robots/moss.md), [ROSMO](../../robots/rosmo.md), [Sesame](../../robots/sesame.md), [Stack-chan](../../robots/stack-chan.md), [Yahboom MicroROS V2 and ESP32 MicroROS car](../../robots/yahboom-microros-cars.md) |
| [ESP32](espressif-esp32-s3.md) | Espressif | The classic ESP32, for Bluetooth Classic, wired Ethernet or firmware written for it | cores 2, clock 240 MHz, memory 520 KB | UART, CAN, ethernet, Wi-Fi, bluetooth | — | [2026-11-27](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) | — | see ESP32-S3 |
| [RP2040](raspberry-pi-rp2040.md) | Raspberry Pi | A cheap chip whose small state machines drive many servos and read encoders | cores 2, clock 133 MHz, memory 264 KB, pins 30, logic 3.3 V | UART, I2C, SPI, USB | — | [2026-11-27](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) | No flash inside; it takes up to 16 MB beside it | [Coglet](../../robots/coglet.md), [Kayra](../../robots/kayra.md), [Nori A3](../../robots/nori-a3.md) |

## Microcontroller board

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [Mega 2560 Rev3 (A000067)](arduino-mega-2560.md) | Arduino | An old 8-bit board with many 5 V pins, for stepper arms and servo-heavy hobby robots | cores 1, clock 16 MHz, memory 8 KB, flash 256 KB, pins 54 | UART, I2C, SPI, USB | [$49.90](https://www.digikey.com/en/products/detail/arduino/A000067/2639006), 2026-11-27 | [2026-11-27](https://docs.arduino.cc/hardware/mega-2560/) | Runs from 5 V over USB too | [BCN3D Moveo](../../robots/bcn3d-moveo.md), [InMoov](../../robots/inmoov.md), [Thor](../../robots/angellm-thor.md) |
| [ESP32-S3-DevKitC-1-N32R16V](espressif-esp32-s3.md) | Espressif | Espressif's own board for the ESP32-S3, with the most memory | cores 2, clock 240 MHz, memory 512 KB, flash 32,768 KB, PSRAM 16 MB | UART, I2C, SPI, CAN, USB, Wi-Fi, bluetooth | [$19.95](https://www.adafruit.com/product/5364), 2026-11-27 | [2026-11-27](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html) | Three of the 36 pins serve the memory. It can be fed 3.3 V instead | — |
| [Teensy 4.1](pjrc-teensy-4-1.md) | PJRC | A very fast board for control loops, with three CAN controllers, Ethernet and four encoder inputs | cores 1, clock 600 MHz, memory 1,024 KB, flash 7,936 KB, pins 55 | UART, I2C, SPI, CAN, USB, ethernet, SDIO | [$31.50](https://www.sparkfun.com/teensy-4-1.html), 2026-11-27 | [2026-11-27](https://www.pjrc.com/store/teensy41.html) | 8 MB of flash, of which programs may use the figure shown | — |
| [Pico](raspberry-pi-rp2040.md) | Raspberry Pi | The small board of the RP2040, a servo and sensor helper for a Linux computer | cores 2, clock 133 MHz, memory 264 KB, flash 2,048 KB, pins 26 | UART, I2C, SPI, USB | [$4](https://www.adafruit.com/product/4864), 2026-11-27 | [2026-11-27](https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf) | — | — |
| [Pico W](raspberry-pi-rp2040.md) | Raspberry Pi | The Pico with Wi-Fi and Bluetooth | — | UART, I2C, SPI, USB, Wi-Fi, bluetooth | [$6](https://www.raspberrypi.com/products/raspberry-pi-pico/), 2026-11-27 | [2026-11-27](https://www.raspberrypi.com/products/raspberry-pi-pico/) | — | — |
| [Pico 2](raspberry-pi-rp2040.md) | Raspberry Pi | The successor of the Pico, with the RP2350 chip | — | — | [$5](https://www.raspberrypi.com/products/raspberry-pi-pico/), 2026-11-27 | [2026-11-27](https://www.raspberrypi.com/products/raspberry-pi-pico/) | The price is the lowest of its versions | — |
| [NUCLEO-F446RE](st-nucleo-f446re.md) | STMicroelectronics | An STM32 board with two CAN controllers, encoder timers and a debugger | cores 1, clock 180 MHz, memory 128 KB, flash 512 KB, pins 50 | UART, I2C, SPI, CAN, USB | [$18.82](https://www.digikey.com/en/products/detail/stmicroelectronics/NUCLEO-F446RE/5347712), 2026-11-27 | [2026-11-27](https://docs.zephyrproject.org/latest/boards/st/nucleo_f446re/doc/index.html), a user's figures | Runs from 3.3 V or 7-12 V too. The figures stand in the Zephyr documents | — |

## Board with a screen

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [ESP32-S3-Touch-LCD-1.54 (33869)](waveshare-esp32-s3-touch-lcd-1-54.md) | Waveshare | A finished cube with a touch screen, microphones, a speaker and a battery, for faces and voice gadgets | screen 1.54 in, pixels 240 × 240, cores 2, clock 240 MHz, flash 16,384 KB | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$18.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | Runs from its battery too. The shop does not say whether the mass counts the battery | — |
| [ESP32-S3-Touch-LCD-1.54-EN (33868)](waveshare-esp32-s3-touch-lcd-1-54.md) | Waveshare | The same cube without the battery | screen 1.54 in, pixels 240 × 240, cores 2, clock 240 MHz, flash 16,384 KB | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$16.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | — | — |
| [ESP32-S3-LCD-1.54 (33867)](waveshare-esp32-s3-touch-lcd-1-54.md) | Waveshare | The same cube without touch | screen 1.54 in, pixels 240 × 240, cores 2, clock 240 MHz, flash 16,384 KB | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$15.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | — | — |
| [ESP32-S3-LCD-1.54-EN (33866)](waveshare-esp32-s3-touch-lcd-1-54.md) | Waveshare | The same cube without touch and without the battery | screen 1.54 in, pixels 240 × 240, cores 2, clock 240 MHz, flash 16,384 KB | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$14.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | — | — |
| [ESP32-C5-Touch-LCD-1.54](waveshare-esp32-s3-touch-lcd-1-54.md) | Waveshare | Nearly the same cube with 5 GHz Wi-Fi 6, but no echo cancellation from Espressif | screen 1.54 in, flash 32,768 KB | USB, Wi-Fi, bluetooth | [$19.99](https://www.waveshare.com/esp32-c5-touch-lcd-1.54.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/esp32-c5-touch-lcd-1.54.htm) | The price is the lowest of its versions | — |

## Robot controller

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [OpenCR 1.0](robotis-opencr.md) | ROBOTIS | The low-level board of TurtleBot3, with Dynamixel ports, an IMU and 12 V and 5 V outputs | cores 1, clock 216 MHz, flash 1,024 KB, pins 50, logic 3.3 V | UART, I2C, SPI, CAN, USB, TTL bus, RS485 | [$247.14](https://robotis.us/products/opencr1-0), 2026-11-27 | [2026-11-27](https://docs.robotis.com/docs/parts/controller/opencr10/) | — | [OpenManipulator-X](../../robots/openmanipulator-x.md), [ROBOTIS OP3](../../robots/robotis-op3.md), [TurtleBot3](../../robots/turtlebot3.md) |
<!-- index:end -->
