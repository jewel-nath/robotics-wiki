---
type: part
name: D-Robotics RDK
summary: Robot boards X5, S100, S100P and S600 with a chip of their own for neural networks - which one runs a detector, ACT or pi0, how a network gets onto it, and why its old ROS 2 is the first thing to look at.
tags: [edge-ai, ros2, lerobot]
keywords: [d-robotics, rdk, rdk-x5, rdk-x3, rdk-s100, rdk-s100p, rdk-s600, sunrise, horizon-robotics, bpu, tros, togetheros, hb-mapper, hbm, ubuntu-22-04, humble, act-policy, pi0, can-fd]
kind: single-board-computer
alternatives: [qualcomm-boards, rockchip-boards, nvidia-jetson-orin]
evidence: researched
last_verified: 2026-12-30
---

# D-Robotics RDK

Boards that their maker built for robots. Each has a **BPU**, a chip for neural networks, beside the usual processor, and comes with ROS 2 and ready programs for cameras, stereo depth and speech. There is no CUDA: a network
must be translated for the BPU first. **Their maker has its own guide to a learned robot policy,** from recording to the running arm.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Memory (GB) | AI speed (TOPS) | Cores | Clock (MHz) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| RDK X5, 4 GB | 4 | 10 | 8 | 1,500 | 5 | 85 × 56 × 20 | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, HDMI, CAN, UART, I2C, SPI, PWM, GPIO | [$130](https://www.dfrobot.com/product-2945.html), 2026-12-30 | [2026-12-30](https://www.dfrobot.com/product-2945.html) | On back order at this shop on 2026-12-30; Yahboom had it for $139. Wants 5 V at 5 A by USB-C. No storage but a microSD card. The size is from the shops |
| RDK X5, 8 GB | 8 | 10 | 8 | 1,500 | 5 | 85 × 56 × 20 | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, HDMI, CAN, UART, I2C, SPI, PWM, GPIO | [$190](https://www.dfrobot.com/product-2944.html), 2026-12-30 | [2026-12-30](https://www.dfrobot.com/product-2944.html) | Wants 5 V at 5 A by USB-C. No storage but a microSD card. The four USB sockets share one port of the chip. The size is from the shops |
| RDK S100 developer kit, 12 GB | 12 | 80 | 6 | 1,500 | 12-20 | 120 × 121 × 51 | USB, ethernet, HDMI, UART, I2C, SPI, PWM, GPIO | [$499](https://www.dfrobot.com/product-3167.html), 2026-12-30 | [2026-12-30](https://www.dfrobot.com/product-3167.html) | This is the version with the US plug. ROS 2 Humble on Ubuntu 22.04. CAN needs the MCU expansion board and CSI or GMSL cameras the camera expansion board, both extra. No Wi-Fi card. Storage of 64 GB, one M.2 slot for an SSD. Works from 0 to 45 °C |
| RDK S100P developer kit, 24 GB | 24 | 128 | 6 | 2,000 | 12-20 | 120 × 121 × 51 | USB, ethernet, HDMI, UART, I2C, SPI, PWM, GPIO | [$899](https://www.dfrobot.com/product-3153.html), 2026-12-30 | [2026-12-30](https://www.dfrobot.com/product-3153.html) | This is the version with the US plug. The same boards are extra as for the S100, and ROS 2 is Humble here too |
| RDK S600 developer kit, 32 GB | 32 | 560 | 18 | 2,000 | 12-28 | 140 × 123 × 78 | USB, ethernet, CSI, HDMI, CAN, UART | [$2,499](https://www.yahboom.store/products/rdk-s600), 2026-12-30 | [2026-12-30](https://developer.d-robotics.cc/rdk_s_doc/en/01_Quick_start/01_hardware_introduction/02_rdk_s600/01_rdk_s600_kit) | ROS 2 Jazzy. Nine CAN plugs, two network ports of 10 Gbit. Storage of 64 GB, an SSD is extra. Up to 16 A at its plug. With 64 GB of memory and 256 GB of storage $3,499 on 2026-12-30 |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| RDK X5, 4 GB; RDK X5, 8 GB | [STEP](https://archive.d-robotics.cc/downloads/hardware/rdk_x5/RDK_X5_LPDDR4_4266MHz_V1P0_pcb.stp) | 85 × 56 × 1.49 | 4 × Ø2.5, 58 × 48.99 apart, the first at (3.51, 3.5) | 16.18 above, 3 below | 2.28 past the left edge, 3.22 past the right edge, 1.22 past the lower edge |
<!-- models:end -->

## Which one

What to take is our own judgement, from what is written below.

| The robot | Take |
|---|---|
| finds things or poses with one or two cameras, for little money | **X5 with 8 GB** |
| two small arms with ACT, or a detector on many pictures | **S100** |
| the same with several networks in memory at once | S100P: twice the memory for nearly twice the price. More memory without CUDA for less: [a Qualcomm box](qualcomm-boards.md) |
| pi0 on the robot, 24 V battery of 6 cells | S600; it is new, so plan time for its faults |
| needs ROS 2 Jazzy or Lyrical | S600 only, or a [Qualcomm board](qualcomm-boards.md) |

**The older X3** is still sold: four slow cores and half the BPU. The X5 costs little more.

## Which ROS 2

| Board | System, newest one | ROS 2 |
|---|---|---|
| X5 | RDK OS 3.5.0 of April 2026, on Ubuntu 22.04 [1] | **Humble** |
| S100, S100P | V4.0.5 of 7 May 2026, on Ubuntu 22.04 with a real-time kernel 6.1 [2] | **Humble** |
| S600 | V5.1.1 of 23 October 2026, on Ubuntu 24.04 with a real-time kernel 6.1 [3] | Jazzy [4] |

**Humble gets no more repairs after May 2027** [5]. We found no plan for Ubuntu 24.04 on the X5 and S100. Drivers from the usual Humble packages install beside the maker's own, called TROS [6]. Jazzy would run in a
[container](../../software/ros2/docker.md), but we found nobody who has reached the BPU from there.
**Only D-Robotics keeps this Linux up to date.** We found no page at Armbian for these boards.

## What runs, and how fast

All measured by D-Robotics on the BPU alone, pictures of 640 x 640, with small numbers (int8). Work before and after the network comes on top.

| Network | X5 | S100 | S600 |
|---|---|---|---|
| YOLO26n, finds things | 11.6 ms; 104 a second at best [7] | 1.7 ms; 779 [8] | 0.8 ms; 6,023 [8] |
| YOLO26s | 20.9 ms; 53 [7] | 2.9 ms; 410 [8] | |
| ACT | the guide names the X5 beside the S100 but shows no result [9] | yes, one arm by the guide, two arms in a film [9]; two arms 50 movements in 46 ms [10] | one arm, one camera: 100 movements in 6.2 ms [11] |
| pi0 | no | no | yes, with one SO-100 arm and two cameras [12]; no speed given |

- **The 46 ms are on the S100's page, which gives them for 128 TOPS** [10]. That is the figure of the S100P, so an S100 may need longer.
- **S100P:** for YOLO26 the list is empty [8]. An older network, YOLO11n, takes 1.2 ms there, 1,156 a second at best [17].
- **To compare:** an Orin Nano Super with JetPack 7.2 runs YOLO26n in 3.8 ms with FP16 and 3.2 ms with int8, measured by Ultralytics [18]. Another tester and another program, so read it as a rough guide.
- **The small numbers cost accuracy:** YOLO26n finds about a tenth less on an X5 than before the translation, and nearly a third less among small things (mAP 0.319 to 0.284, small ones 0.107 to 0.075) [7]. Test with your own pictures.
- **From network to robot is far.** One owner of an X5 measured 87 pictures a second for YOLOv8n alone, and [4 to 5 for his whole program](https://forum.d-robotics.cc/t/topic/33827) in Python with camera and web page. D-Robotics answered that turning the colours with OpenCV eats the time, and to use C++ or TROS, which copy nothing.

## How a network gets onto it

1. Export it as ONNX. For the X5 with opset 11 at most [13].
2. Translate it on a PC with Linux and an x86 chip. For YOLO on an X5, `format="rdk"` in Ultralytics does it, with the package `rdkx5-yolo-mapper`, which wants Python 3.10 [13]. The S boards have a toolchain of their own in Docker.
3. Give it some hundred of your own pictures, by which it chooses its small numbers.
4. Copy the file to the board. **A file for one board does not run on another** [13].

The documents are in English, but some pages exist in Chinese only. For ACT follow [RDK LeRobot Tools](https://github.com/D-Robotics/rdk_LeRobot_tools). **The guide for the S100 wants D-Robotics' own old copy of LeRobot and its old data format v2.1; that for the S600 wants LeRobot 0.5.2 and v3.0** [9][11]. Recordings of today's LeRobot do not fit the S100's guide. Ultralytics' YOLO is under the AGPL: a product that is not open needs its paid licence.

## Power, plugs, cameras

| Board | Supply | Lithium-ion pack that fits full and empty (computed with 4.2 and 3.0 V a cell) |
|---|---|---|
| X5 | 5 V, 5 A by USB-C [14] | none: put a [converter](../power/voltage-converter.md) to 5 V before it |
| S100, S100P | 12 to 20 V; 70 W in usual work, 150 W at the most [15] | 4 cells, just: they are empty at 12 V |
| S600 | 12 to 28 V, up to 16 A [16] | 4, 5 and **6 cells**. Not 8 LiFePO4 cells: 29.2 V when full |

- **CAN:** the X5 has one real CAN-FD bus: chip with transceiver on the board, a switch for the resistor at its end, a small plug with three pins (SH1.0), and Linux drives it by SocketCAN [19]. The S100 has five buses, but only on the MCU expansion board, which costs extra [15]. The S600 has nine on two plugs, and switches for the resistors at their ends [16].
- **Real-time cores:** the S boards carry Cortex-R52 cores that run FreeRTOS beside Linux [15][16]. An X5 has none: leave the motors to a [microcontroller](../microcontrollers/README.md).
- **CSI cameras:** the X5 names the common Raspberry Pi sensors IMX219 and IMX477 [14]. An S100 needs the camera expansion board for any CSI or GMSL2 camera [15]. The S600 reads depth cameras on GMSL2 too, among them the RealSense D405g and D457 and Orbbec's Gemini 305g, with its system of October 2026 [3].
- **Video:** the X5 has a chip for H.264 and H.265 up to 4K at 60 pictures a second ([DFRobot](https://www.dfrobot.com/product-2944.html)), which a Raspberry Pi 5 and an Orin Nano lack.

## Traps

- **"80 TOPS" is not 80 of NVIDIA's.** Compare only measured networks. Many layers of an unusual network run on the processor instead, and then it is slow.
- **The four USB sockets of an X5 share one port of the chip.** D-Robotics itself limits the bandwidth of each camera, because the first one takes all of it ([its guide](https://github.com/D-Robotics/rdk_LeRobot_tools/blob/main/README.md#unable-to-use-two-usb-cameras)).
- **Never plug a CSI cable while an X5 has power:** it can destroy the camera [14].
- **Switch on the S board first, then devices with a supply of their own.** The other way round, current flows back and the board goes into protection [15].
- **Everybody knows the password** of an S600: `sunrise` for user `sunrise` [3]. Change it before the robot goes on a network.
- **Old guides lie at an old address.** Since 10 June 2026 only the [new resource center](https://developer.d-robotics.cc/rdk_x_doc/en/RDK) is kept up to date.

## Alternatives

- [Qualcomm's boards](qualcomm-boards.md): Ubuntu 24.04 and Jazzy, and one of them has a real-time chip and CAN too.
- [Rockchip boards](rockchip-boards.md): a NanoPi M5 costs less than an X5 and has Jazzy, but a slower chip for networks.
- [A Jetson](nvidia-jetson-orin.md): everything with CUDA, and most robot policies without translation.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [D-Robotics: versions of the X system](https://developer.d-robotics.cc/rdk_x_doc/en/Release_Note/release_note), accessed 2026-12-30
2. [D-Robotics: S100 system V4.0.5 of 2026-05-07](https://d-robotics.github.io/rdk_doc/en/rdk_s/Release_Note/v4_0_5_260507), accessed 2026-12-30
3. [D-Robotics: S600 system V5.1.1](https://developer.d-robotics.cc/rdk_s_doc/en/Release_Note/s600/v5_1_1), accessed 2026-12-30
4. [D-Robotics: versions of TROS](https://developer.d-robotics.cc/tros_doc/en/quick_start/changelog), accessed 2026-12-30
5. [ROS 2: list of distributions](https://docs.ros.org/en/lyrical/Releases.html), accessed 2026-12-30
6. [D-Robotics: questions about TROS and ROS](https://d-robotics.github.io/rdk_s_doc/en/FAQ/tros_ros), accessed 2026-12-30
7. [D-Robotics model zoo: YOLO26 measured on the X5](https://github.com/D-Robotics/rdk_model_zoo/blob/rdk_x5/samples/vision/ultralytics_yolo26/evaluator/README.md), accessed 2026-12-30
8. [D-Robotics model zoo: YOLO26 measured on S100 and S600](https://github.com/D-Robotics/rdk_model_zoo/blob/rdk_s/samples/vision/ultralytics_yolo26/evaluator/README.md), accessed 2026-12-30
9. [RDK LeRobot Tools](https://github.com/D-Robotics/rdk_LeRobot_tools), accessed 2026-12-30
10. [D-Robotics: what others built with the S100](https://d-robotics.github.io/rdk_s_doc/en/Application_case/intro), accessed 2026-12-30
11. [RDK LeRobot Tools: ACT on the S600](https://github.com/D-Robotics/rdk_LeRobot_tools/blob/s600/models/act/README.md), accessed 2026-12-30
12. [RDK LeRobot Tools: pi0 on the S600](https://github.com/D-Robotics/rdk_LeRobot_tools/blob/s600/models/pi0/README.md), accessed 2026-12-30
13. [Ultralytics: export for the RDK X5](https://docs.ultralytics.com/integrations/rdk/), accessed 2026-12-30
14. [D-Robotics: hardware of the X5](https://developer.d-robotics.cc/rdk_x_doc/en/Quick_start/hardware_introduction/rdk_x5), accessed 2026-12-30
15. [D-Robotics: hardware of the S100](https://developer.d-robotics.cc/rdk_s_doc/en/01_Quick_start/01_hardware_introduction/01_rdk_s100/01_rdk_s100_kit), accessed 2026-12-30
16. [D-Robotics: hardware of the S600](https://developer.d-robotics.cc/rdk_s_doc/en/01_Quick_start/01_hardware_introduction/02_rdk_s600/01_rdk_s600_kit), accessed 2026-12-30
17. [D-Robotics model zoo: older YOLO networks measured on S100P and S600](https://github.com/D-Robotics/rdk_model_zoo/blob/rdk_s/samples/vision/ultralytics_yolo/evaluator/README.md), accessed 2026-12-30
18. [Ultralytics: YOLO on NVIDIA Jetson, with measurements](https://docs.ultralytics.com/guides/nvidia-jetson/), accessed 2026-12-30
19. [D-Robotics: CAN on the X5](https://developer.d-robotics.cc/rdk_x_doc/en/Advanced_development/hardware_development/rdk_x5/can), accessed 2026-12-30
