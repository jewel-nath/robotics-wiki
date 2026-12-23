---
type: part
name: NVIDIA Jetson Orin and Thor
summary: Small computers with an NVIDIA graphics chip for running networks on the robot, from the $399 Orin Nano Super (8 GB, 25 W) to the $5,499 AGX Thor (128 GB, 130 W); after the price rise of July 2026 they cost up to twice what older parts lists say.
tags: [ros2, edge-ai, nvidia-gpu, jetson]
keywords: [nvidia, orin-nano, orin-nano-super, orin-nx, agx-orin, agx-thor, t4000, cuda, tensorrt, isaac-ros, jetpack]
kind: gpu-module
maker: nvidia
model: Jetson Orin Nano, Orin NX, AGX Orin, AGX Thor
specs: {ram_gb: "8 (Orin Nano), 16 (Orin NX), 64 (AGX Orin), 128 (AGX Thor)", ai_tops: "67, 157, 275", power_w: "7-25, 10-40, 15-60, 40-130"}
interfaces: [usb, ethernet, csi, pcie, can, uart, i2c, spi, gpio]
cost: {usd: 399, qty: 1, as_of: 2026-12-23, source: "https://developer.nvidia.com/embedded/faq"}
where_to_buy:
  - {seller: SparkFun, url: "https://www.sparkfun.com/nvidia-jetson-orin-nano-developer-kit.html", as_of: 2026-12-23}
  - {seller: Seeed Studio, url: "https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html", as_of: 2026-12-23}
datasheet: "https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/"
alternatives: [raspberry-pi]
evidence: researched
last_verified: 2026-12-23
---

# NVIDIA Jetson Orin and Thor

An ARM computer and an NVIDIA graphics chip that share one memory. Take one when a camera, a map or a learned policy needs CUDA on the robot
itself. If a cable or good WiFi to a PC will do, a PC with a graphics card is stronger for the money.

## Which one

| Figure | Orin Nano Super kit | Orin NX 16 GB | AGX Orin 64 GB kit | AGX Thor kit |
|---|---|---|---|---|
| Price, 2026-12-23 | **$399** [1] | module $999 [1]; ready boxes $1,449 [2] and $1,599 [3] | $3,499 [1] | $5,499 [1] |
| Before July 2026 | $249 [4] | module $599 [4] | $1,999 [4] | $3,499 [4] |
| Memory, shared | 8 GB, 102 GB/s [5] | 16 GB, 102 GB/s [5] | 64 GB, 205 GB/s [5] | 128 GB, 273 GB/s [6] |
| AI speed, NVIDIA's figure | 67 TOPS [5] | 157 TOPS [5] | 275 TOPS [5] | 2,070 TFLOPS, counted another way [6] |
| Processor | 6 cores [5] | 8 cores [5] | 12 cores [5] | 14 cores [6] |
| Video encoder | **none** [5] | yes [5] | yes [5] | yes, two [6] |
| Power | 7 to 25 W [5] | 10 to 40 W [5] | 15 to 60 W [5] | 40 to 130 W [6] |
| Runs | one depth or detector network, a small policy (ACT) | the same with SLAM and Nav2 beside it | small vision-language policies | large ones, humanoids |

## Using it

- **JetPack 7.2** brings Ubuntu 24.04 to Orin and Thor [7], so ROS 2 Jazzy installs without containers. Many boxes ship with JetPack 6
  and must be flashed first.
- **Memory decides, not TOPS.** Processor and graphics share it. Add up what must run together: cameras, map, planner, policy.
- **Turn networks into TensorRT** before you judge the speed: [TensorRT](../../robot-learning/frameworks/tensorrt.md) and
  [jetson-containers](../../software/ros2/jetson-containers.md).
- **From a robot battery:** Seeed's reComputer Robotics J4012 takes 19 to 54 V directly and has two network ports [3]. A bare kit wants its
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
