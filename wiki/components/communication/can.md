---
type: part
name: CAN adapters and transceivers
summary: "What joins a computer or a microcontroller to the CAN bus of joint motors: 3.3 V transceivers, boards for a Raspberry Pi and USB adapters. Which ones speak CAN FD, which ones Linux knows as SocketCAN, where the 120 ohm resistor sits, and what is wrong when nothing answers."
tags: [can-bus, ros2-control, raspberry-pi, esp32, stm32, torque-control]
keywords: [can, can-fd, socketcan, slcan, gs-usb, usb-can, usb2can, canable, candlelight, canivore, canable-module, hightorque, robstride, pcan, peak, pi3hat, fdcanusb, mjcanfd-usb-1x, mcp2515, mcp2518fd, sn65hvd230, tja1051, twai, transceiver, termination, 120-ohm, damiao, joint-motor, can-hat]
kind: can
alternatives: [rs485, servo-adapter]
evidence: researched
last_verified: 2026-12-30
---

# CAN adapters and transceivers

Joint motors such as [Damiao's](../motors/damiao-dm-j.md) hang on a CAN bus: two wires, many devices, each message with a number. No computer
has a plug for it, so something from this page stands between.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Bit rate (Mbit/s) | Logic (V) | Supply (V) | Channels | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SN65HVD230 CAN Board | Waveshare | 1 | 3.3 | 3-3.6 | — | 3 | — | CAN | [$4.99](https://www.waveshare.com/sn65hvd230-can-board.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/SN65HVD230_CAN_Board) | No CAN FD. Its 120 Ω resistor is fixed, so it belongs at an end of the bus. The supply range is that of its chip |
| CAN Pal, TJA1051T/3 (5708) | Adafruit | up to 5 | 3.3-5 | — | — | — | — | CAN | [$3.95](https://www.adafruit.com/product/5708), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/5708) | Runs from 3.3 V and makes the 5 V for its chip itself. The microcontroller needs a CAN controller, and one with FD for more than 1 Mbit/s |
| CAN Bus Expansion Board for XIAO (105100001) | Seeed Studio | 1 | 3.3 | — | 1 | — | — | SPI, CAN | [$9.95](https://www.seeedstudio.com/Seeed-Studio-CAN-Bus-Breakout-Board-for-XIAO-and-QT-Py-p-5702.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao-can-bus-expansion/) | Chips MCP2515 and SN65HVD230. No CAN FD. The 120 Ω resistor is off until two pads on the back are joined. Dearer than a transceiver alone, which is enough for a XIAO with a CAN controller |
| RS485 CAN HAT | Waveshare | — | 3.3 | 3.3 | 1 | 18 | 65 × 30 | SPI, UART, CAN, RS485 | [$13.99](https://www.waveshare.com/rs485-can-hat.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/RS485_CAN_HAT) | SocketCAN through the MCP2515 chip. No CAN FD, not isolated. A small switch turns each 120 Ω resistor on. Boards with an 8 MHz and a 12 MHz crystal exist |
| 2-CH CAN FD HAT | Waveshare | up to 8 | 3.3-5 | 8-28 | 2 | — | 65 × 56.5 | SPI, CAN | [$46.99](https://www.waveshare.com/2-ch-can-fd-hat.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/2-CH_CAN_FD_HAT) | SocketCAN. 8 Mbit/s is the limit in theory, says Waveshare. Set its logic jumper to 3.3 V for a Pi. The 8 to 28 V input is optional and feeds the Pi too. 120 Ω by jumper |
| pi3hat r4.5 | mjbots | up to 5 | — | 8-54 | 5 | — | — | SPI, CAN, XT30 | [$149](https://mjbots.com/products/mjbots-pi3hat-r4-5), 2026-12-25 | [2026-12-25](https://mjbots.com/products/mjbots-pi3hat-r4-5) | For the Pi 3B+ and 4B, not the 5. No SocketCAN, but mjbots' own library. A 120 Ω resistor is fixed at every port, so each must be an end of its bus |
| USB-CAN-A | Waveshare | up to 1 | — | — | 1 | — | — | USB, CAN | [$18.99](https://www.waveshare.com/usb-can-a.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/USB-CAN-A) | Neither CAN FD nor SocketCAN, so can-utils and most ROS 2 drivers do not see it. A switch turns the 120 Ω resistor on |
| USB to CANFD Dual Module | Damiao | — | — | — | 2 | — | — | USB C, CAN | [$25](https://aifitlab.com/products/damiao-usb-to-can-canfd-module), 2026-12-25 | [2026-12-25](https://aifitlab.com/products/damiao-usb-to-can-canfd-module), a seller's figures | The seller says SocketCAN and CAN FD, and names no bit rate, resistor or isolation. $30 with a housing. The cheaper USB to CAN Module has no CAN FD in the seller's table |
| mjcanfd-usb-1x | mjbots | — | — | — | 1 | 3.4 | 30 × 18 | USB C, CAN, JST PH | [$39](https://mjbots.com/products/mjcanfd-usb-1x), 2026-12-25 | [2026-12-25](https://mjbots.com/products/mjcanfd-usb-1x) | SocketCAN through gs_usb, and a serial port beside it. The program turns the resistor on. Not isolated. Its page names 12 Mbit/s for the standard, not for the board. It takes the place of fdcanusb |
| CANable 2.0 | Openlight Labs | up to 1 | — | — | 1 | — | — | USB C, CAN, screw terminal | [$35](https://openlightlabs.com/products/canable-2-0), 2026-12-25 | [2026-12-25](https://openlightlabs.com/products/canable-2-0) | Sold out on 2026-12-25. SocketCAN only through slcand. CAN FD is called beta. A switch turns the resistor on. Its 5 V pin is an output |
| CANABLE MODULE (100050609) | Seeed Studio | 1 | — | — | 1 | — | 40.5 × 15.5 | USB C, CAN | [$15](https://www.seeedstudio.com/CANABLE-Module-p-7033.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/CANABLE-Module-p-7033.html) | SocketCAN, no CAN FD. A switch turns the 120 Ω resistor on. The shop names no maker and does not say that it is isolated |
| CANivore | CTR Electronics | — | — | 6-28 | 1 | — | — | USB C, CAN | [$299.99](https://store.ctr-electronics.com/products/canivore), 2026-12-25 | [2026-12-25](https://store.ctr-electronics.com/products/canivore) | On Linux it supports CTR Electronics' own devices, says the maker. Runs from USB too. The program turns the 120 Ω resistor on. Only CAN FD devices work on an FD bus |
| XIAO Console for CAN (100065298) | Seeed Studio | 5 | — | 24-48 | 2 | — | 85 × 61 × 26 | CAN, USB C, UART, I2C, XT30, Wi-Fi, bluetooth | [$49.90](https://www.seeedstudio.com/XIAO-Console-for-CAN-p-7085.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_console_for_can_getting_started/) | New in December 2026. A XIAO ESP32-C5 with two TCAN3403-Q1 and a screen of 2.8 inches. USB alone does not feed the screen. Its XT30 plugs pass the input voltage on to the motors. The buses are not isolated from USB. The first firmware is closed and cannot be downloaded: your own sketch overwrites it |
| PCAN-USB FD (IPEH-004022) | PEAK-System | up to 12 | — | 5 | 1 | 68 | 75 × 43 × 22 | USB, CAN | [$368](https://gridconnect.com/products/can-usb-fd-adapter-pcan-usb-fd), 2026-12-25 | [2026-12-25](https://gridconnect.com/products/can-usb-fd-adapter-pcan-usb-fd), a seller's figures | SocketCAN. Isolated up to 500 V. Its resistor is off when it is delivered. D-Sub plug with 9 pins |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| SN65HVD230 CAN Board | [STEP](https://files.waveshare.com/upload/c/ca/CAN%20Transiver%20SN65HVD230.step) | — | — | — | — |
| CAN Pal, TJA1051T/3 (5708) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/5708%20CAN%20Pal/5708%20CAN%20Pal.step), licence MIT | 20.32 × 20.32 × 1.57 | 2 × Ø2.5, at (2.54, 17.78), (17.78, 17.78) | 8.5 above, 2.03 below | With the terminal block, whose pins reach out below |
| RS485 CAN HAT | [STEP](https://files.waveshare.com/upload/5/52/RS485_CAN_HAT_3D_Drawing.zip), in it `RS485_CAN_HAT.stp` | 65.02 × 30.02 × 1.6 | 4 × Ø3, 58 × 23 apart, the first at (3.51, 3.51) | 8.5 above, 8.4 below | Seen from the underside: the socket for the Raspberry Pi is the 8.5 mm, the plugs on the upper side are the 8.4 mm |
| 2-CH CAN FD HAT | [STEP](https://files.waveshare.com/wiki/2-CH-CAN-FD-HAT/3D/2-CH-CAN-FD-HAT%20.step) | 65.15 × 56.65 × 1.6 | 4 × Ø3, 58 × 49 apart, the first at (3.57, 4.07) | 10 above, 5.2 below | — |
| USB to CANFD Dual Module | [STEP](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/USB_to_dual-channel_CAN_FD.step), from the shop AIFITLAB | — | — | — | — |
| XIAO Console for CAN (100065298) | [STEP](https://files.seeedstudio.com/wiki/XIAO_Console_for_CAN/res/XIAO_Console_for_CAN.stp) | — | — | — | — |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

First answer two questions. **Do the motors need CAN FD?** It sends the data part of a message faster than 1 Mbit/s. **Is it SocketCAN?** Then
Linux shows the bus as `can0`, and can-utils, python-can and most ROS 2 drivers work with it.

| You have | Take | Why |
|---|---|---|
| A PC, a Jetson or a mini PC, one bus | **mjcanfd-usb-1x** | CAN FD, and a driver that Linux already has [1] |
| The same, and the motors need only 1 Mbit/s | CANABLE MODULE of Seeed's shop | less than half the price, SocketCAN and a switch for its resistor [13]. No CAN FD |
| The same, two arms, little money | Damiao USB to CANFD Dual Module | two buses. All we know of it is the seller's page |
| Work where a fault must not reach the computer | PCAN-USB FD | isolated. [Allegro Hand](../../robots/allegro-hand.md) names PEAK |
| A Raspberry Pi, classic CAN | RS485 CAN HAT | cheap, and it has an RS485 bus too |
| A Raspberry Pi, CAN FD or two buses | 2-CH CAN FD HAT | both buses isolated |
| A walking robot on mjbots' motors | pi3hat | as in [Upkie](../../robots/upkie.md): five buses and a motion sensor |
| CTRE's swerve modules | CANivore | as in [TidyBot++](../../robots/tidybot.md) |
| An ESP32-S3 or an STM32, up to 1 Mbit/s | SN65HVD230 CAN Board | runs on 3.3 V |
| A tiny controller of your own on a CAN FD bus | the [XIAO STM32C5](../microcontrollers/seeed-xiao.md) | its transceiver is on the board already |
| A [XIAO](../microcontrollers/seeed-xiao.md) whose chip has no CAN | CAN Bus Expansion Board for XIAO | it brings a controller too. Classic CAN only |
| Joint motors that you want to watch and move without a computer | XIAO Console for CAN | two CAN FD buses, a touch screen, and power for 24 to 48 V motors |
| A chip with CAN FD, such as the [Teensy 4.1](../microcontrollers/pjrc-teensy-4-1.md) | CAN Pal | its resistor can be turned off |

## Using it

- **A transceiver is not a controller.** It only turns the levels of two pins into those of the bus. The chip in front of it must have a CAN
  controller: an ESP32-S3 (there it is called TWAI) and a Teensy 4 have one [2], a Raspberry Pi has none.
- **120 Ω at both ends, nowhere else.** With the power off you measure about 60 Ω between CANH and CANL; 120 Ω means that one is missing, 40 Ω that there is one too many.
- **Connect three wires:** CANH, CANL and ground. The maker of the CANable says that the bus does not work properly without the ground [3].
- **One bit rate for all.** Classic CAN, for a motor at 1 Mbit/s:

```bash
sudo ip link set can0 up type can bitrate 1000000
```

- **CAN FD needs two rates,** and all devices must have the same two [4]:

```bash
sudo ip link set can0 up type can bitrate 1000000 dbitrate 5000000 fd on
```

- **Look before you send:** `candump can0`. The commands, the sample points and the checks are in the skill
  [fw-serial-can](../../../skills/fw-serial-can/SKILL.md).

## Twelve motors on one bus

A robot dog has twelve joints. With one command and one answer for each at 1 Mbit/s, in long frames of about 140 bits, they take **34 % of one bus at 100 rounds a second and 67 % at 200** (computed). So one bus is enough for a policy that decides 50 times a second:

- **[MEVIUS](../../robots/mevius.md)** has twelve motors on one USB-CAN adapter, at 150 rounds a second and with 20 to 60 ms of delay, and walks on grass, slopes and steps, because that delay was in its training [16].
- **An ESP32-S3 has one CAN controller,** without CAN FD [17]. A second bus needs a controller chip on SPI.
- **Two buses or four** buy a shorter delay, not a stronger robot. [Work it out](../../concepts/how-fast-a-bus-is.md).

## Traps

- **"Supports Linux" is not SocketCAN.** The USB-CAN-A is a serial port with its own protocol [5]. Waveshare's USB-CAN-FD does not work
  on Linux at all; only its version B does, with a program of Waveshare's own [6]. The CANivore supports CTRE's own devices there [7].
- **The motor maker's own USB adapter is made for its own program.** RobStride's is a serial port with a CH340 chip [14], and HighTorque's is sold for Windows only [15]. Buy it to set up the motors, and one from the table above for the robot.
- **A resistor that you cannot turn off.** Waveshare's SN65HVD230 board has a fixed one, as its circuit shows [8], and so has every port of
  the pi3hat [9]. Three of them on one bus are too many. Put such a board at an end.
- **"CAN FD" as a beta.** The CANable 2.0 is sold with FD marked as beta, over a serial protocol [10]. And the free candleLight firmware, which
  makes the older CANable a true SocketCAN device, does not support boards with the chip STM32G431 yet, such as the CANable-MKS 2.0 [11].
- **The wrong crystal.** Waveshare's RS485 CAN HAT exists with 8 MHz and with 12 MHz. The number in the Pi's `config.txt` must be the one printed
  on the part [12]. Otherwise the bus comes up and nothing arrives.
- **5 V on a 3.3 V pin.** Older transceivers answer with 5 V. Both boards in the list are safe for a 3.3 V chip.
- **pi3hat and Raspberry Pi 5** do not go together [9].
- **No stop.** A lost cable, a crashed program or a full bus means that no "stop" arrives. Set the motors' own timeout, and put a
  [switch in their power](../power/emergency-stop.md). RobStride's EduLite 05 comes with it switched off: register `0x7028` is 0. On one robot dog the USB adapter dropped out, and the hind legs kept their last command [18].

## Alternatives

- [RS485](rs485.md): for hub motors, grippers and industrial sensors.
- One bus or two? [How fast a bus is](../../concepts/how-fast-a-bus-is.md) counts how often it can ask all motors.
- [Servo adapters](../motor-drivers/servo-adapter.md): for Feetech and Dynamixel servos, which speak another bus.

## Sources

1. [mjbots: mjcanfd-usb-1x](https://mjbots.com/products/mjcanfd-usb-1x), accessed 2026-12-25
2. [Adafruit: CAN Pal](https://www.adafruit.com/product/5708), accessed 2026-12-25
3. [CANable: getting started](https://canable.io/getting-started.html), accessed 2026-12-25
4. [Linux kernel: SocketCAN](https://docs.kernel.org/networking/can.html), accessed 2026-12-25
5. [Waveshare wiki: USB-CAN-A](https://www.waveshare.com/wiki/USB-CAN-A), accessed 2026-12-25
6. [Waveshare wiki: USB-CAN-FD](https://www.waveshare.com/wiki/USB-CAN-FD), accessed 2026-12-25
7. [CTR Electronics: CANivore](https://store.ctr-electronics.com/products/canivore), accessed 2026-12-25
8. [Waveshare: circuit of the SN65HVD230 CAN Board](https://files.waveshare.com/upload/c/c5/SN65HVD230-CAN-Board-Schematic.pdf), accessed 2026-12-25
9. [mjbots: pi3hat reference](https://github.com/mjbots/pi3hat/blob/master/docs/reference.md), accessed 2026-12-25
10. [Openlight Labs: CANable 2.0](https://openlightlabs.com/products/canable-2-0), accessed 2026-12-25
11. [candleLight firmware: README](https://github.com/candle-usb/candleLight_fw), accessed 2026-12-25
12. [Waveshare wiki: RS485 CAN HAT](https://www.waveshare.com/wiki/RS485_CAN_HAT), accessed 2026-12-25
13. [Seeed: CANABLE MODULE](https://www.seeedstudio.com/CANABLE-Module-p-7033.html), accessed 2026-12-29
14. [Seeed: RobStride USB-to-CAN adapter](https://www.seeedstudio.com/Robostride-CAN-USB-Driver-Board-p-6708.html), accessed 2026-12-29
15. [Seeed: HighTorque USB-CANFD debugger](https://www.seeedstudio.com/Hightorque-USB-to-CANFD-Board-p-6703.html), accessed 2026-12-29
16. [Kawaharazuka and others: MEVIUS, on the control and the delay](https://arxiv.org/abs/2409.14721), accessed 2026-12-30
17. [Espressif: capabilities of the ESP32-S3 in ESP-IDF 5.4](https://github.com/espressif/esp-idf/blob/v5.4/components/soc/esp32s3/include/soc/soc_caps.h), accessed 2026-12-30
18. [OpenDoge: log of faults on the robot, in Chinese](https://github.com/OpenDogeRobotics/OpenDoge_deploy/tree/8d83e13/docs), accessed 2026-12-30
