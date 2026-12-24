---
type: part
name: NVIDIA Jetson Orin and Thor
summary: Small computers with an NVIDIA graphics chip for running networks on the robot, from the Orin Nano Super (8 GB, 25 W) to the AGX Thor (128 GB, 130 W), which costs about fourteen times as much; after the price rise of July 2026 some cost twice what older parts lists say.
tags: [ros2, edge-ai, nvidia-gpu, jetson]
keywords: [nvidia, orin-nano, orin-nano-super, orin-nx, agx-orin, agx-thor, t4000, cuda, tensorrt, isaac-ros, jetpack]
kind: gpu-module
alternatives: [raspberry-pi]
evidence: researched
last_verified: 2026-12-23
---

# NVIDIA Jetson Orin and Thor

An ARM computer and an NVIDIA graphics chip that share one memory. Take one when a camera, a map or a learned policy needs CUDA on the robot
itself. If a cable or good WiFi to a PC will do, a PC with a graphics card is stronger for the money.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Memory (GB) | AI speed (TOPS) | Cores | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jetson Orin Nano Super kit | NVIDIA | 8 | 67 | 6 | 7-25 | — | — | — | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$399](https://developer.nvidia.com/embedded/faq), 2026-12-23 | [2026-12-23](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | This price holds since the rise of 22 July 2026; older parts lists give a much lower one |
| Jetson Orin NX 16 GB module | NVIDIA | 16 | 157 | 8 | 10-40 | — | — | — | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$999](https://developer.nvidia.com/embedded/faq), 2026-12-23 | [2026-12-23](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | — |
| reComputer Super J4012 | Seeed Studio | 16 | — | — | — | 12-19 | 1,110 | 130 × 120 × 66 | USB, ethernet | [$1,449](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html), 2026-12-23 | [2026-12-23](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html) | — |
| reComputer Robotics J4012 | Seeed Studio | 16 | — | — | — | 19-54 | — | — | ethernet | [$1,599](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), 2026-12-23 | [2026-12-23](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html) | Two network ports |
| Jetson AGX Orin 64 GB kit | NVIDIA | 64 | 275 | 12 | 15-60 | — | — | — | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$3,499](https://developer.nvidia.com/embedded/faq), 2026-12-23 | [2026-12-23](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | — |
| Jetson AGX Thor kit | NVIDIA | 128 | — | 14 | 40-130 | — | — | — | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$5,499](https://developer.nvidia.com/embedded/faq), 2026-12-23 | [2026-12-23](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) | NVIDIA gives 2,070 TFLOPS, counted another way than the TOPS of the Orins |
<!-- models:end -->

## Which one

| Figure | Orin Nano Super kit | Orin NX 16 GB | AGX Orin 64 GB kit | AGX Thor kit |
|---|---|---|---|---|
| Dearer since July 2026 (computed) | by 60 % [1][4] | the module by 67 % [1][4] | by 75 % [1][4] | by 57 % [1][4] |
| Speed of the memory | 102 GB/s [5] | 102 GB/s [5] | 205 GB/s [5] | 273 GB/s [6] |
| Video encoder | **none** [5] | yes [5] | yes [5] | yes, two [6] |
| Runs | one depth or detector network, a small policy (ACT) | the same with SLAM and Nav2 beside it | small vision-language policies | large ones, humanoids |

## Using it

- **JetPack 7.2** brings Ubuntu 24.04 to Orin and Thor [7], so ROS 2 Jazzy installs without containers. Many boxes ship with JetPack 6
  and must be flashed first.
- **Memory decides, not TOPS.** Processor and graphics share it. Add up what must run together: cameras, map, planner, policy.
- **Turn networks into TensorRT** before you judge the speed: [TensorRT](../../robot-learning/frameworks/tensorrt.md) and
  [jetson-containers](../../software/ros2/jetson-containers.md).
- **From a robot battery:** Seeed's reComputer Robotics J4012 takes a robot battery directly and has two network ports [3]. The Super J4012 is a box with the same module [2]. A bare kit wants its
  own converter.

## Traps

- **Old parts lists are wrong.** NVIDIA raised its prices by up to 101 % on 22 July 2026 [4]. Check every list from before that.
- **No encoder in the Orin Nano.** Sending video costs one or two of its six cores [5].
- **Common video tools do not find the encoder** of the bigger Orins. Use GStreamer with NVIDIA's plug-ins.
- **A kit is for development.** NVIDIA gives it one year of warranty and no promise that it stays on sale; a product needs the module [1].
- **Full speed needs the right power mode and a fan.** Out of the box it often runs in a slower one.

## Alternatives

- [Raspberry Pi 5](raspberry-pi.md): half the price for robots that think on a PC.
- **A mini PC with an NVIDIA laptop chip:** more memory for a policy, but 100 W and more.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [NVIDIA: Jetson FAQ, list prices and warranty](https://developer.nvidia.com/embedded/faq), accessed 2026-12-23
2. [Seeed: reComputer Super J4012](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html), accessed 2026-12-23
3. [Seeed: reComputer Robotics J4012](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), accessed 2026-12-23
4. [CNX Software: NVIDIA raises Jetson prices, 2026-07-22](https://www.cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101/), accessed 2026-12-23
5. [NVIDIA: Jetson Orin family table](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/), accessed 2026-12-23
6. [NVIDIA: Jetson Thor](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/), accessed 2026-12-23
7. [NVIDIA: JetPack](https://developer.nvidia.com/embedded/jetpack), accessed 2026-12-23
