---
type: part
name: Qualcomm boards
summary: "Arduino UNO Q and VENTUNO Q, RUBIK Pi 3, Radxa Dragon Q6A and Q8B and one ready box for robots: which of them run ROS 2 Jazzy from ready packages, which can use their chip for neural networks, what fits a battery, and the faults that owners report."
tags: [edge-ai, ros2, arduino]
keywords: [qualcomm, dragonwing, snapdragon, hexagon, qnn, qairt, ai-hub, arduino-uno-q, arduino-ventuno-q, ventuno-q, uno-q, rubik-pi-3, rb3-gen-2, dragon-q6a, dragon-q8b, airbox-q900, qrb2210, qcs6490, qcs8275, iq-8275, iq-9075, qcs9075, 8cx-gen-3, stm32h5, stm32u5, can-fd, photonvision]
kind: [single-board-computer, mini-pc]
alternatives: [nvidia-jetson-orin, d-robotics-rdk, rockchip-boards, raspberry-pi]
evidence: researched
last_verified: 2026-12-30
---

# Qualcomm boards

Chips made for phones, laptops and cars, now on robot boards. Their strong side is the system: **Canonical, the maker of Ubuntu, builds Ubuntu 24.04 for several of them, so ROS 2 Jazzy installs as on a PC.** Most have a chip for neural networks, the Hexagon NPU, but no CUDA.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Single-board computer**

| Model | Maker | Memory (GB) | AI speed (TOPS) | Cores | Clock (MHz) | Power (W) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNO Q, 2 GB (ABX00162) | Arduino | 2 | — | 4 | 2,000 | — | 7-24 | 68.58 × 53.34 | USB C, Wi-Fi, bluetooth, CAN, UART, I2C, SPI, PWM, analog, GPIO | [$59](https://store-usa.arduino.cc/products/uno-q), 2026-12-30 | [2026-12-30](https://docs.arduino.cc/hardware/uno-q) | The volts are those of its VIN pin; by USB-C 5 V at 3 A. Storage of 16 GB. One USB-C socket and no other plug, so a camera needs a hub with its own supply. ROS 2 only in a container. CAN without a transceiver |
| UNO Q, 4 GB (ABX00173) | Arduino | 4 | — | 4 | 2,000 | — | 7-24 | 68.58 × 53.34 | USB C, Wi-Fi, bluetooth, CAN, UART, I2C, SPI, PWM, analog, GPIO | [$79](https://store-usa.arduino.cc/products/uno-q-4gb), 2026-12-30 | [2026-12-30](https://docs.arduino.cc/hardware/uno-q) | Storage of 32 GB. The rest as for the one with 2 GB |
| VENTUNO Q, 16 GB (ABX00181) | Arduino | 16 | 40 | 8 | 2,350 | 5-37 | 7-24 | 160 × 100 × 25.8 | USB, USB C, ethernet, Wi-Fi, bluetooth, CSI, DSI, HDMI, CAN, UART, I2C, SPI, PWM, analog, GPIO | [$399](https://store-usa.arduino.cc/products/ventuno-q), 2026-12-30 | [2026-12-30](https://docs.arduino.cc/hardware/ventuno-q) | With heat sink and fan, storage of 64 GB. A full battery of 6 lithium-ion cells is over its 24 V. The power is what Arduino measured at 12 and 24 V, without USB devices of more than a camera and a headset. The data sheet allows the round plug only from 12 V. It cost $299 before the end of its first offer; on 2026-12-30 the shop added its 65 W supply and a cable for nothing. No CUDA |
| RUBIK Pi 3 | Thundercomm | 8 | 12 | 8 | — | — | 12 | 100 × 75 × 25 | USB, USB C, ethernet, Wi-Fi, bluetooth, CSI, HDMI, UART, I2C, SPI, PWM, GPIO | [$309](https://andymark.com/products/rubik-pi3-vision-bundle), 2026-12-30 | [2026-12-30](https://www.thundercomm.com/rubik-pi-3/en/docs/about-rubikpi) | Storage of 128 GB. Takes 12 V at 3 A over USB-C only, from a supply that speaks Power Delivery. The price is that of AndyMark's bundle with a cooler, in stock on 2026-12-30. Thundercomm's own shop asked $299 for the board and had none; it came out at $179 in January 2025. No CAN |
| Dragon Q6A, 6 GB | Radxa | 6 | 12 | 8 | — | — | 12 | 85 × 56 | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, HDMI, PCIE, UART, I2C, SPI, GPIO | [$198.95](https://ameridroid.com/products/radxa-dragon-q6a), 2026-12-30 | [2026-12-30](https://docs.radxa.com/en/dragon/q6a) | No storage on it. The shop of its maker's partner Arace had none on 2026-12-30, and lists it from $95. With 12 GB $249.95. No CAN |
| Dragon Q8B, 8 GB | Radxa | 8 | — | 8 | 3,000 | 6-35 | 12-20 | 100 × 75 | USB, USB C, ethernet, HDMI, PCIE, UART, I2C, SPI, GPIO | [$209](https://arace.tech/products/radxa-dragon-q8b), 2026-12-30 | [2026-12-30](https://dl.radxa.com/dragon/q8b/docs/rad-doc-0188_radxa_dragon_q8b_product_brief__1.2_g6b20932.pdf) | No storage, no Wi-Fi card, no heat sink, and it needs one with a fan; Radxa's own was sold out at this shop on 2026-12-30. No plug for a CSI camera, no CAN. The power is what CNX Software measured on one with 16 GB at the wall, at rest and in the first seconds of full load. With 4 GB $149, with 16 GB $329. Radxa gives 29 TOPS for all its chips together |

**Mini PC**

| Model | Maker | Memory (GB) | Cores | Clock (MHz) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| Fogwise AIRbox Q900, 36 GB | Radxa | 36 | 8 | 2,360 | 12 | 104 × 84 × 45 | USB, ethernet, HDMI, PCIE | [$849](https://arace.tech/products/fogwise-airbox-q900), 2026-12-30 | [2026-12-30](https://radxa.com/products/fogwise/airbox-q900) | To order ahead, sent within 30 days. Storage of 128 GB, two network ports of 2.5 Gbit, with a fan. Wants exactly 12 V, so a battery needs a converter. No camera plug but USB and network, no CAN. Radxa gives 200 TOPS, counted for networks with many zeros, so not comparable |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| UNO Q, 2 GB (ABX00162); UNO Q, 4 GB (ABX00173) | [STEP](https://github.com/arduino/docs-content/blob/main/content/hardware/uno/boards/uno-q/downloads/ABX00162-step.zip) |
| VENTUNO Q, 16 GB (ABX00181) | [STEP](https://github.com/arduino/docs-content/blob/main/content/hardware/ventuno/boards/ventuno-q/downloads/ABX00181-step.zip), the file in the zip has no ending, so name it .step first |
| Dragon Q6A, 6 GB | [STEP](https://dl.radxa.com/dragon/q6a/hw/radxa_dragon_q6a_3d_stp_v1.21.zip) |
| Dragon Q8B, 8 GB | [STEP](https://dl.radxa.com/dragon/q8b/hw/radxa_dragon_q8b_3d_stp_v1.30.zip) |
<!-- models:end -->

## Which one

Our own judgement.

| The robot | Take |
|---|---|
| ROS 2 Jazzy, a detector and motors on CAN, all on **one** board, 4 or 5 lithium-ion cells | **VENTUNO Q,** if you have time. Test it hard in its first days: [some boards are bad](#traps), and its CAN software is new. The proven way is any computer with a [USB-CAN adapter](../communication/can.md) |
| a small arm with SmolVLA, no CUDA | VENTUNO Q: [one builder shows how](#robot-policies) |
| several networks in memory at once, no CUDA | AIRbox Q900: 36 GB for less than any Jetson box with 16 GB |
| maps, MoveIt, logging, a depth camera on USB; no network on board | **Dragon Q8B:** 3.2 times as fast as a Raspberry Pi 5 on all cores (computed from one tester's Geekbench 6 [1]) |
| Raspberry Pi's size, cameras on CSI, a detector | RUBIK Pi 3, for Ubuntu that Canonical certifies; Dragon Q6A, where it is the one you can buy |
| a small robot that a PC steers, and Arduino shields | UNO Q with 4 GB. It has no NPU |

## Which Linux and which ROS 2

State of 2026-12-30.

| Board | System | ROS 2 |
|---|---|---|
| VENTUNO Q | Ubuntu 24.04 by Canonical with Arduino's packages [2]; Debian as a test version | **Jazzy, ready packages** [3] |
| RUBIK Pi 3 | Ubuntu 24.04, certified by Canonical, desktop and server [2]; Debian 13 | **Jazzy, ready packages,** with Qualcomm's robot packages [4] |
| AIRbox Q900 | Radxa's Ubuntu 24.04 [5] | **Jazzy, ready packages,** with Qualcomm's 70 and more [5] |
| Dragon Q6A | Radxa's Ubuntu 24.04 or 26.04 [6]; Armbian with Ubuntu 26.04 [7] | Radxa's guide shows only Humble in a container. On its Ubuntu 24.04 Jazzy's packages, on 26.04 Lyrical's should install (concluded, not tried) |
| Dragon Q8B | Radxa's Ubuntu 26.04 [8]; Armbian with Ubuntu 26.04 [9] | Lyrical by the same reasoning. Its [packages for ARM](http://packages.ros.org/ros2/ubuntu/dists/resolute/main/binary-arm64/) hold MoveIt, Nav2, SLAM Toolbox and the RealSense camera |
| UNO Q | Debian 13 by Arduino; [Armbian](https://www.armbian.com/boards/arduino-uno-q) with Ubuntu 26.04 | **on Arduino's system Jazzy only in a container** [10] |

- **Do not let a VENTUNO Q upgrade itself to Ubuntu 26.04.** It offered that by mistake. Arduino advises against it and tells who did it to flash 24.04 again [11].
- **On the VENTUNO Q install the sound library first:** Arduino's packages are newer than ROS wants, and its guide names the three to set back [3].
- **How long:** Radxa promises to make the Q6A until September 2035 at least [12], but the Q8B only until June 2029 [13]. It is a laptop's chip.

## How a network gets onto the NPU

1. **Ready made:** [Qualcomm AI Hub](https://aihub.qualcomm.com/models) has networks for each chip, to download without an account [14].
2. **Your own, in Qualcomm's cloud:** AI Hub translates it. This needs an account, and your network leaves the house [14].
3. **Your own, on your PC:** export ONNX and let ONNX Runtime with Qualcomm's part do it. Ultralytics' `format="qnn"` does that for YOLO and knows the VENTUNO Q's chip by its name `iq-8275` [15].

- **It takes whole numbers of 8 and 16 bits and FP16,** no FP32, and only pictures of a fixed size [16]. FP16 needs no pictures of your own to choose the small numbers [15], so an unusual network is less work here than on a Rockchip or Hailo chip (our own conclusion).
- **Versions must match.** A file made with a newer tool than the runtime on the board may not load; Arduino's ROS guide names the two it was tested with [17].
- **A file that was compiled for one chip runs on that kind only.** AI Hub's plain TFLite and ONNX files fit all of them [14].
- **NPU only with the maker's system:** on a Q8B with Armbian it failed, because Radxa's packages are missing there [18].

**How fast:** YOLOv7 on 640 x 640 takes 12.6 ms on the VENTUNO Q's NPU and 440 ms on its processor, measured by Arduino, the network alone [16]. That is with the NPU in its fastest mode ("burst"). **In the normal mode, which you get when you ask for nothing, the same network takes about 40 ms** [16].
Qualcomm's own measurements for YOLO11n at that size, with int8: 1.5 ms on the VENTUNO Q's chip, 4.5 ms on that of the RUBIK Pi 3 and the Q6A, 1.7 ms on that of the AIRbox Q900 [29]. [PhotonVision](https://docs.photonvision.org/en/latest/docs/objectDetection/rubik.html), the vision program of many school teams, runs YOLOv8 and YOLO11 on the RUBIK Pi 3.

### Robot policies

- **SmolVLA runs on a VENTUNO Q and moves an SO-101 arm** with two cameras: one builder's [guide with all steps](https://www.hackster.io/dmitrywat/run-vla-on-ventuno-q-bef924) of November 2026. It uses the free program [vla.cpp](https://github.com/VinRobotics/vla.cpp), whose makers measured 0.92 s for one pass on this board [30]. Its server dies at about one start in seven, so start it again.
- **ACT:** 14 ms on the chips of the VENTUNO Q and of the AIRbox Q900, one pass with pictures of 480 x 640, without small numbers, measured by Qualcomm [31]. We found nobody who shows it on an arm.
- **pi0.5:** 1.1 s for 50 movements on Qualcomm's IQ-9075 kit, which has the chip of the AIRbox Q900, measured by Qualcomm with a robot in a simulator [32]. On the VENTUNO Q pi0 and pi0.5 do not fit with vla.cpp [30].

## Power, CAN, cameras

| Board | Supply | Lithium-ion pack that fits full and empty (computed with 4.2 and 3.0 V a cell) |
|---|---|---|
| VENTUNO Q | 7 to 24 V at the screw terminal, USB-C from 9 V [19] | **4 or 5 cells,** at the screw terminal. 3 cells start it too, but Arduino strongly advises 12 V or more when the NPU and USB devices work [21]. Not 6: 25.2 V when full |
| UNO Q | 7 to 24 V at the pin VIN, or 5 V by USB-C [20] | the same |
| Dragon Q8B | 12 to 20 V at a small plug, or USB-C with 20 V [13] | 4 cells, just: they are empty at 12 V |
| RUBIK Pi 3, Dragon Q6A, AIRbox Q900 | 12 V | none without a [converter](../power/voltage-converter.md). The RUBIK Pi 3 wants USB-C with Power Delivery |

- **What they draw:** the VENTUNO Q 7.4 W at rest and 9.6 W while it finds objects, on average, with peaks to 33 W at 12 V [21]. The Q8B 6 W at rest, 28 to 29 W at full load [18].
- **CAN:** the VENTUNO Q has one real CAN-FD bus on a screw terminal, with the resistor for the end of the bus already on it, and four more signals that need a [transceiver](../communication/can.md) [21]. The microcontroller drives them, not Linux, so a ROS 2 driver for SocketCAN does not simply work: a sketch of yours passes the messages on. **Arduino's library for it knows this board only since version 1.1.0 of 29 October 2026** [33], and in that version `write()` waits for ever when no other device answers on the bus; the repair of 17 December is in no release yet [34]. We found nobody who shows motors on it. The UNO Q has one signal without a transceiver. The others have none.
- **CSI cameras:** the VENTUNO Q has three plugs, and **only the IMX577 works** [22]. The RUBIK Pi 3 takes Raspberry Pi's Camera Module 2 and 3 and the HQ one, not the wide ones, and the Module 3 without autofocus [23]. The Q6A has three plugs and five cameras on its list [24]. The Q8B has none.
- **RealSense D400 cameras** work on the VENTUNO Q with ROS 2, by Arduino's [guide](https://docs.arduino.cc/tutorials/ventuno-q/ros2-perception-rgbd-cam/).
- **Video:** all of them have an encoder for H.264 and H.265, the UNO Q too. On the Q6A Radxa's guide for Ubuntu 24.04 still lets the processor do it.

## Traps

- **Dragon Q6A: the firmware must fit the system.** That for Ubuntu 26.04 does not start 24.04, and the other way round [6]. Look before you flash.
- **Some VENTUNO Q lose their USB-A sockets and Wi-Fi at some starts.** At least seven owners report it between October and December 2026, with several kernels of Ubuntu and with Debian, and some call their board defective [25][26]. Others have no trouble. Arduino has named no cause. It asks for its own 65 W supply, for a fresh system, and sends you to the shop if that does not help. For one owner another supply was the cure, for others not. **Start it twenty times from cold in the first week,** on the supply of your robot, and send it back if a socket goes missing.
- **An SSD in the VENTUNO Q** may be missing after a cold start; Arduino names a setting as a first help, and it does not help everybody. Its engineer puts the fault down to the kernel of the Ubuntu image: with the Debian image, a test version since November 2026, most of these SSDs work, but not all [27].
- **The UNO Q has one USB-C socket for everything.** Camera and lidar need a hub, and the hub its own 5 V supply [10]. On a battery robot that is a converter more.
- **A full Q8B can cut out.** One tester made it draw 50 W and switch off with a heavy calculation [1]. A buyer of one with 16 GB saw it switch off in a test of ten minutes, at about 70 °C ([Arace](https://arace.tech/products/radxa-dragon-q8b)). Fit a heat sink with a fan. They cost extra, and Radxa's own one was sold out on 2026-12-30.
- **"200 TOPS" of the Q900** counts networks with many zeros [28]. Do not compare it with the 157 of an Orin NX.
- **AI Hub and QNN change every few weeks.** Write down the versions that work, and keep the files.

## Left out

- **Qualcomm's own kits** RB3 Gen 2, IQ-8275 and IQ-9075: for firms. Arduino's shop lists the last two without a price and not for sale. The same chips are in the boards above.
- **Radxa RoboX D9M:** Linux with ROS 2, real-time cores, EtherCAT, six CAN-FD buses and 12 to 48 V on 100 x 100 mm. No Qualcomm chip, and only announced: "coming soon" on 2026-12-30 ([Radxa](https://radxa.com/products/robotics-controllers/robox-d9m/)). Look again.
- **Seeed reComputer Q601** with a QCS6490: drawings are on GitHub, but we found no page that sells it.

## Alternatives

- [Jetson](nvidia-jetson-orin.md): an Orin Nano Super kit costs as much as a VENTUNO Q. It has half the memory and no real-time microcontroller, but CUDA, and nearly every robot policy starts there.
- [D-Robotics RDK](d-robotics-rdk.md): ACT and pi0 by the maker's own guide, but ROS 2 Humble on the affordable ones. The X5 has a CAN bus that Linux drives itself.
- [Rockchip boards](rockchip-boards.md): cheaper.
- [LattePanda](lattepanda.md): an Intel chip, so every Linux program runs.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [bret.dk: Radxa Dragon Q8B measured beside other boards](https://bret.dk/radxa-dragon-q8b-a-laptop-cosplaying-as-an-sbc/), accessed 2026-12-30
2. [Canonical: Ubuntu for Qualcomm boards](https://ubuntu.com/download/qualcomm-iot), accessed 2026-12-30
3. [Arduino: ROS 2 on the VENTUNO Q](https://docs.arduino.cc/tutorials/ventuno-q/getting-started-ros2/), accessed 2026-12-30
4. [Thundercomm: robot programs on the RUBIK Pi 3](https://github.com/rubikpi-ai/documentation/blob/main/docs-en/docs/rubik-pi-3-user-manual/1.0.0-u/7.Application%20Development%20and%20Execution%20Guide/4.Robotics-Sample-Applications/Robotics%20Sample%20Applications.md), accessed 2026-12-30
5. Radxa: [ROS 2 on the AIRbox Q900](https://docs.radxa.com/en/fogwise/airbox-q900/app-dev/ros-dev/ros2-dev/qir-sdk) and [its system](https://docs.radxa.com/en/fogwise/airbox-q900/download), accessed 2026-12-30
6. [Radxa: systems for the Dragon Q6A](https://docs.radxa.com/en/dragon/q6a/download), accessed 2026-12-30
7. [Armbian: Dragon Q6A](https://www.armbian.com/boards/radxa-dragon-q6a), accessed 2026-12-30
8. [Radxa: systems for the Dragon Q8B](https://docs.radxa.com/en/dragon/q8b/download), accessed 2026-12-30
9. [Armbian: Dragon Q8B](https://www.armbian.com/boards/radxa-dragon-q8b), accessed 2026-12-30
10. [Arduino: ROS 2 on the UNO Q](https://docs.arduino.cc/tutorials/uno-q/ros2-setup/), accessed 2026-12-30
11. [Arduino forum: Ubuntu updates on the VENTUNO Q](https://forum.arduino.cc/t/ubuntu-updates-on-ventuno-q/1461632), accessed 2026-12-30
12. [Radxa: Dragon Q6A product brief](https://dl.radxa.com/q6a/docs/rad-doc-0150_radxa_dragon_q6a_product_brief__revision_1.5_gbc16bac.pdf), accessed 2026-12-30
13. [Radxa: Dragon Q8B product brief](https://dl.radxa.com/dragon/q8b/docs/rad-doc-0188_radxa_dragon_q8b_product_brief__1.2_g6b20932.pdf), accessed 2026-12-30
14. [Arduino: Qualcomm AI Hub on the VENTUNO Q](https://docs.arduino.cc/tutorials/ventuno-q/getting-started-qc-ai-hub/), accessed 2026-12-30
15. [Ultralytics: export for Qualcomm's NPU](https://docs.ultralytics.com/integrations/qnn/), accessed 2026-12-30
16. [Arduino: the NPU of the VENTUNO Q, with measurements](https://docs.arduino.cc/tutorials/ventuno-q/npu-guide/), accessed 2026-12-30
17. [Arduino: Qualcomm's robot packages on the VENTUNO Q](https://docs.arduino.cc/tutorials/ventuno-q/getting-started-sdk/), accessed 2026-12-30
18. [CNX Software: Radxa Dragon Q8B reviewed](https://www.cnx-software.com/2026/11/30/radxa-dragon-q8b-review-a-qualcomm-snapdragon-8cx-gen-3-sbc-tested-with-armbian-ubuntu-26-04/), accessed 2026-12-30
19. [Arduino: power of the VENTUNO Q](https://github.com/arduino/docs-content/blob/main/content/hardware/ventuno/boards/ventuno-q/tutorials/first-steps/power-specifications/content.md), accessed 2026-12-30
20. [Arduino: power of the UNO Q](https://docs.arduino.cc/tutorials/uno-q/power-specification/), accessed 2026-12-30
21. [Arduino: VENTUNO Q data sheet](https://github.com/arduino/docs-content/blob/main/content/hardware/ventuno/boards/ventuno-q/datasheet/en-datasheet.md), accessed 2026-12-30
22. [Arduino: CSI cameras on the VENTUNO Q](https://docs.arduino.cc/tutorials/ventuno-q/mipi-csi-camera/), accessed 2026-12-30
23. [Thundercomm: CSI cameras on the RUBIK Pi 3](https://github.com/rubikpi-ai/documentation/blob/main/docs-en/docs/rubik-pi-3-user-manual/1.0.0-u/4.peripherals-and-interfaces/2.csi.md), accessed 2026-12-30
24. [Radxa: CSI cameras on the Dragon Q6A](https://docs.radxa.com/en/dragon/q6a/hardware-use/mipi-csi), accessed 2026-12-30
25. [Arduino forum: USB-A and Wi-Fi often do not work after a start](https://forum.arduino.cc/t/usb-a-ports-and-wi-fi-often-dont-work-after-boot/1463160), accessed 2026-12-30
26. [Arduino forum: USB-A and Wi-Fi problem](https://forum.arduino.cc/t/usb-a-and-wifi-problem/1473087), accessed 2026-12-30
27. [Arduino forum: SSD and other issues](https://forum.arduino.cc/t/issues-with-ventuno-q-m-2-tmp-app-lab/1460599), accessed 2026-12-30
28. [CNX Software: AIRbox Q900](https://www.cnx-software.com/2025/09/30/fogwise-airbox-q900-599-qualcomm-iq-9075-ai-box-delivers-up-to-200-tops-of-ai-performance/), accessed 2026-12-30
29. [Qualcomm: YOLO11 measured on its chips](https://huggingface.co/qualcomm/YOLOv11-Detection), accessed 2026-12-30
30. [vla.cpp: SmolVLA measured on the VENTUNO Q (2026-11-21)](https://github.com/VinRobotics/vla.cpp/pull/87), accessed 2026-12-30
31. [Qualcomm: ACT measured on its chips](https://huggingface.co/qualcomm/ACT), accessed 2026-12-30
32. [Qualcomm: pi0.5 on the IQ-9075 kit (2026-07-29)](https://dragonwingdocs.qualcomm.com/tutorials/pi05-vla-on-dragonwing-npu), accessed 2026-12-30
33. [Arduino: its core for Zephyr, versions](https://github.com/arduino/ArduinoCore-zephyr/releases), accessed 2026-12-30
34. [Arduino: CAN waits for ever when the bus is not connected, issue 814](https://github.com/arduino/ArduinoCore-zephyr/issues/814), accessed 2026-12-30
