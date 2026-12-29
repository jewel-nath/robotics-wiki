---
type: part
name: Robot control boards of the kit makers
summary: "The boards that sit under a Raspberry Pi or Jetson in the robot cars of Yahboom and Hiwonder: four motors with encoders, servos, a motion sensor and 5 V for the computer on one card. Which battery each one bears, how much current a motor gets, what happens when the computer falls silent, how much of the program you get, and how they compare with Waveshare's General Driver."
tags: [ros2, micro-ros, raspberry-pi, jetson, beginner-friendly]
keywords: [robot-controller, expansion-board, ros-expansion-board, yahboom, rosmaster, rosmaster-lib, yb-erf01, yb-eet01, microros-board, stm32f103rct6, am2857, am2861, qmi8658b, icm20948, mpu9250, hiwonder, rrc-lite, miniros, ros-robot-control-board, stm32f407vet6, sa8870c, yx-4055, mpu6050, expansion-board-raspberry-pi-5, general-driver, motor-driver, encoder, mecanum, command-timeout, low-battery, raspberry-pi-5, 5v-5a, sbus, can]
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

| Model | Maker | Axes | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Supply (V) | Channels | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ROS robot control board V4.0 (YB-ERF01) | Yahboom | 9 | — | — | 48 | 256 | — | 12 | 4 | — | — | 46 | 85 × 56 | USB, UART, I2C, CAN, TTL bus, PWM, SBUS, quadrature encoder | [$79](https://www.yahboom.store/products/ros-driver-board), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/ros-driver-board) | For three lithium cells. The maker names no current for the motors, only their driver chips, four AM2857 (one picture says AM2861). STM32F103RCT6. Feeds a Raspberry Pi 5 over USB-C. Older versions have another motion sensor. With a small screen $84 |
| MicroROS control board (YB-EET01) | Yahboom | 6 | 2 | 240 | 512 | 4,096 | 2 | 6.5-12.6 | 4 | — | — | 33 | 85 × 56 | USB C, UART, PWM, quadrature encoder, Wi-Fi, bluetooth | [$63.99](https://www.yahboom.store/products/microros-board), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/microros-board) | Made for motors of 7.4 V. The maker names no current for them. Its micro-ROS program is given as a finished file, for ROS 2 Humble. No plug for bus servos and no CAN. Feeds a Raspberry Pi 5 over USB-C |
| RRC Lite | Hiwonder | 6 | — | 168 | 192 | 512 | — | 6-14 | 4 | — | — | 32 | 85 × 56 × 17 | USB, UART, I2C, TTL bus, PWM, quadrature encoder | [$39.99](https://www.hiwonder.com/products/rrc-lite), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/rrc-lite) | STM32F407VET6. Feeds a Raspberry Pi 5 with 5 A over USB-C. The maker names no current for the motors; by its circuit diagram the drivers hold each at about 2 A (computed). Its manual says 5 to 12.6 V |
| ROS robot control board | Hiwonder | 6 | — | 168 | 192 | 512 | — | 7-14 | 4 | 2 | 2.5 | 39.5 | 85 × 60 × 16 | USB, UART, I2C, CAN, TTL bus, PWM, SBUS, quadrature encoder | [$49.99](https://www.hiwonder.com/products/ros-robot-control), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/ros-robot-control) | STM32F407VET6. Supply by its own page; another page of the maker says 5 to 12.6 V and gives the current. V1.1 has a fuse of 2 A before each motor. CAN is on the board and switched off in the maker's program. 5 V, 5 A over USB-C. Up to V1.1 the motion sensor is an MPU6050, from V1.2 a QMI8658 |
| miniROS robot controller | Hiwonder | 6 | — | 168 | 192 | 512 | — | 6-14 | 4 | — | — | — | 78 × 39 | USB, UART, I2C, TTL bus, quadrature encoder | [$29.99](https://www.hiwonder.com/products/miniros), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/miniros) | STM32F407VET6. The lower board gives 5 V and passes the battery on. The maker names no current for either, and no Raspberry Pi 5. No plugs for hobby servos |
| Raspberry Pi 5 expansion board, model A | Hiwonder | — | — | — | — | — | — | 5-12 | 4 | — | — | 31 | 65 × 65 | UART, I2C, TTL bus, PWM | [$39.99](https://www.hiwonder.com/products/expansion-board-for-raspberry-pi-5), 2026-12-29 | [2026-12-29](https://wiki.hiwonder.com/projects/Raspberry-Pi-5-Expansion-Board/en/latest/docs/1_Raspberry_Pi_Expansion_Board_Introduction.html) | Choose without the heat sink. Feeds the Pi; the maker names no current. Model B has a motion sensor and six plugs for bus servos, C a motion sensor and eleven for hobby servos, both without motors, at the same price |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above. Nobody here has had these boards on the bench.

## Which one

| You build | Take | Why, and what to know |
|---|---|---|
| A small rover with **two** driven wheels | Waveshare's [General Driver](espressif-esp32.md#the-general-driver-for-robots) | less than half the price, its program is open under GPL-3.0, and it stops by itself when the computer falls silent [8] |
| **Four** encoder motors of 12 V, with a Raspberry Pi 5 or a Jetson | Yahboom's ROS robot control board | CAN, four PWM servos, 5 V with 5 A. Dear, and [it needs a guard of yours](#when-the-computer-falls-silent) |
| Four small motors of 7.4 V, and ROS 2 without a computer on the robot | Yahboom's MicroROS board | it is a ROS 2 node over Wi-Fi as it comes [3]. Its program is closed. How such a car behaves: [Yahboom's micro-ROS cars](../../robots/yahboom-microros-cars.md) |
| Four motors, and you have a microcontroller already | Yahboom's [4-channel module](../motor-drivers/dc-motor-driver.md) | the same work for the wheels alone, for a fifth of the price of the ROS board. Hiwonder's is cheaper still |
| **Four** encoder motors of up to about 2 A, for little money, and a program that you may read | **Hiwonder's RRC Lite** | half the price of Yahboom's, 5 V with 5 A for a Raspberry Pi 5, circuit diagram and program published. No CAN, no plug for a remote control. [It needs the same guard](#when-the-computer-falls-silent) |
| The same with a remote control (SBUS), a small screen or Bluetooth | Hiwonder's ROS robot control board | a little dearer. **Do not buy it for CAN:** the parts are there, the program for them is not |
| The same with the smallest footprint, or many bus servos | Hiwonder's miniROS | the cheapest of the three. Nobody promises 5 A for a Raspberry Pi 5 |
| Hobby servos and bus servos straight on a Raspberry Pi | Hiwonder's expansion board for the Pi 5 | model A for an arm, B for a humanoid or a hexapod, C for a dog with hobby servos. Its motor plugs have two pins, so nothing counts the wheels |

## Which battery

Lithium-ion cells in a row, full at 4.2 V and empty at 3.0 V each (computed). "24 V" means six cells or eight LiFePO4 cells: **none of these boards bears either.**

| Board | Takes | 2 cells, 6.0 to 8.4 V | 3 cells, 9.0 to 12.6 V | 4 cells, 12.0 to 16.8 V |
|---|---|---|---|---|
| Yahboom ROS board | "12 V" [1] | not promised | **yes, the one it is made for** | **no.** An older program of it stops the motors above 13.0 V [6] |
| Yahboom MicroROS | 6.5 to 12.6 V [3] | yes, down to 3.25 V a cell | full it just fits. The motors it is made for want 7.4 V, so limit their PWM | no |
| Hiwonder RRC Lite | 6 to 14 V says the shop, 5 to 12.6 V its manual [14] | yes | yes | no |
| Hiwonder ROS board | 7 to 14 V says its page [15], 5 to 12.6 V another page of the maker [16] | down to 3.5 V a cell | yes | no |
| Hiwonder miniROS | 6 to 14 V | yes | yes | no |
| Hiwonder's board for the Pi 5 | 5 to 12 V | yes | **not when full:** 12.6 V is over its 12 | no |
| Waveshare General Driver | 7 to 13 V | down to 3.5 V a cell | yes | no |
| Yahboom 4-channel module | 5 to 12 V. The shop itself asks for a 12.6 V pack with its 520 motors [5] | yes | yes | no |

**A braking motor lifts the voltage.** Three full cells leave Yahboom's ROS board 0.4 V until its own guard cuts in.

## When the computer falls silent

A program that hangs, a pulled USB cable, a Raspberry Pi that restarts: does the robot stop?

| Board | What happens | How we know |
|---|---|---|
| Waveshare General Driver | **it stops after 3 seconds.** A command changes that time, until the next power-off: send it at every start | read in the maker's program for it, as of 2025-11-28 [8] |
| Yahboom ROS board | **it drives on with the last speed.** Nothing in the program looks at the time of the last order, and the chip's own watchdog is switched off (`ENABLE_IWDG 0`) | read in Yahboom's program V3.5.1 for the V3.0 board, in a copy that another team published and had added to; the parts named here are as in their first copy [6]. **Boards V4.0 have a newer one, V4.1.0, which we could not open.** Assume the same until you have tried |
| Yahboom MicroROS | not known for the program it comes with. **In the maker's lesson one single order makes the car drive, and only a second one with zeros stops it** [4]. Expect that it drives on | the finished program is closed; the lesson prints its own code, without a time limit |
| **Hiwonder RRC Lite** | **it drives on with the last speed.** An order sets the wanted speed, and only another order changes it. The chip's own watchdog is on, but it notices only when the board's own program hangs, not when the computer does | read, not tried: in the source of August 2025 that lies beside the file "Factory Firmware"; the finished file in both is the same, byte for byte [14] |
| **Hiwonder ROS board** | **the same,** and without a watchdog | read, not tried: in the program of its lessons 15 and 16 on talking with the computer, V1.2. The factory program is there only as a finished file [15] |
| Hiwonder miniROS | **not known.** The one program of its lessons that takes orders from a computer is made for a gamepad: 0.1 seconds after the last word of the gamepad it stops all motors, so it would also stop what a computer has ordered | read, not tried: lesson 10 [17]. We found no factory program for it: ask Hiwonder what is on the board |
| Yahboom 4-channel module | the maker's list of commands names no time limit [5] | |

- **Try it first:** wheels off the floor, drive slowly, pull the USB cable.
- **Then guard it.** The node that talks to the board must send zero when no order came for half a second, as [OHHO OmniBot's](../../robots/ohho-omnibot.md) does for its gamepad [7]. **Do not copy that node as it is:** for orders on `cmd_vel` it has no such limit and repeats the last one ten times a second. That does not help when the computer itself hangs or the cable comes out. For that you need a
  [switch that cuts the motors' power](../power/emergency-stop.md).
- **Hiwonder's own ROS 2 node does not guard either:** that of the [MentorPi](../../robots/hiwonder-mentorpi.md) passes each order on `cmd_vel` to the board and never asks how old the last one is. Only when it ends in good order does it send zero [18].
- **A remote control on Yahboom's SBUS plug** is handled better: the program stops when the receiver reports a lost signal [6]. It does not notice when the receiver itself falls silent, for example when its plug comes out.

## What Yahboom's ROS board does by itself

From the program V3.5.1 for V3.0 boards [6]. For V4.0 we could not read it:

- **It locks itself when the battery is empty:** under 9.6 V for about 2 seconds it brakes, beeps and takes no more orders. Above 13.0 V the same. **Only a restart brings it back.** A robot that stands and beeps, with a computer that still runs, is this and no fault. A team that uses the board found the same with their
  own limit of 8.5 V [6].
- **The other way round, a pack of three cells is not saved:** between 6.5 and 8.5 V the guard is left out, so that a pack of two cells can be used. A tired pack that falls there quickly is emptied to the end. Take a pack with a [BMS](../power/bms.md).
- **It must know its car.** The wheel sums for mecanum, four wheels and steering are on the board, and the setting is kept when the power is off. The same team had a robot that turned the wrong way, because the board was set to mecanum wheels, and nothing in the data showed it [6].

## Hiwonder's three boards

They are one design in three sizes, with the same chip and nearly the same program. Read in the maker's circuit diagrams and programs [14][15][17].

| What | ROS robot control board | RRC Lite | miniROS |
|---|---|---|---|
| Motor drivers | four YX-4055, 2 A all day and 2.5 A at the peak [16]; on V1.1 a fuse of 2 A before each | four SA8870C, held at **about 2 A** (computed from the diagram, 5 V and 0.25 Ω, with the rule of the sister chip [13]) | the same as the Lite; the shop calls them SA8339 |
| Motors with encoders | 4 | 4 | 4 |
| Bus servos, old language | 2 plugs | 2 plugs | 4 plugs |
| Hobby servos | 4, with 5 V | 4, with 5 V or the battery by a jumper | none |
| Motion sensor | MPU6050 up to V1.1, QMI8658 from V1.2 | QMI8658 | QMI8658 on the diagram of V2.0; the shop and the manual say MPU6050 |
| 5 V for the computer | USB-C, 5 A | USB-C, 5 A, with the word that a Raspberry Pi 5 waits for | screw terminals, no current named |
| Gamepad, SBUS, Bluetooth, screen | all four | none | gamepad by USB |
| CAN | a transceiver on the board, and **switched off in the program** | no | no |
| To the computer | USB, 1,000,000 baud [18] | the same | the same |

- **2 A is the ceiling, not the plan.** A blocked 520 motor asks for 3 A and more: the driver then holds the current down, or a fuse opens. Good for cars up to a few kilograms.
- **The battery gets a beep and no more.** The Lite beeps under 6.3 V, about every 10 seconds, and drives on. That is 2.1 V a cell for a pack of three, far too late. Send it a higher limit at each start; the program has an order for that. In the programs we read for the other two the beep is off. Take a pack with a [BMS](../power/bms.md).
- **Tell it your motor.** The program knows four of Hiwonder's: 1:90, 1:45, 1:20 and 1:131. **The Lite's factory program starts with the 1:20 one,** and takes another type by an order, which your program must send at each start. For that motor its control works with the opposite sign, so a 520 motor may run off at full speed before the type is sent: our reading, not tried. Wheels off the floor. The programs we read for the other two start with 1:90 and have no such order: there you change the source.
- **The servo plugs speak only Hiwonder's old language** in the programs we read. [The new servos with a magnet](../motors/hiwonder-yahboom-bus-servo.md#which-language-each-one-speaks) stay silent on them. A picture on the page of the HTS-30HM shows it on the ROS board: that needs another program, which we did not find.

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

## Hiwonder's documents

1. **Start at [docs.hiwonder.com](https://docs.hiwonder.com/).** Under "Jetson" and "Raspberry Pi" is a list of all products. Some lead to pages in English, the boards lead to a page of the older site, and there the button "Tutorials" opens a folder on **Google Drive**.
2. **What lies there for each board:** a course in English as PDF files, the circuit diagram, data sheets, and the program as a project for Keil on Windows. On 2026-12-29 every file that we asked for came at once.
3. **The programs for the robots are on [GitHub](https://github.com/Hiwonder),** 51 repositories, most of them from 2026 and most with the MIT licence. They hold the side of the computer: ROS nodes, lessons, models. The program of the board itself is not there.
4. **The program of the board has no licence** that we found, only those of the parts by ST and others. You may read it; do not pass it on in a product.
5. **The shop has old tables.** Compare a figure that matters with the manual in the folder.

## Yahboom's documents

This holds for all of Yahboom's modules, not only for these boards.

1. **Start at `yahboom.net/study/` and the name of the product,** which the shop page links to. The lessons are there in English, as pages.
2. **The lessons are on GitHub too,** as PDF files, one repository for each product. Real files lie there seldom. Behind the button "Hardware", "Code" or "Annex" is a folder on **Google Drive**.
3. **Fetch what you need on the day you order.** On 2026-12-29 Google refused every file that we tried for the ROS board, "too many users have viewed or downloaded this file", for up to 24 hours.
4. **Circuit diagrams:** the ROS board has one for V1.0, V3.0 and V4.0, and a 3D model of V3.0. The folders of the MicroROS board hold none.
5. **No licence.** Of its 351 repositories 298 name none, and those with MIT are mostly small blocks for the micro:bit. Yahboom calls its code open source, but without a licence you may read it and not pass it on. In a product use your own program.

## Traps

- **5 A for everything on 5 V.** The round plug and the USB-C plug of the ROS board give 5 A together, says one picture in the shop; another promises 10 A in all [1]. Count with 5: a Raspberry Pi 5 with a camera and a lidar can take most of it.
- **The USB cable alone does not turn motors.** They need the battery [10].
- **The motor plug** of Yahboom's ROS, MicroROS and 4-channel boards is JST PH with six pins: motor plus, motor minus, ground, 3.3 V, encoder A, encoder B (read on the boards' photos). **Hiwonder's plug looks the same and has another order:** motor plus, 5 V, encoder A, encoder B, ground, motor minus [14]. A Yahboom motor on it, or the other way round, puts motor voltage where a signal belongs. Yahboom's 2-channel AT8236 board has encoder B before A, and so has its L-shaped 520 motor. Yahboom warns that a motor with another order can destroy the board [3]. Compare the letters before you plug in one of another maker.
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
13. [Shanghai Belling: SA8870A, data sheet with the current limit](https://atta.szlcsc.com/upload/public/pdf/source/20260522/78353DFCFF55E88961CBBA1B3C42617D.pdf), the sister of the SA8870C, accessed 2026-12-29
14. Hiwonder: RRC Lite, [folder with manual, circuit diagram V1.0, and in "Appendix" the factory program and its source](https://drive.google.com/drive/folders/1z6TAcHH-v3K-ZPH04aTxfE3NwCIeg-rl) and [shop page](https://www.hiwonder.com/products/rrc-lite), accessed 2026-12-29
15. Hiwonder: ROS robot control board, [folder with circuit diagram V1.1 and the program for V1.2](https://drive.google.com/drive/folders/1XBL2pdDXOVoiNNGgitFoBGrAt86nP8Ex) and [shop page](https://www.hiwonder.com/products/ros-robot-control), accessed 2026-12-29
16. [Hiwonder: tracked chassis, with a table of the ROS board in a picture](https://www.hiwonder.com/products/suspended-shock-absorbing-tracked-chassis), accessed 2026-12-29
17. Hiwonder: miniROS, [folder with circuit diagram V2.0 and programs](https://drive.google.com/drive/folders/1B6F8cOhpl6UabPCZsUSXW9ENp4fKS51j) and [shop page](https://www.hiwonder.com/products/miniros), accessed 2026-12-29
18. [Hiwonder: MentorPi-ROS, the nodes `odom_publisher` and `ros_robot_controller`](https://github.com/Hiwonder/MentorPi-ROS/tree/HEAD/driver), MIT, accessed 2026-12-29
