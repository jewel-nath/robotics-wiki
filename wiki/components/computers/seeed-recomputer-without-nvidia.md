---
type: part
name: Seeed reComputer without NVIDIA
summary: Seeed's boxes with a Rockchip chip or a Raspberry Pi and a Hailo inside - when one of them is the better computer for a robot than a Jetson and when it costs weeks, which networks run on it, whether ROS 2 installs, and which one fits the battery.
tags: [edge-ai, ros2, raspberry-pi]
keywords: [seeed, recomputer, rockchip, rk3576, rk3588, rknn, rknn-toolkit2, rkllm, npu, hailo, hailo-8, hef, armbian, cm5, compute-module-5, recomputer-rk, recomputer-r, r1000, r1100, r2000, r2100, r2130, r2135, r2136, r2200, r2235, recomputer-industrial, fanless, 24v, poe, box-pc]
kind: mini-pc
alternatives: [rockchip-boards, ai-accelerator, seeed-recomputer, raspberry-pi, mini-pc, nvidia-jetson-orin]
evidence: researched
last_verified: 2026-12-29
---

# Seeed reComputer without NVIDIA

Seeed also builds boxes without a [Jetson](nvidia-jetson-orin.md): **RK** ones with a chip of Rockchip, and **R** ones with a [Raspberry Pi](raspberry-pi.md) and a Hailo-8 beside it. The dearest one below costs less than the
cheapest Jetson box, the cheapest about a quarter of it (computed). Both have a small chip for neural networks, an **NPU**, that finds things in pictures. None runs CUDA, so most programs written for a Jetson do not start here.

Which box of the whole family fits your battery, cameras and motors: [the tables with all of them](seeed-recomputer.md#which-box).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Memory (GB) | AI speed (TOPS) | Cores | Clock (MHz) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| reComputer RK3576-30 | 8 | 6 | 8 | 2,200 | — | 9-19 | — | 122 × 92 × 54 | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, CAN, UART, I2C, SPI, GPIO | [$179.10](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html) | Two network ports of 1 Gbit. No storage but a microSD card of 32 GB; one M.2 slot for an SSD or an accelerator. Up to two CAN signals without a transceiver, on the pin header. With a fan; a 12 V adapter comes with it. The price was 10 % off $199. With 4 GB (RK3576-20) $143.10, with 16 GB (RK3576-40) $309 on 2026-12-29 |
| reComputer RK3588-30 | 8 | 6 | 8 | 2,400 | — | 9-19 | — | 122 × 92 × 54 | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, UART, I2C, SPI, GPIO | [$279](https://www.seeedstudio.com/reComputer-RK3588-30-p-6817.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-RK3588-30-p-6817.html) | Two network ports of 2.5 Gbit. No storage but a microSD card of 32 GB; two M.2 slots. No CAN, because its pin header brings out no pair of CAN pins; use a USB adapter. With a fan; a 12 V adapter comes with it. With 16 GB (RK3588-40) $349 on 2026-12-29 |
| reComputer Industrial RK3576-0864 | 8 | 6 | 8 | 2,200 | — | 9-36 | 745.7 | 131 × 94.5 × 56 | USB, ethernet, Wi-Fi, bluetooth, CAN, RS485, GPIO | [$339](https://www.seeedstudio.com/reComputer-Industrial-RK3576-0864-p-7015.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Industrial-RK3576-0864-p-7015.html) | Out of stock on 2026-12-29. Fanless, 60 °C only with moving air. One isolated CAN-FD bus, two RS485, two network ports, 64 GB of storage; a 12 V adapter comes with it. No camera plug but USB. One table on its page says 4 GB; its title, its manual and the page of its sister say 8 GB. With 4 and 32 GB (RK3576-0432) $299, out of stock too |
| reComputer AI R2130-12 | 8 | 26 | 4 | 2,400 | 5.9-16.2 | 5 | — | 95 × 63 × 45 | USB, ethernet, Wi-Fi, bluetooth | [$372.90](https://www.seeedstudio.com/reComputer-AI-R2130-12-p-6368.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-AI-R2130-12-p-6368.html) | Wants 5 V at 5 A over USB-C, so a battery needs a converter. With a fan. No power adapter and no memory card in the list of parts. Seeed measured 5.9 W at rest and 16.2 W at most. From the warehouse in the USA it cost $270.89 on 2026-12-29, 30 % off $386.99 in a clearance sale that ends on 2026-12-31. With 16 GB (R2140-12) $631.24 |
| reComputer AI Industrial R2136-12 | 8 | 26 | 4 | 2,400 | 2.4-24.2 | 9-36 | 688 | 130 × 93 × 55.5 | USB, ethernet, Wi-Fi, bluetooth | [$443](https://www.seeedstudio.com/reComputer-AI-Industrial-R2136-12-p-6956.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-AI-Industrial-R2136-12-p-6956.html) | Out of stock on 2026-12-29. A Raspberry Pi Compute Module 5 with 64 GB of storage. One network port, two USB, no CAN and no RS485. With a fan; a 12 V adapter comes with it, the WiFi antenna is extra. The power is what Seeed measured on the box before it, the discontinued AI Industrial R2135-12, at rest, and with the processor, not the Hailo, at full load and 1 A on USB. The 9 to 36 V are from the manual of that box |
| reComputer Industrial R2135-12 | 8 | 26 | 4 | 2,400 | — | 9-36 | 1,280 | 197.5 × 155 × 67.5 | USB, ethernet, Wi-Fi, bluetooth, CAN, RS232, RS485, GPIO | [$513.81](https://www.seeedstudio.com/reComputer-Industrial-R2135-12-p-6547.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Industrial-R2135-12-p-6547.html) | Fanless, IP40. Compute Module 5 with 32 GB of storage. Two isolated CAN-FD and two RS485 buses, one network port of 1 Gbit and one of 100 Mbit. A 12 V adapter and a WiFi antenna come with it. The price was 10 % off $570.90. Without the Hailo-8 (R2135-10) $510.40 on 2026-12-29 |
| reComputer Industrial R2235-12 | 8 | 26 | 4 | 2,400 | — | 9-36 | — | 197.5 × 155 × 67.5 | USB, ethernet, Wi-Fi, bluetooth, CAN, RS232, RS485, GPIO | [$636.90](https://www.seeedstudio.com/reComputer-Industrial-R2235-12-p-6654.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Industrial-R2235-12-p-6654.html) | Fanless, IP40, up to 50 °C. Compute Module 5 with 32 GB of storage. Five network ports of 1 Gbit, four of them give PoE to cameras, 12 W at most each, so up to 48 W more from the battery. A 19 V adapter and a WiFi antenna come with it. The size is from a picture on its page; no mass given |
<!-- models:end -->

## Better than a Jetson, or weeks of work?

Our own judgement, from what is written below.

| What the robot does | Take | Why |
|---|---|---|
| motors, lidar, SLAM, Nav2, no network on board | **a box without NVIDIA** | the processor does all of it, and a graphics chip would sleep. An RK3576 with 8 GB costs about as much as a bare Raspberry Pi 5 with 8 GB, and comes with case, fan and power adapter |
| the same, and finds people, things or poses in pictures | **a box without NVIDIA** | such networks are ready made for both NPUs, with examples |
| runs from a 24 V pack of 6 lithium-ion cells | **an Industrial or AI Industrial below** | none of Seeed's small Jetson boxes takes that pack ([why](seeed-recomputer.md#which-battery)) |
| a network of your own, made of unusual layers | a Jetson, unless you like such work | each network must be translated for the NPU on a PC first. A layer that it does not know means another network, or weeks |
| a small learned policy such as ACT | a Jetson, for now | it runs on an RK3588 in one project (below), but nobody we found says how fast |
| a ZED camera, Isaac ROS, GR00T, pi0.5, anything with CUDA | **only a Jetson** | it does not run here at all |
| cameras on GMSL2, or special ones on CSI | a Jetson | no box here has a GMSL2 plug. Seeed says that an RK3576 can read such cameras through an extra converter board on CSI [17], and you find the driver yourself. For CSI it names only common Raspberry Pi cameras [9][17] |

## Which networks run

| Network | Rockchip's NPU, 6 TOPS | Hailo-8, 26 TOPS |
|---|---|---|
| Finding things, poses, outlines: the YOLO family | yes [1] | yes [2] |
| Speech to text: Whisper | yes, the base model, faster than real time [1] | yes, tiny and base [22] |
| Language models, and those that read pictures | small ones, up to about 4 billion parameters on the RK3576 [2] | no: that needs the newer Hailo-10H [3] |
| ACT, SmolVLA | yes, in the program [IB-Robot](https://gitcode.com/openeuler/IB_Robot), which names the RK3588; no speed given [4] | we found nobody who runs one on a Hailo-8. On a Hailo-10H [half of an ACT](ai-accelerator.md#what-runs-on-them) |
| Diffusion Policy, pi0.5 | no, says the same program [4] | the same |
| Programs with CUDA or TensorRT | no | no |

**How fast:** YOLOv8s on pictures of 640 x 640 makes 38 a second on an RK3588 and 41 on an RK3576. Rockchip measured this with one core of the NPU, with small numbers (int8) and without the work before and after the network [1]. The RK3576 has two such cores and the RK3588 three [23].
The Hailo-8 makes 491, measured by Hailo on a PC with four PCIe lanes [22]. A Raspberry Pi gives it one lane; Seeed writes "over 200" for its AI R2130 [5].
**Do not compare 38 with 491:** the first is one core, the second the whole chip.
**The dearer RK3588 is no faster with one camera, but has one core more.** With several cameras that is at best 114 pictures a second against 82 (computed: three and two times one core; we found no measurement). Pay for it for that, its processor, four fast USB ports or the second M.2 slot.

**How a network gets onto the chip:**

- **Rockchip:** [RKNN-Toolkit2](https://github.com/airockchip/rknn-toolkit2) on a PC turns an ONNX file into an RKNN file. A small library on the box runs it [6]. Seeed has ready containers for the YOLO family [7].
- **Hailo:** Hailo's compiler on a PC turns ONNX into a HEF file [5]. **A file for the Hailo-8 does not run on a Hailo-10H,** nor the other way round [8].

A Hailo-8 card also fits into an RK box; Seeed shows how on the RK3576 [9]. There it takes the only slot for an SSD. Other cards, and whether one is worth it: [AI accelerators](ai-accelerator.md).

## Which Linux, and does ROS 2 install

State of 2026-12-29:

| Question | RK boxes | R boxes with a Raspberry Pi |
|---|---|---|
| Comes with | [Armbian](https://armbian.com/boards/recomputer-rk3588-devkit); the manual of June 2026 still shows it on Debian 12 [9] | the CM5 boxes: Raspberry Pi OS [19]. The AI R2130 has no storage, so you write the system on a card of your own first [5] |
| Kernel | Rockchip's own 6.1, with the driver of the NPU [6][10] | that of the Raspberry Pi |
| Who keeps it up to date | Armbian together with Seeed. For the RK3576 and RK3588 boxes stable images of November 2026. **For the Industrial RK3576 only rolling ones without a stable release, marked "Community", with one maintainer** [10] | Raspberry Pi. Seeed adds the [files for its own plugs](https://github.com/Seeed-Studio/seeed-linux-dtoverlays), last changed in December 2026 |
| Ubuntu 24.04, so **ROS 2 Jazzy with ready packages** | **no image.** Jazzy only in a container [10] | AI R2130: yes, with one file from Seeed after each fresh install [5]. The CM5 boxes: it installs, but Seeed warns that some plugs may stay dead [11] |
| Ubuntu 26.04, so **ROS 2 Lyrical with ready packages** [12] | **yes** [10] | not named by Seeed |

Seeed itself is not of one mind about the RK boxes: the shop writes "supported: Debian, Ubuntu" [16], one answer in its wiki says that only Debian is [17]. Armbian recommends two images for both, one with Ubuntu 26.04 and one with Debian 13 [10]; Seeed's manual of December 2026 for the Industrial RK3576 lists the same two systems [24].

**On an RK box take that image and choose one of two ways:**

1. **Lyrical** from ready packages, when all your drivers have it. Nav2, MoveIt, SLAM Toolbox and the RealSense camera do [13].
2. **Jazzy in a [container](../../software/ros2/docker.md)** for everything else.

**Watch the Python version.** Rockchip's Python library for the box ends at Python 3.12 [6]. Ubuntu 26.04 has 3.14 and Debian 13 has 3.13 [12], so a ROS 2 program in Python for Lyrical cannot load it. Jazzy's container is Ubuntu 24.04 with Python 3.12 and has room
for both. Rockchip's C library does not mind. Or run the detector as a program of its own in Python 3.12, as Seeed's manual shows for Debian 13 [24], and send its results to ROS 2. The first part is concluded from the version lists; we have not run it.
Hailo had the same trap: in 2024 its Python library ended at Python 3.11, and Jazzy has 3.12 [14]. For the Hailo-8 there are newer ones: users run it with 3.12 [26] and 3.13. The Hailo-10H is another matter: [with ROS 2 and Linux](ai-accelerator.md#with-ros-2-and-linux).

**On an R box** the Hailo is easiest on Raspberry Pi OS, for which Raspberry Pi's guide is written [3]. ROS 2 Jazzy then runs in a container too. On Ubuntu 24.04 you build Hailo's driver yourself, and driver and library must have the same version [14]. For a CM5 box Seeed's manual
has a script that adds the plugs to Ubuntu [15]. Test CAN and RS485 before you build the box into the robot.

## Which one

| The robot | Take |
|---|---|
| **small, 3 or 4 cells, wants the most for little money** | RK3576-30 |
| the same with several cameras on USB, or with an SSD and a Hailo card at once | RK3588-30 |
| **24 V, motors on CAN or RS485, at most a detector** | Industrial RK3576: one CAN-FD bus, 746 g, no fan. Out of stock on 2026-12-29 |
| 24 V, two CAN buses, must be bought now | Industrial R2135-12; it weighs 1.3 kg |
| watches with network cameras that take their power from the cable | Industrial R2235-12 |
| several cameras, a detector, the size of a hand, with a converter to 5 V | AI R2130-12 |
| 24 V and a light Hailo box, motors on USB adapters | AI Industrial R2136-12: 688 g. Out of stock on 2026-12-29 |

**Build it yourself?** A Raspberry Pi 5 with 8 GB and the AI HAT+ with the same 26 TOPS cost about a fifth less than an AI R2130 (computed), without a case, a cooler and the slot for an SSD.

## Traps

- **The plain RK boxes have no storage inside.** They start from a microSD card of 32 GB [16]. Put in an SSD and move the system there, or the card wears out.
- **"CAN" on the RK3576-30 is only a logic signal** on the 40-pin header. It needs a [transceiver](../communication/can.md) and a setting in Linux, and it shares its pins with other plugs [17]. The manual shows two of them [9], one answer of Seeed says one [17].
  **The RK3588-30 has none we could find:** no pair of CAN pins reaches its header [25]. Take a USB adapter. The Industrial RK3576, R2135 and R2235 have real, isolated buses.
- **No resistors at the ends of the CAN bus.** The R2135 has none built in [11]. Five of 120 ohm come with it [19]: one belongs at each end of the bus. The Industrial RK3576 has one inside that software can switch on, so do not add another there [24].
- **The two CAN buses of the R2135 share one SPI line** to the processor [18]. Test them with all your motors at full rate. We found no measurement.
- **The two CSI plugs of the plain RK boxes are inside.** On the RK3588 only the Raspberry Pi Camera Module 3 is confirmed, and Seeed says that other Raspberry Pi cameras do not simply work [17]. The manual of the RK3576 sets up two of the same, and names IMX219 and IMX477 as fitting too [9]. The R boxes list none at all, or, like the AI R2130, only those of the Raspberry Pi inside, and its pictures show no opening for a cable.
- **Every new RK3588 has the same password,** `root` and `1234` [17]; the Industrial RK3576 may too [24]. Change it before the robot goes on a network.
- **The R boxes have no power switch** [19]. Shut Linux down before you cut the battery. The AI R2130 has one.
- **The part that bridges a power cut (UPS) costs extra,** the first 200 pieces of the R2135 cannot take it [19], and the Industrial RK3576 never can ([Seeed](https://wiki.seeedstudio.com/recomputer_industrial_rk_faq/)). After a short cut a box with it may stay off until it has emptied itself [11].
- **"Without a fan" still wants moving air:** the Industrial RK3576 holds 60 °C only at 0.7 m/s [20]. IP40 keeps out wires, but no dust.
- **Prices jump.** Two of the seven were 10 % off on 2026-12-29, and the AI R2130 cost over a quarter less from the warehouse in the USA, in a sale that ends on 2026-12-31. The others cost 4 % more from there (computed). In March 2026 Seeed announced higher prices because modules and SSDs were in demand [19].

## Left out, or no longer sold

- **reComputer R1000 and R1100:** a Compute Module 4, so the slower processor of the Raspberry Pi 4, USB 2 only and no CAN. The R1126 costs nearly as much as the Industrial RK3576 [21]. Made to read meters in buildings.
- **reComputer Industrial R20:** the R21 without CAN, but with a third RS485 bus.
- **AI Industrial R2135-12:** discontinued; the R2136-12 with more storage follows it. Do not mix it up with the *Industrial* R2135-12 above, a larger box with CAN.
- **reTerminal DM,** a panel with a 10-inch screen and a CM4: the version with 8 GB is discontinued, the one with 4 GB was still sold on 2026-12-29. [When it makes sense](../microcontrollers/seeed-watcher-reterminal.md#reterminal-with-a-raspberry-pi-inside).
- **reComputer RK3576 Module:** the chip on a small board, for a circuit board of your own.

## Alternatives

- [Seeed's boxes with a Jetson](seeed-recomputer.md), as soon as CUDA is needed.
- [The same Rockchip chips on a bare board](rockchip-boards.md): a NanoPi M5 costs less, and its maker has Ubuntu 24.04 for it, so Jazzy installs without a container.
- [Boards with a Qualcomm chip](qualcomm-boards.md): Jazzy too, and one with CAN and a real-time microcontroller. [D-Robotics RDK](d-robotics-rdk.md): the maker's own guide to ACT.
- [Raspberry Pi 5](raspberry-pi.md), bare, with a converter and a case of your own.
- [A mini PC](mini-pc.md) with an Intel or AMD chip: Ubuntu 24.04 and Jazzy without any trick, but most want 19 V. A [LattePanda](lattepanda.md) is the same as a bare board for 12 V.
- [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [Seeed: Rockchip's own measurements for RK3576 and RK3588](https://sensecraft.seeed.cc/ai-lab/en/tutorials/rk/benchmark/computer-vision-model-benchmarks-on-rockchip-rk-platforms), accessed 2026-12-29
2. [Seeed: list of ready models for each chip](https://sensecraft.seeed.cc/ai-lab/en/models), accessed 2026-12-29
3. [Raspberry Pi documentation: AI software](https://www.raspberrypi.com/documentation/computers/ai.html), read in [its source](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/ai/getting-started.adoc), accessed 2026-12-29
4. [IB-Robot: which policy runs on which chip](https://gitcode.com/openeuler/IB_Robot/blob/master/src/inference_service/README.en.md), accessed 2026-12-29
5. [Seeed: getting started with the reComputer AI R2000](https://wiki.seeedstudio.com/r2000_series_getting_start/), accessed 2026-12-29
6. [Rockchip: RKNN-Toolkit2, version 2.5.0](https://github.com/airockchip/rknn-toolkit2) and [its library for the box](https://github.com/airockchip/rknn-toolkit2/tree/master/rknn-toolkit-lite2/packages), accessed 2026-12-29
7. [Seeed: YOLO11 on RK3576 and RK3588](https://sensecraft.seeed.cc/ai-lab/en/tutorials/rk/application/deploy-yolo11-on-recomputer-rk3576-and-rk3588), accessed 2026-12-29
8. [Seeed: choose the correct guide for an R box](https://sensecraft.seeed.cc/ai-lab/en/tutorials/r/getting-started/choose-r-series-device), accessed 2026-12-29
9. [Seeed: manual of the reComputer RK3576, 2026-06-18](https://files.seeedstudio.com/wiki/reComputer_RK/Documents/recomputer_rk3576/recomputer_rk3576_user_manual.pdf), accessed 2026-12-29
10. Armbian: images for the [RK3576](https://armbian.com/boards/recomputer-rk3576-devkit), the [RK3588](https://armbian.com/boards/recomputer-rk3588-devkit) and the [Industrial RK3576](https://armbian.com/boards/recomputer-rk3576-industrial), accessed 2026-12-29
11. [Seeed: questions about the reComputer Industrial R2x](https://wiki.seeedstudio.com/recomputer_industrial_r2x_faq/), accessed 2026-12-29
12. [ROS 2 Lyrical: supported platforms](https://github.com/ros2/ros2_documentation/blob/rolling/source/Releases/lyrical/supported-platforms.rst), accessed 2026-12-29
13. [ROS 2: packages for Ubuntu 26.04 on ARM](http://packages.ros.org/ros2/ubuntu/dists/resolute/main/binary-arm64/), accessed 2026-12-29
14. [Canonical: the Raspberry Pi AI kit on Ubuntu 24.04 (2024-08-21)](https://canonical.com/blog/hackers-guide-to-the-raspberry-pi-ai-kit-on-ubuntu), accessed 2026-12-29
15. [Seeed: manual of the reComputer Industrial R2100, section 3.26 (zip)](https://files.seeedstudio.com/wiki/00_AI_Sensing/reComputer_Industrial_R2/reComputer_Industrial_R2100_User_Mannual.zip), accessed 2026-12-29
16. Seeed: [reComputer RK3576-30](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html) and [RK3588-30](https://www.seeedstudio.com/reComputer-RK3588-30-p-6817.html), accessed 2026-12-29
17. [Seeed: questions about the reComputer RK](https://wiki.seeedstudio.com/recomputer_rk_faq/), accessed 2026-12-29
18. [Seeed: getting started with the reComputer Industrial R21, block diagram](https://wiki.seeedstudio.com/recomputer_industrial_R21xx_getting_start/), accessed 2026-12-29
19. Seeed: [reComputer Industrial R2135-12](https://www.seeedstudio.com/reComputer-Industrial-R2135-12-p-6547.html) and [R2235-12](https://www.seeedstudio.com/reComputer-Industrial-R2235-12-p-6654.html), accessed 2026-12-29
20. [Seeed: reComputer Industrial RK3576](https://www.seeedstudio.com/reComputer-Industrial-RK3576-0864-p-7015.html), accessed 2026-12-29
21. [Seeed: reComputer R1126-10](https://www.seeedstudio.com/reComputer-R1126-10-p-6963.html), accessed 2026-12-29
22. [Hailo: networks measured on the Hailo-8, finding objects](https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO8/HAILO8_object_detection.rst) and [speech](https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO8/HAILO8_automatic_speech_recognition.rst), accessed 2026-12-29
23. Rockchip: data sheets of the [RK3576, version 1.6](https://files.seeedstudio.com/wiki/reComputer_RK/Documents/recomputer_rk3576/RK3576_datasheet_V1.6.pdf) and the [RK3588, version 1.9](https://files.seeedstudio.com/wiki/reComputer_RK/Documents/recomputer_rk3588/Rockchip-RK3588-Datasheet-V1.9-20241212.pdf), accessed 2026-12-29
24. [Seeed: manual of the reComputer Industrial RK3576, 2026-12-15](https://files.seeedstudio.com/wiki/reComputer_RK/Documents/recomputer_industrial_rk3576/reComputer_Industrial_RK3576_User_Manual.pdf), accessed 2026-12-29
25. Seeed: [pin plan of the reComputer RK3588](https://files.seeedstudio.com/wiki/reComputer_RK/ai_lab/tutorials/rk3588/Interface%20Usage/rk3588-40pin-gpio-pinout-no-footer.png), compared with the [pins of the chip in the Linux of Armbian](https://github.com/armbian/linux-rockchip/blob/rk-6.1-rkr7.2/arch/arm64/boot/dts/rockchip/rk3588s-pinctrl.dtsi), accessed 2026-12-29
26. [A user: installer for a Hailo-8 with ROS 2 Jazzy and Python 3.12 on Ubuntu 24.04](https://github.com/SpiritualCreations42/pi5hailoubunturos), accessed 2026-12-30
