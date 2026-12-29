---
type: part
name: Robot control boards of the kit makers
summary: "The boards that sit under a Raspberry Pi or Jetson in the robot cars of Yahboom and Hiwonder: four motors with encoders, servos, a motion sensor and 5 V for the computer on one card. Which battery each one bears, what it does when the computer falls silent, how much of its program you get, and how they compare with Waveshare's General Driver."
tags: [ros2, micro-ros, raspberry-pi, jetson, beginner-friendly]
keywords: [robot-controller, expansion-board, ros-expansion-board, yahboom, rosmaster, rosmaster-lib, yb-erf01, yb-eet01, microros-board, stm32f103rct6, am2857, am2861, qmi8658b, icm20948, mpu9250, hiwonder, rrc-lite, general-driver, motor-driver, encoder, mecanum, command-timeout, low-battery, raspberry-pi-5, 5v-5a, sbus, can]
kind: robot-controller
alternatives: [espressif-esp32, seeed-xiao, dc-motor-driver]
evidence: researched
last_verified: 2026-12-29
---

# Robot control boards of the kit makers

The lower half of a robot car on one card: it turns four motors, counts their encoders, feels the turning and feeds the computer above it. You meet them in kits such as
[ROSMASTER X3](../../robots/yahboom-rosmaster-x3.md) and [MentorPi](../../robots/hiwonder-mentorpi.md), and both makers sell them alone.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Axes | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Supply (V) | Channels | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ROS robot control board V4.0 (YB-ERF01) | Yahboom | 9 | — | — | 48 | 256 | — | 12 | 4 | 46 | 85 × 56 | USB, UART, I2C, CAN, TTL bus, PWM, SBUS, quadrature encoder | [$79](https://www.yahboom.store/products/ros-driver-board), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/ros-driver-board) | For three lithium cells. The maker names no current for the motors, only their driver chips, four AM2857 (one picture says AM2861). STM32F103RCT6. Feeds a Raspberry Pi 5 over USB-C. Older versions have another motion sensor. With a small screen $84 |
| MicroROS control board (YB-EET01) | Yahboom | 6 | 2 | 240 | 512 | 4,096 | 2 | 6.5-12.6 | 4 | 33 | 85 × 56 | USB C, UART, PWM, quadrature encoder, Wi-Fi, bluetooth | [$63.99](https://www.yahboom.store/products/microros-board), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/microros-board) | Made for motors of 7.4 V. The maker names no current for them. Its micro-ROS program is given as a finished file, for ROS 2 Humble. No plug for bus servos and no CAN. Feeds a Raspberry Pi 5 over USB-C |
| RRC Lite | Hiwonder | 6 | — | 168 | — | — | — | 6-14 | — | 32 | 85 × 56 × 17 | USB, UART, I2C, TTL bus, PWM, quadrature encoder | [$39.99](https://www.hiwonder.com/products/rrc-lite), 2026-12-24 | [2026-12-24](https://www.hiwonder.com/products/rrc-lite) | STM32F407VET6. Feeds a Raspberry Pi 5 with 5 A |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above. Nobody here has had these boards on the bench.

## Which one

| You build | Take | Why, and what to know |
|---|---|---|
| A small rover with **two** driven wheels | Waveshare's [General Driver](espressif-esp32.md#the-general-driver-for-robots) | less than half the price, its program is open under GPL-3.0, and it stops by itself when the computer falls silent [8] |
| **Four** encoder motors of 12 V, with a Raspberry Pi 5 or a Jetson | Yahboom's ROS robot control board | CAN, four PWM servos, 5 V with 5 A. Dear, and [it needs a guard of yours](#when-the-computer-falls-silent) |
| Four small motors of 7.4 V, and ROS 2 without a computer on the robot | Yahboom's MicroROS board | it is a ROS 2 node over Wi-Fi as it comes [3]. Its program is closed. How such a car behaves: [Yahboom's micro-ROS cars](../../robots/yahboom-microros-cars.md) |
| Four motors, and you have a microcontroller already | Yahboom's [4-channel module](../motor-drivers/dc-motor-driver.md) | the same work for the wheels alone, for a fifth of the price of the ROS board |
| A car with Hiwonder's parts | RRC Lite | for half the price of Yahboom's. [It needs the same guard](#when-the-computer-falls-silent) |

## Which battery

Lithium-ion cells in a row, full at 4.2 V and empty at 3.0 V each (computed). "24 V" means six cells or eight LiFePO4 cells: **none of these boards bears either.**

| Board | Takes | 2 cells, 6.0 to 8.4 V | 3 cells, 9.0 to 12.6 V | 4 cells, 12.0 to 16.8 V |
|---|---|---|---|---|
| Yahboom ROS board | "12 V" [1] | not promised | **yes, the one it is made for** | **no.** An older program of it stops the motors above 13.0 V [6] |
| Yahboom MicroROS | 6.5 to 12.6 V [3] | yes, down to 3.25 V a cell | full it just fits. The motors it is made for want 7.4 V, so limit their PWM | no |
| Hiwonder RRC Lite | 6 to 14 V | yes | yes | no |
| Waveshare General Driver | 7 to 13 V | down to 3.5 V a cell | yes | no |
| Yahboom 4-channel module | 5 to 12 V. The shop itself asks for a 12.6 V pack with its 520 motors [5] | yes | yes | no |

**A braking motor lifts the voltage.** Three full cells leave the ROS board 0.4 V until its own guard cuts in.

## When the computer falls silent

A program that hangs, a pulled USB cable, a Raspberry Pi that restarts: does the robot stop?

| Board | What happens | How we know |
|---|---|---|
| Waveshare General Driver | **it stops after 3 seconds.** A command changes that time, until the next power-off: send it at every start | read in the maker's program for it, as of 2025-11-28 [8] |
| Yahboom ROS board | **it drives on with the last speed.** Nothing in the program looks at the time of the last order, and the chip's own watchdog is switched off (`ENABLE_IWDG 0`) | read in Yahboom's program V3.5.1 for the V3.0 board, in a copy that another team published and had added to; the parts named here are as in their first copy [6]. **Boards V4.0 have a newer one, V4.1.0, which we could not open.** Assume the same until you have tried |
| Yahboom MicroROS | not known for the program it comes with. **In the maker's lesson one single order makes the car drive, and only a second one with zeros stops it** [4]. Expect that it drives on | the finished program is closed; the lesson prints its own code, without a time limit |
| Hiwonder RRC Lite | not known. In a copy of its program that somebody published and changed, a speed stays until the next order [13]. Expect that it drives on | read in that copy. We found none published by Hiwonder |
| Yahboom 4-channel module | the maker's list of commands names no time limit [5] | |

- **Try it first:** wheels off the floor, drive slowly, pull the USB cable.
- **Then guard it.** The node that talks to the board must send zero when no order came for half a second, as [OHHO OmniBot's](../../robots/ohho-omnibot.md) does for its gamepad [7]. **Do not copy that node as it is:** for orders on `cmd_vel` it has no such limit and repeats the last one ten times a second. That does not help when the computer itself hangs or the cable comes out. For that you need a
  [switch that cuts the motors' power](../power/emergency-stop.md).
- **A remote control on the ROS board's SBUS plug** is handled better: the program stops when the receiver reports a lost signal [6]. It does not notice when the receiver itself falls silent, for example when its plug comes out.

## What Yahboom's ROS board does by itself

From the program V3.5.1 for V3.0 boards [6]. For V4.0 we could not read it:

- **It locks itself when the battery is empty:** under 9.6 V for about 2 seconds it brakes, beeps and takes no more orders. Above 13.0 V the same. **Only a restart brings it back.** A robot that stands and beeps, with a computer that still runs, is this and no fault. A team that uses the board found the same with their
  own limit of 8.5 V [6].
- **The other way round, a pack of three cells is not saved:** between 6.5 and 8.5 V the guard is left out, so that a pack of two cells can be used. A tired pack that falls there quickly is emptied to the end. Take a pack with a [BMS](../power/bms.md).
- **It must know its car.** The wheel sums for mecanum, four wheels and steering are on the board, and the setting is kept when the power is off. The same team had a robot that turned the wrong way, because the board was set to mecanum wheels, and nothing in the data showed it [6].

## The boards side by side

| What | Yahboom ROS board V4.0 | Yahboom MicroROS | Waveshare General Driver |
|---|---|---|---|
| Chip | STM32F103RCT6 | ESP32-S3 | classic ESP32 |
| Motors with encoders | 4 | 4 | 2 |
| Current for each motor | **not given.** Four AM2857 [1]; one picture in the shop and the older lessons say AM2861 | **not given** | 1 A, 3.2 A for a moment ([why](espressif-esp32.md#the-general-driver-for-robots)) |
| Servos | 4 with pulses, 5 or 6.8 V by a jumper; a plug for Yahboom's own [bus servos](../motors/hiwonder-yahboom-bus-servo.md) | 2 with pulses, 5 V | Feetech's bus |
| Motion sensor | QMI8658B and a compass, QMC5883P [2] | six axes | nine axes |
| CAN | yes. The program V3.5.1 takes drive orders over it, at 1 Mbit/s [6]; so does one by somebody else [9] | no | no |
| To the computer | USB with a CH340, 115,200 baud | Wi-Fi, or serial with 921,600 baud | USB or serial, 115,200 baud, in JSON |
| 5 V for a Raspberry Pi 5 | USB-C, 5.1 V with 5 A | the same | no |
| Program on the board | source and circuit diagram on Google Drive, **no licence** | finished file only | open, GPL-3.0 [8] |
| ROS 2 | a package for Humble, no licence | micro-ROS for Humble | see its [page](espressif-esp32.md#the-general-driver-for-robots) |

**An open way to talk to the ROS board:** OHHO OmniBot's driver for ROS 2, Apache-2.0, speaks its serial protocol without Yahboom's library [7]. It works out the way driven from the orders, not from the encoders.

## Yahboom's documents

This holds for all its modules, not only for these boards.

1. **Start at `yahboom.net/study/` and the name of the product,** which the shop page links to. The lessons are there in English, as pages.
2. **The lessons are on GitHub too,** as PDF files, one repository for each product. Real files lie there seldom. Behind the button "Hardware", "Code" or "Annex" is a folder on **Google Drive**.
3. **Fetch what you need on the day you order.** On 2026-12-29 Google refused every file that we tried for the ROS board, "too many users have viewed or downloaded this file", for up to 24 hours.
4. **Circuit diagrams:** the ROS board has one for V1.0, V3.0 and V4.0, and a 3D model of V3.0. The folders of the MicroROS board hold none.
5. **No licence.** Of its 351 repositories 298 name none, and those with MIT are mostly small blocks for the micro:bit. Yahboom calls its code open source, but without a licence you may read it and not pass it on. In a product use your own program.

## Traps

- **5 A for everything on 5 V.** The round plug and the USB-C plug of the ROS board give 5 A together, says one picture in the shop; another promises 10 A in all [1]. Count with 5: a Raspberry Pi 5 with a camera and a lidar can take most of it.
- **The USB cable alone does not turn motors.** They need the battery [10].
- **The motor plug** of Yahboom's ROS, MicroROS and 4-channel boards is JST PH with six pins: motor plus, motor minus, ground, 3.3 V, encoder A, encoder B (read on the boards' photos). Its 2-channel AT8236 board has encoder B before A, and so has its L-shaped 520 motor. Yahboom warns that a motor with another order can destroy the board [3]. Compare the letters before you plug in one of another maker.
- **The CAN lesson talks only to itself.** It uses the chip's loopback mode, where no wire is needed [11]; the program that the board comes with does not. For a real bus with a program of your own set "Normal", and check the [resistors at both ends](../communication/can.md).
- **Three generations, three motion sensors:** MPU9250, then ICM20948 on V3.0, then QMI8658B on V4.0 [2]. V3.0 needs Yahboom's Python library 3.3 or newer [12]. A program that asks for one sensor does not find the other.
- **Bus servos of Feetech do not belong on the servo plug.** Yahboom's [begin their messages alike](../motors/hiwonder-yahboom-bus-servo.md#which-language-each-one-speaks), but at 115,200 baud and with other positions.

## Alternatives

- [XIAO Robot Board](seeed-xiao.md): the cheapest whole board, for two small motors with 5 V.
- [OpenCR](robotis-opencr.md): open to the last file, for Dynamixel servos.
- [Romeo](dfrobot-boards.md): four motors on an ESP32-S3 and up to 24 V, but no plugs for encoders.
- **Heavier than about 5 kg, or 24 V:** wheels with a [driver inside](../motors/waveshare-ddsm115.md), or [single strong drivers](../motor-drivers/dc-motor-driver.md) and a [microcontroller](../../guides/choose-an-mcu-and-firmware-stack.md).

## Sources

1. [Yahboom: ROS robot control board V4.0](https://www.yahboom.store/products/ros-driver-board), figures in its pictures, accessed 2026-12-29
2. [Yahboom: introduction to the board V4.0](https://github.com/YahboomTechnology/ROS-robot-expansion-board/blob/main/1.Expansion%20board%20STM32%20driver/1.%20Expansion%20Board%20Introduction/1.Expansion%20Board%20Introduction_V4.0.pdf), accessed 2026-12-29
3. [Yahboom: Micro ROS control board](https://www.yahboom.store/products/microros-board), figures in its pictures, accessed 2026-12-29
4. [Yahboom: lessons for the MicroROS board](https://github.com/YahboomTechnology/MicroROS-Board), accessed 2026-12-29
5. [Yahboom: 4-channel motor driver, introduction and commands](https://github.com/YahboomTechnology/4-Channel-Motor-Drive-Module), with [its shop page](https://www.yahboom.store/products/quad-md-module), accessed 2026-12-29
6. [MECAMATE: Yahboom's program V3.5.1 in the folder `tmp`, a version of their own, and notes in French](https://github.com/dirennoukpo/MECAMATE-YB-ERF01-V3.0), accessed 2026-12-29
7. [OHHO OmniBot: its node for the Yahboom board](https://github.com/ohho-robotics/ohho-omnibot/blob/main/omnibot-ros2/omnibot_driver/scripts/yahboom_controller_node.py), accessed 2026-12-29
8. [Waveshare: ugv_base_general, the program for the General Driver](https://github.com/waveshareteam/ugv_base_general), accessed 2026-12-29
9. [bolt: another program for the V3.0 board](https://github.com/jmanuelc87/bolt), no licence, accessed 2026-12-29
10. [Yahboom: lesson on the motors of the ROS board](https://github.com/YahboomTechnology/ROS-robot-expansion-board/tree/main/1.Expansion%20board%20STM32%20driver), accessed 2026-12-29
11. [Yahboom: lesson on CAN](https://github.com/YahboomTechnology/ROS-robot-expansion-board/blob/main/1.Expansion%20board%20STM32%20driver/7.%20CAN%20bus%20communication/7.%20CAN%20bus%20communication.pdf), accessed 2026-12-29
12. [Yahboom: introduction to the board V3.0](https://github.com/YahboomTechnology/ROS-robot-expansion-board/blob/main/1.Expansion%20board%20STM32%20driver/1.%20Expansion%20Board%20Introduction/1.%20Expansion%20Board%20Introduction_V3.0.pdf), accessed 2026-12-29
13. [RosRobotControllerLite: a copy of Hiwonder's program for the RRC Lite, changed by its owner](https://github.com/whsMCU/RosRobotControllerLite), no licence, accessed 2026-12-29
