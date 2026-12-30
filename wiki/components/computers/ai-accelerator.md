---
type: part
name: Hailo and other accelerators for a Raspberry Pi, a Rockchip board or a PC
summary: Cards, HATs and USB boxes that run neural networks for a computer you have - Hailo, DEEPX, Axera, MemryX, Axelera, Rockchip - which one for which board, which work with ROS 2, what they do not run, and when a Jetson or no card at all is the better buy.
tags: [edge-ai, raspberry-pi, ros2, computer-vision]
keywords: [ai-hat, ai-hat-plus, ai-hat-plus-2, ai-kit, hailo, hailo-8, hailo-8l, hailo-10h, hailort, hef, deepx, dx-m1, dx-m1m, dxnn, sixfab, axera, ax8850, ax650, llm-8850, ax-m1, axcl, pulsar2, memryx, mx3, axelera, metis, voyager, rk1820, rk1828, rknn3, ugen300, coral, edge-tpu, movidius, neural-compute-stick, npu, tops, m2-card, usb-accelerator, yolo, smolvla, act]
kind: ai-accelerator
alternatives: [nvidia-jetson-orin, rockchip-boards, d-robotics-rdk, qualcomm-boards]
evidence: researched
last_verified: 2026-12-30
---

# Hailo and other accelerators for a Raspberry Pi, a Rockchip board or a PC

A small chip that does one thing: it runs a neural network that somebody has translated for it, mostly to find things in pictures. The computer keeps its processor free for ROS 2. **It is no graphics card:** nothing with CUDA starts on it,
and a network that nobody has translated is work for you.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Memory (GB) | AI speed (TOPS) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AI HAT+, 13 TOPS | Raspberry Pi | — | 13 | — | — | — | — | PCIE | [$76.95](https://www.pishop.us/product/raspberry-pi-ai-hat-13-tops/), 2026-12-30 | [2026-12-30](https://datasheets.raspberrypi.com/ai-hat-plus/raspberry-pi-ai-hat-plus-product-brief.pdf) | Only for the Raspberry Pi 5, whose one PCIe port it takes. No memory of its own |
| AI HAT+, 26 TOPS | Raspberry Pi | — | 26 | — | — | — | — | PCIE | [$119.95](https://www.pishop.us/product/raspberry-pi-ai-hat-26-tops/), 2026-12-30 | [2026-12-30](https://datasheets.raspberrypi.com/ai-hat-plus/raspberry-pi-ai-hat-plus-product-brief.pdf) | Only for the Raspberry Pi 5, whose one PCIe port it takes. No memory of its own. Out of stock at this shop on 2026-12-24 and 2026-12-30 |
| AI HAT+ 2 | Raspberry Pi | 8 | 20 | — | — | — | — | PCIE | [$200](https://www.pishop.us/product/raspberry-pi-ai-hat-2/), 2026-12-30 | [2026-12-30](https://pip-assets.raspberrypi.com/categories/1319-raspberry-pi-ai-hat-2/documents/RP-009655-MM-3-raspberry-pi-ai-hat-plus-2-product-brief.pdf) | Only for the Raspberry Pi 5, whose one PCIe port it takes. The box says 40 TOPS, counted with INT4. The 20 are for INT8, which the others count with, and ASUS gives them for the same chip. $200 is the maker's list price too; it was $130 in January 2026. A heat sink comes with it |
| Sixfab AI HAT+ (S166) | Sixfab | 2 | 25 | 3 | — | — | 65 × 56.5 × 6.56 | PCIE | [$150](https://shop.sixfab.com/products/ai-hat-plus-raspberry-pi-5), 2026-12-30 | [2026-12-30](https://shop.sixfab.com/products/ai-hat-plus-raspberry-pi-5) | Only for the Raspberry Pi 5, not for a Compute Module 5 on its IO board. The power is the typical one of the chip. CE and FCC were still in progress on 2026-12-30 |
| DX-M1 AI Accelerator M.2 Module, 4 GB (DFR1252) | DFRobot | 4 | 25 | 2-5 | — | — | 80 × 22 × 4.1 | PCIE | [$139](https://www.dfrobot.com/product-3018.html), 2026-12-30 | [2026-12-30](https://www.dfrobot.com/product-3018.html) | M.2 2280, key M, chip by DEEPX. The official M.2 HAT+ of the Raspberry Pi is too short for it. No heat sink in the box. The shop names Ubuntu 20.04 and 22.04; DEEPX itself also names 24.04, 26.04 and Debian 12 and 13 |
| AICore DX-M1M | Radxa | — | 25 | up to 3 | — | — | 42 × 22 × 4.9 | PCIE | [$146.97](https://arace.tech/products/radxa-aicore-dx-m1m), 2026-12-30 | [2026-12-30](https://docs.radxa.com/en/aicore/dx-m1) | M.2 2242, key B+M. Its memory is not clear, 1 GB says Radxa, 2 GB says DEEPX of the DX-M1M. The size is from DEEPX. The DX-M1 with 4 GB costs less |
| AI-8850 LLM Acceleration M.2 Kit, 4 GB (AI-002-4G) | M5Stack | 4 | 24 | 7 | — | 30.8 | 65 × 58 × 12.7 | PCIE, USB C | [$185](https://shop.m5stack.com/products/ai-8850-llm-acceleration-m-2-kit-4gb-version-ax8850), 2026-12-30 | [2026-12-30](https://shop.m5stack.com/products/ai-8850-llm-acceleration-m-2-kit-4gb-version-ax8850) | Axera AX8850 on a card M.2 2242, key M, with a fan, and a HAT for it. The HAT wants USB Power Delivery of 9 V at 3 A or more, takes 9, 12 or 20 V, and gives the Pi 5 V at 4 A. The power is that of the card. The kit and the card with 8 GB are no longer made |
| Hailo-8 M.2 module, key M, 2242 (HM218B1C2HAE) | Hailo | — | 26 | — | — | — | — | PCIE | [$169](https://www.electromaker.io/shop/product/hailo-8-m2-key-m-2242-ai-acceleration-module), 2026-12-30 | [2026-12-30](https://www.electromaker.io/shop/product/hailo-8-m2-key-m-2242-ai-acceleration-module), a seller's figures | Out of stock on 2026-12-30, with 126 days to wait. The same price as key M 2280, B+M 2280 and A+E 2230. No memory of its own |
| Hailo-8L M.2 module, key B+M, 2280 (HM21LB1C2LAE) | Hailo | — | 13 | — | — | — | — | PCIE | [$85](https://www.electromaker.io/shop/product/hailo-8l-m2-key-bm-2280-ai-acceleration-module), 2026-12-30 | [2026-12-30](https://www.electromaker.io/shop/product/hailo-8l-m2-key-bm-2280-ai-acceleration-module) | Out of stock on 2026-12-30, with 126 days to wait. The TOPS are those that Raspberry Pi gives for the chip. No memory of its own |
| UGen300-USB-8G | ASUS | 8 | 20 | 2.5 | — | 150 | 105 × 50 × 18 | USB C | [$299.99](https://www.newegg.com/asus-s-ugen300-8gld4-tc-ai-accelerator/p/N82E16800949001), 2026-12-30 | [2026-12-30](https://www.asus.com/motherboards-components/ai-accelerator/ugen/ugen300-usb-8g/techspec/) | USB at 10 Gbit/s; a Raspberry Pi 5 has 5. The box says 40 TOPS, counted with INT4. The power is the typical one. We found nobody who shows it on a robot |
| UGen300-M2-8G | ASUS | 8 | 20 | 2.5 | — | 6 | 80 × 22 | PCIE | [$259.99](https://www.newegg.com/asus-ugen300-8gld4-m2-ai-module/p/N82E16800949002), 2026-12-30 | [2026-12-30](https://www.asus.com/motherboards-components/ai-accelerator/ugen/ugen300-m2-8g/techspec/) | M.2 2280, key M. The box says 40 TOPS, counted with INT4. The power is the typical one. Hailo's own card with 4 GB was $238.75 as a starter kit and out of stock at Electromaker on 2026-12-30, with 85 days to wait |
| MX3 M.2 module, 4 chips (MX3-2280-M-4-I) | MemryX | — | — | — | — | — | 80 × 22 | PCIE | [$232.72](https://www.electromaker.io/shop/product/4-chip-m2-module-22x80-mm-m-key), 2026-12-30 | [2026-12-30](https://developer.memryx.com/specs/M.2_datasheet.html) | M.2 2280, key M. 20 in stock. It was $149 when it came out. No TOPS here, because it counts with FP, 14 TFLOPS as it comes and 20 at most. A network must fit into the chips, 80 million weights of 4 bits. With a heat sink, which wants moving air. Not for language models |
| Embedded 110m with active cooling (AXE-BME20M1AM01A02) | Axelera AI | 1 | 214 | 3.5-9 | — | — | 80 × 22 | PCIE | [$301.95](https://store.axelera.ai/products/axelera-embedded-110m), 2026-12-30 | [2026-12-30](https://store.axelera.ai/products/axelera-embedded-110m) | Sold as Metis M.2 before. M.2 2280, key M; the cooler stands above it. The shop preselects the one without a cooler for $286.95, which its maker calls unfit for use as it is. The shop shows euros outside the USA. On a Raspberry Pi 5 the maker advises to hold the chip at 20 % |
| RK1828 AI Acceleration Module, 5 GB (DFR1263) | DFRobot | 5 | 20 | up to 29.4 | 12 | — | 81 × 25 × 21.75 | PCIE | [$249](https://www.dfrobot.com/product-3142.html), 2026-12-30 | [2026-12-30](https://www.dfrobot.com/product-3142.html) | M.2 2280, key B+M, and a cable for 12 V of its own. 13.6 W on average, 29.4 W at the peak with a model of 7 billion. Choose the module, not the kit with an RK3576 for $899. Radxa's RX-M1 with the same chip and 5 GB was $259 at Arace on 2026-12-30, with 2.5 GB $179 |
<!-- models:end -->

## Which one, or none

Our own judgement, from what is written below.

| You have | You want | Take |
|---|---|---|
| a Raspberry Pi 5 with time left | to find things with one camera | **none.** Its processor runs a small YOLO in 37 to 65 ms ([measured](../../guides/choose-a-camera-that-thinks.md#do-you-need-one-at-all)). Try that first |
| **a Raspberry Pi 5 busy with ROS 2** | **the same, poses or outlines, with ready files** | **AI HAT+ with 13 TOPS.** The cheapest, draws least, sits in Raspberry Pi's own camera programs, and most guides are written for it |
| a Raspberry Pi 5 | large detectors, two to four cameras, or the detector as a plain ROS 2 program in Python | a **DEEPX DX-M1:** DFRobot's card on a HAT for cards of 80 mm, or Sixfab's HAT, where the chip is on it already |
| a Raspberry Pi 5 | a language model that leaves the processor alone | **AI HAT+ 2.** In one test it wrote more slowly than the Pi's own processor, by a fifth to a half [1]. What you gain is a free processor and free memory. With a PC in reach, run the model there |
| a Rockchip board | a detector | **none.** The [chip has an NPU](rockchip-boards.md), and that is what you paid for. Too slow with several cameras? A DX-M1: DEEPX measures it on a ROCK 5B+ and an Orange Pi 5 Plus [2] |
| a board with an RK3588 or RK3576 | a language model of 4 to 8 billion parameters | an RK1828. It brings nothing for detectors [3], and wants 12 V and up to 29 W |
| a PC with an NVIDIA card | anything | none |
| a PC with an Intel chip | a detector | none at first: try OpenVINO on its graphics chip. Then a DX-M1, or for many cameras an Axelera |
| a laptop, or no free slot | a detector or a small language model | ASUS UGen300 on USB. It is dear, and we found nobody who shows it with ROS 2 |
| a network of your own with unusual layers | the least work | a MemryX MX3: no retraining and no sample pictures [16]. Or a Jetson |
| any of them | ACT, SmolVLA, a ZED camera, Isaac ROS | **a [Jetson](nvidia-jetson-orin.md)** |

**Count before you buy.** A Raspberry Pi 5 with 8 GB and an AI HAT+ 2 together cost nearly as much as a Jetson Orin Nano Super, which runs all this and robot policies too. With the small AI HAT+ they cost less than two thirds of it (computed from the prices in the lists). For a new robot with
a detector a [NanoPi M5](rockchip-boards.md) costs less than any Raspberry Pi with a card. So an added chip is for the computer you have.

## What runs on them

| Kind of network | Hailo-8, 8L | Hailo-10H | DEEPX DX-M1 | Axera AX8850 | MemryX MX3 | Rockchip RK1828 |
|---|---|---|---|---|---|---|
| **Find things, poses, outlines (YOLO)** | yes | yes | yes | yes | yes | yes, but no gain [3] |
| **Depth from one picture; from two** | yes; StereoNet [5] | yes; StereoNet [5] | yes; none in its list [6] | yes; yes [7] | yes; we found none | yes; RAFT-Stereo, 0.6 s for 240 x 160 in an example set for the smaller RK1820 [8] |
| **Speech to text (Whisper)** | [tiny, base](seeed-recomputer-without-nvidia.md#which-networks-run) | up to medium [10] | in a test version [9] | yes [7] | none in its list | yes |
| **Language models** | no | up to 4 billion in the list [10]; with 4 GB of memory only 1.5 ran [9] | up to 4 billion, in a test version; for all in early 2027 [9] | yes, small ones | no | up to 8 billion |
| **Memory of its own** | **none** | 4 or 8 GB | 4 GB; DX-M1M less | 4 GB | weights must fit into the chips | 5 GB |

**Robot policies: still nearly nothing.**

- **ACT on a Hailo-10H, by halves:** one builder has published an ACT for an SO-101 arm where the eyes of the network run on the Hailo and the rest on the Raspberry Pi's processor, because Hailo's compiler of that time did not translate the attention layers reliably [11]. They give no speed.
  Compare: the whole of ACT takes [0.9 s on the Pi's processor alone](../../guides/choose-a-robot-computer.md#how-fast-a-learned-policy-runs).
- **SmolVLA on Axera's chip:** Axera shows it with an SO-101 arm, with code and in Chinese [12]. It runs on a board whose main chip is an AX650N. We found no speed, and nobody who runs it on a card.
- On Hailo-8, DEEPX, MemryX, Axelera and the RK1828 we found none.

## How fast, and why TOPS say little

One seller, Sixfab, ran four of them in the same Raspberry Pi 5 with 8 GB in 2026 [13]. **It sells the DEEPX one,** but it also prints where that loses. Pictures a second at 640 x 640:

| Chip | TOPS by the box | YOLO26n, network alone | YOLOv8l, network alone | YOLOv8l, from a video file to a video file | Pi and card together, average, one picture at a time |
|---|---|---|---|---|---|
| Hailo-8L | 13 | 79 | 15 | 15 | 6.1 W |
| Hailo-8 | 26 | 97 | 20 | 20 | 6.5 W |
| Hailo-10H (AI HAT+ 2) | 40 with INT4 | 185 | 40 | **27** | 7.6 W |
| DEEPX DX-M1M | 25 | 180 | **82** | 22 | 7.5 W |

- **The Raspberry Pi is the brake.** With a small network all four end at 27 to 30 pictures a second, because the processor decodes, draws and encodes [13]. For one camera any of them is enough.
- **"40 TOPS" are 20.** The box counts INT4, the others INT8 [14].
- **No memory hurts.** Hailo prints 491 pictures a second for YOLOv8s on a Hailo-8 [5]. That network fits into the chip. A larger one does not, and has to be fetched in pieces over the Pi's one lane (concluded).
- **The maker's own figures** for YOLOv8s at 640 x 640: Hailo-8L 110, or 208 with eight pictures at a time; Hailo-10H 178 or 263, both in a PC with four lanes [5]; Axera 248, counted inside the card only [15]; MemryX 221 in a PC [16]. A Raspberry Pi has one lane.
- **DEEPX on a Raspberry Pi 5,** its own figures for YOLO26s: 179 a second in a stream, but 33 when one picture waits for the last [2].

## With ROS 2 and Linux

None of the makers has a ROS 2 package that we found. What others made:

| Chip | Systems its maker names | ROS 2 |
|---|---|---|
| **Hailo-8, 8L** | Raspberry Pi OS (Debian 13): `sudo apt install hailo-all` [17]. Ubuntu on a PC | **[hailo_tappas_ros2](https://github.com/kyrikakis/hailo_tappas_ros2):** a container with Jazzy for the Raspberry Pi 5, which wants exactly driver 4.20; one with Lyrical is in test. On Ubuntu 24.04 itself: [an installer](https://github.com/SpiritualCreations42/pi5hailoubunturos) by one user, with Jazzy and Python 3.12 |
| **Hailo-10H** | the same with `hailo-h10-all` [17] | Raspberry Pi's package is for Python 3.13 and Jazzy has 3.12. One builder's [bridge](https://github.com/legalaspro/hailo_ipc) runs the chip in a program of its own and passes the results on |
| **DEEPX** | Ubuntu 20.04 to 26.04, Debian 12 and 13, Python 3.8 to 3.14, x86 and ARM [6] | no node found. But its library loads in the Python of Jazzy and of Lyrical, so a node of your own is short (concluded, not run) |
| **Axera** | Raspberry Pi OS; a driver from M5Stack's package list [18] | none found |
| **MemryX** | Raspberry Pi OS, Ubuntu; Raspberry Pi 5, Orange Pi 5 Plus and Max, ROCK 5B [4] | none found. Its Python library wants 3.9 to 3.12, so Jazzy yes, Lyrical no |
| **Axelera** | Ubuntu 22.04 and 24.04, Debian 12 and 13; on a Raspberry Pi 5 in a container [19] | [a small example](https://github.com/jananikolovska/axelera_ros2_object_detector) by one user |
| **RK1828** | Linux on a board with an RK3588 or RK3576, no other [8] | none found |

**What the two branches of Hailo mean for you.** The newest HailoRT, version 5, knows only the Hailo-10H and 15. The Hailo-8 and 8L live on in a branch `hailo8` with version 4, last 4.24 of 2026 [20].

- **Whoever clones the repository or follows the newest guide gets the wrong one.** On Raspberry Pi OS take `hailo-all` for the AI HAT+ and `hailo-h10-all` for the AI HAT+ 2. The two cannot be on one system [17].
- **On Ubuntu** take version 4.24 from Hailo's Developer Zone, after a free registration. A user runs it on Ubuntu 26.04 with a Raspberry Pi 5 [21].
- **Driver, library, firmware and network file must match.** After `apt upgrade` a detector that ran yesterday may not start. Write the versions down, and hold them with `apt-mark hold` [17].
- **A new kernel can break the driver.** Hailo's driver 5.3 did not build on kernel 6.18 of the Raspberry Pi, and users had to put a mended one in [22].

## Your own network on the chip

Nearly every one needs a PC. The network goes in, mostly as ONNX, together with some pictures from your robot, and comes out as a file for this one chip.

| Chip | Tool, and where it runs | Account | Pictures needed |
|---|---|---|---|
| Hailo-8, 8L | Dataflow Compiler 3.x, Linux on x86, Python 3.10 to 3.12 [23] | **yes,** free | yes |
| Hailo-10H | Dataflow Compiler 5.x, the same. **A file for one does not run on the other** | **yes,** free | yes |
| DEEPX | DX-COM, `pip install dx-com`, Linux on x86, 16 GB of memory [24] | no | about 100 |
| Axera | Pulsar2, Linux, x86 or ARM; Ultralytics installs it [25] | no | yes |
| MemryX | its compiler, **on the Raspberry Pi too,** 8 GB advised [4] | no | **none** [16] |
| Axelera | Voyager SDK, Linux [26] | no | yes |
| RK1828 | RKNN3-Toolkit, not the RKNN-Toolkit2 of the RK3588 [8] | no | yes |

**The short way for a YOLO:** Ultralytics exports with one command for Hailo, DEEPX, Axera and Axelera: `yolo export model=best.pt format=deepx`. On Hailo use YOLO11 or YOLOv8 for poses and outlines: YOLO26 works there only for some tasks [23]. YOLO by Ultralytics is under AGPL.

## Traps

- **One PCIe port.** On a Raspberry Pi 5 the card takes the place of the SSD. Both together: a HAT with a switch, such as Seeed's [PCIe 3.0 to Dual M.2](https://files.seeedstudio.com/Bazaar/product_pdf/103110065.pdf), which takes Hailo cards only with key B+M. In Seeed's test the Hailo-8 then made 187 pictures a second, and 128 with the
  older HAT for PCIe 2.0 [27]. Or put the SSD on USB. A NanoPi M5 has one slot for a card or an SSD too.
- **Length and key.** The official M.2 HAT+ takes cards of 30 and 42 mm. A DX-M1, an MX3, an Axelera and an ASUS are 80 mm long.
- **PCIe 3 is off.** Only Raspberry Pi's own AI HATs switch it on. With every other card do it yourself: `dtparam=pciex1_gen=3` in `/boot/firmware/config.txt` [17].
- **Power.** The Pi, the card, a camera and a lidar want a [converter](../power/voltage-converter.md) that holds 5 V at 5 A. Axelera advises to hold its chip at 20 % on a Raspberry Pi 5, or programs crash [19]. M5Stack's kit has its own USB-C plug, and gives the Pi 4 A of the 5 A it wants.
- **Heat.** Under load the Hailo-10H reached 68 °C on an open bench [13]. Fit the heat sink from the box; in a closed body add moving air.
- **Bare Hailo cards are hard to get.** On 2026-12-30 a shop that sells from Mouser had none, with 126 days to wait. In April one person was asked for thousands of dollars [28]. The HATs and ASUS's versions were there.
- **Hailo has a new owner.** Microchip agreed to buy it in July 2026 [29]. The AI HAT+ 2 stays in production until 2036, says Raspberry Pi [14].
- **DEEPX's library is not free software.** Its licence is for owners of its chips only.

## Dead, or not for a new robot

- **Google Coral (Edge TPU):** many old tutorials name it. The USB stick is still sold, at Seeed for more than an AI HAT+ with 13 TOPS. But Google put its driver, library and Python package into the archive [30], and its site now shows another chip of the same name. A volunteer
  [keeps the library alive](https://github.com/feranick/libedgetpu), so an old robot can go on. Frigate, a program for cameras, no longer advises it for new systems [31]. **Take an AI HAT+ in its place.**
- **Intel Neural Compute Stick (Movidius):** last sold in 2022. OpenVINO dropped it after 2022.3 [32]. In its place: the graphics chip of the PC, or the UGen300 for a USB port.
- **Raspberry Pi AI Kit:** no longer made [17]. The AI HAT+ with 13 TOPS is the same chip.
- **Radxa AICore AX-M1,** Axera's chip without a HAT: sold out at Arace on 2026-12-30. **M5Stack's card with 8 GB:** discontinued; the kit with 4 GB follows.

## Alternatives

- [A box with a Hailo-8 inside](seeed-recomputer-without-nvidia.md), some for 24 V and with CAN.
- [A camera that thinks](../../guides/choose-a-camera-that-thinks.md): the network runs in the camera, and the PCIe port stays free.
- [D-Robotics RDK X5](d-robotics-rdk.md), [boards with a Qualcomm chip](qualcomm-boards.md): the NPU is on the board, and on the larger ones both makers show ACT.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [CNX Software: AI HAT+ 2 reviewed, beside the Pi's processor (2026-01-20)](https://www.cnx-software.com/2026/01/20/raspberry-pi-ai-hat-2-review-a-40-tops-ai-accelerator-tested-with-computer-vision-llm-and-vlm-workloads/), accessed 2026-12-30
2. [DEEPX: YOLO26 measured on six computers (2026-10-22)](https://deepx-ai.github.io/dx-all-suite/dx-benchmark/), accessed 2026-12-30
3. [CNX Software: RK1820 and RK1828, with Rockchip's figures (2025-12-30)](https://www.cnx-software.com/2025/12/30/rockchip-rk1820-rk1828-so-dimm-and-m-2-llm-vlm-ai-accelerator-modules-devkits-and-benchmarks/), accessed 2026-12-30
4. MemryX: [driver](https://developer.memryx.com/get_started/install_driver.html) and [tools](https://developer.memryx.com/get_started/install_tools.html), accessed 2026-12-30
5. Hailo's measured tables: finding objects on the [Hailo-8](https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO8/HAILO8_object_detection.rst), [8L](https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO8L/HAILO8L_object_detection.rst) and [10H](https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO10H/HAILO10H_object_detection.rst), and [stereo](https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO10H/HAILO10H_stereo_depth_estimation.rst), accessed 2026-12-30
6. DEEPX: [its software and the systems it runs on](https://github.com/DEEPX-AI/dx-all-suite) and [its list of networks](https://github.com/DEEPX-AI/dx-modelzoo/blob/main/MODEL_LICENSES.md), accessed 2026-12-30
7. [Axera: its networks, among them Depth-Anything-3, RAFT-stereo and Whisper](https://huggingface.co/AXERA-TECH), accessed 2026-12-30
8. [Rockchip: RKNN3 Model Zoo, supported platforms](https://github.com/airockchip/rknn3-model-zoo) and [RAFT-Stereo](https://github.com/airockchip/rknn3-model-zoo/tree/main/examples/RAFT-Stereo), accessed 2026-12-30
9. [Sixfab: language models and Whisper on a DX-M1 and a Hailo-10H (2026-12-11)](https://sixfab.com/blog/deepx-dx-m1-vs-hailo-10h-raspberry-pi-5-benchmark/), accessed 2026-12-30
10. [Hailo: language, picture and speech models for the Hailo-10H](https://github.com/hailo-ai/hailo_model_zoo_genai/blob/main/docs/MODELS.rst), accessed 2026-12-30
11. [D. Manajev: ACT for an SO-101 on a Raspberry Pi 5 with a Hailo-10H (2026-05-19)](https://huggingface.co/legalaspro/act_so101_auto_v1_hailo10h), accessed 2026-12-30
12. [Axera: SmolVLA on an AX650N with an SO-101 arm (2026-07-14)](https://github.com/AXERA-TECH/SmolVLA.AXERA), accessed 2026-12-30
13. [Sixfab: four AI HATs measured on one Raspberry Pi 5 (2026-07-13)](https://sixfab.com/blog/raspberry-pi-5-ai-hat-benchmark-deepx-vs-hailo/), accessed 2026-12-30
14. [Raspberry Pi: AI HAT+ 2 product brief, July 2026](https://pip-assets.raspberrypi.com/categories/1319-raspberry-pi-ai-hat-2/documents/RP-009655-MM-3-raspberry-pi-ai-hat-plus-2-product-brief.pdf) and [ASUS: UGen300 with the same chip](https://www.asus.com/motherboards-components/ai-accelerator/ugen/ugen300-usb-8g/techspec/), accessed 2026-12-30
15. [Radxa: the AX8850 measured](https://docs.radxa.com/en/aicore/ax-m1/benchmark), accessed 2026-12-30
16. [MemryX: networks measured on the MX3](https://developer.memryx.com/model_explorer/models.html), accessed 2026-12-30
17. Raspberry Pi documentation: [AI software](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/computers/ai/getting-started.adoc) and [AI HATs](https://github.com/raspberrypi/documentation/blob/master/documentation/asciidoc/accessories/ai-hat-plus/about.adoc), accessed 2026-12-30
18. [M5Stack: how to install the LLM-8850](https://docs.m5stack.com/en/compute/llm_8850_card/m5_llm_8850_software_install), accessed 2026-12-30
19. Axelera: [Embedded 110m](https://store.axelera.ai/products/axelera-embedded-110m) and [on a Raspberry Pi 5](https://docs.axelera.ai/docs/hardware/support/faqs/bring-up-raspberry-pi-5/), accessed 2026-12-30
20. Hailo: [HailoRT and its branches](https://github.com/hailo-ai/hailort) and [the releases of the driver](https://github.com/hailo-ai/hailort-drivers/releases), accessed 2026-12-30
21. [A user: HailoRT 4.24 with a Hailo-8 on Ubuntu 26.04 (2026-07-05)](https://community.hailo.ai/t/successful-hailort-4-24-test-on-raspberry-pi-5-with-ubuntu-26-04-and-hailo-8/19544), accessed 2026-12-30
22. [Users: the Hailo-10H on kernel 6.18 (2026-06-29)](https://community.hailo.ai/t/hailo-10h-working-on-kernel-6-18-34-rpi-5-using-pr-52-hailort-5-3-0/19511), accessed 2026-12-30
23. [Ultralytics: export for Hailo](https://docs.ultralytics.com/integrations/hailo), accessed 2026-12-30
24. [Ultralytics: export for DEEPX](https://docs.ultralytics.com/integrations/deepx), accessed 2026-12-30
25. [Ultralytics: export for Axera](https://docs.ultralytics.com/integrations/axera), accessed 2026-12-30
26. [Ultralytics: export for Axelera](https://docs.ultralytics.com/integrations/axelera), accessed 2026-12-30
27. [Core Electronics: Seeed's dual M.2 HAT, with Seeed's test](https://core-electronics.com.au/seeed-studio-pcie-3-0-to-dual-m-2-hat-for-raspberry-pi-5.html), accessed 2026-12-30
28. [Users: where to buy a Hailo-10H card (2026)](https://community.hailo.ai/t/where-to-buy-hailo-10h-m-2-pci-card/18853), accessed 2026-12-30
29. [Microchip: agreement to buy Hailo (2026-07-24)](https://ir.microchip.com/news-events/press-releases/detail/1406/microchip-technology-signs-definitive-agreement-to-acquire-hailo), accessed 2026-12-30
30. Google: [library](https://github.com/google-coral/libedgetpu), [Python package](https://github.com/google-coral/pycoral) and [driver](https://github.com/google/gasket-driver) of the Edge TPU, all archived, accessed 2026-12-30
31. [Frigate: recommended hardware](https://docs.frigate.video/frigate/hardware/), accessed 2026-12-30
32. [Intel: end of the Neural Compute Stick 2](https://www.intel.com/content/www/us/en/support/articles/000093181/boards-and-kits.html), accessed 2026-12-30
