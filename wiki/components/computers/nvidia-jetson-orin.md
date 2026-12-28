---
type: part
name: NVIDIA Jetson
summary: Every NVIDIA Jetson in one table, sold now, announced or old, with its memory, its newest JetPack, the ROS 2 that runs on it and what takes its place; which one a robot needs, from the Orin Nano (4 GB) to the Thor (128 GB), and when a DGX Spark on the desk is worth it.
tags: [ros2, edge-ai, nvidia-gpu, jetson]
keywords: [nvidia, orin, thor, orin-nano, orin-nano-super, orin-nano-2, orin-nx, agx-orin, agx-orin-industrial, agx-thor, t2000, t3000, t4000, t5000, xavier, agx-xavier, xavier-nx, tx2, tx2-nx, tx2i, jetson-nano, dgx-spark, gb10, cuda, tensorrt, isaac-ros, jetpack, l4t]
kind: gpu-module
alternatives: [raspberry-pi, mini-pc]
evidence: researched
last_verified: 2026-12-29
---

# NVIDIA Jetson

An ARM computer and an NVIDIA graphics chip that share one memory. Take one when a camera, a map or a learned policy needs CUDA on the robot
itself. If a cable or good WiFi to a PC will do, a PC with a graphics card is stronger for the money.

It is sold as a **kit**, ready to use but for development only, and as a bare **module**, which needs a [carrier board](jetson-carrier-board.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Memory (GB) | AI speed (TOPS) | Cores | Clock (MHz) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jetson Orin Nano Super kit | NVIDIA | 8 | 67 | 6 | — | 7-25 | — | — | 100 × 79 × 21 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$399](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | This price holds since the rise of 22 July 2026; older parts lists give a much lower one |
| Jetson Orin NX 16 GB module | NVIDIA | 16 | 157 | 8 | 2,000 | 10-40 | — | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $1,199.99 at Waveshare on 2026-12-29. Needs a carrier board and a cooler |
| Jetson Orin Nano 8 GB module | NVIDIA | 8 | 67 | 6 | 1,700 | 7-25 | — | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$399](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $497.99 at Waveshare on 2026-12-29. Needs a carrier board and a cooler |
| Jetson Orin NX 8 GB module | NVIDIA | 8 | 117 | 6 | 2,000 | 10-40 | — | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$649](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $799.99 at Waveshare on 2026-12-29. Needs a carrier board and a cooler |
| Jetson AGX Orin 32 GB module | NVIDIA | 32 | 241 | 8 | 2,200 | 15-60 | — | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$1,799](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more. Needs a carrier board and a cooler. 241 TOPS only in the Super mode that JetPack 7.2 brought, 200 without it |
| Jetson T4000 module | NVIDIA | 64 | — | 12 | 2,600 | 40-70 | — | — | 100 × 87 | USB, ethernet, CSI, PCIE, UART, I2C, SPI, GPIO | [$2,999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) | The price is for 1,000 and more; one alone cost $3,749 at Waveshare on 2026-12-29. NVIDIA gives 1,200 TFLOPS, counted another way than the TOPS of the Orins |
| Jetson Orin Nano 4 GB module | NVIDIA | 4 | 34 | 6 | 1,700 | 7-25 | — | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$349](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $439.99 at Waveshare on 2026-12-29. Its memory is half as fast as that of the 8 GB one. Needs a carrier board and a cooler |
| Jetson AGX Orin 64 GB module | NVIDIA | 64 | 275 | 12 | 2,200 | 15-60 | — | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$2,999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more. Needs a carrier board and a cooler |
| Jetson AGX Orin Industrial module | NVIDIA | 64 | 248 | 12 | 2,000 | 15-75 | — | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$3,199](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more. From -40 to 85 °C at its cooling plate, made to run for 10 years. Needs a carrier board and a cooler |
| Jetson T5000 module | NVIDIA | 128 | — | 14 | 2,600 | 40-130 | — | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$4,999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) | The price is for 1,000 and more; one alone cost $5,959 at Waveshare on 2026-12-29. NVIDIA gives 2,070 TFLOPS, counted another way than the TOPS of the Orins |
| reComputer Super J4012 | Seeed Studio | 16 | — | — | — | — | 12-19 | 1,110 | 130 × 120 × 66 | USB, ethernet | [$1,449](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html), 2026-12-23 | [2026-12-23](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html) | — |
| reComputer Robotics J4012 | Seeed Studio | 16 | — | — | — | — | 19-54 | — | — | ethernet | [$1,599](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), 2026-12-23 | [2026-12-23](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html) | Two network ports |
| Jetson AGX Orin 64 GB kit | NVIDIA | 64 | 275 | 12 | — | 15-60 | — | — | 110 × 110 × 71.65 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$3,499](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | For development only. It can also play the part of every other Orin, to try whether a smaller one is enough |
| Jetson AGX Thor kit | NVIDIA | 128 | — | 14 | — | 40-130 | — | — | 243.19 × 112.4 × 56.88 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$5,499](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) | For development only. NVIDIA gives 2,070 TFLOPS, counted another way than the TOPS of the Orins |
| DGX Spark, 128 GB, 4 TB | NVIDIA | 128 | — | 20 | — | up to 240 | — | 1,200 | 150 × 150 × 50.5 | USB, ethernet, Wi-Fi, bluetooth | [$6,950](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/dgx-spark/), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/products/workstations/dgx-spark/) | The power is that of its power supply; the chip alone takes up to 140 W. NVIDIA gives 1,000 TFLOPS |
<!-- models:end -->

## Every module in one look

State of 2026-12-29. Figures are NVIDIA's own [5][6][15][16][17], but for one that is marked; dates are from [8] and JetPacks from [7]. TOPS and TFLOPS are counted in different ways and
cannot be compared.

| Module | Memory (GB) | AI speed | Power (W) | Sold | Newest JetPack | Take instead |
|---|---|---|---|---|---|---|
| **Now** | | | | | | |
| T5000 | 128 | 2,070 TFLOPS | 40-130 | until August 2035 | 7.2.2 | |
| T4000 | 64 | 1,200 TFLOPS | 40-70 | until January 2036 | 7.2.2 | |
| AGX Orin 64 GB | 64 | 275 TOPS | 15-60 | until January 2032 | 7.2.2 | |
| AGX Orin Industrial | 64, corrects errors | 248 TOPS | 15-75 | until July 2033 | 7.2.2 [9] | |
| AGX Orin 32 GB | 32 | 241 TOPS | 15-60 | until January 2032 | 7.2.2 | |
| Orin NX 16 GB, 8 GB | 16, 8 | 157, 117 TOPS | 10-40 | until January 2032 | 7.2.2 | |
| Orin Nano 8 GB, 4 GB | 8, 4 | 67, 34 TOPS | 7-25 | until January 2032 | 7.2.2 | |
| **Announced: cannot be bought, no price** | | | | | | |
| T3000 | 32 | 865 TFLOPS | about half of a T5000's | from the first quarter of 2027 on [10] | tried on a Thor kit since 7.2.1 [10] | |
| T2000 | 16 | 400 TFLOPS | not published | from the first quarter of 2027 on [10] | not published | |
| Orin Nano 2 | 8 | 78 TOPS | 15-40, a news site's figure [12] | from the first half of 2027 on [11] | not published | |
| **Old, still in robots** | | | | | | |
| AGX Xavier 32 GB, Industrial | 32 | 32, 30 TOPS | 10-30, 20-40 | last orders were in July 2026, last delivery July 2027 [13] | 5.1.8 | AGX Orin, on the same board if its fast lanes are used alike [1] |
| AGX Xavier 64 GB | 64 | 32 TOPS | 10-30 | ended January 2025 | 5.1.8 | AGX Orin 64 GB, as above |
| Xavier NX 16 GB, 8 GB | 16, 8 | 21 TOPS | 10-20 | as the AGX Xavier 32 GB [13] | 5.1.8 | Orin NX, on another board unless its maker says that it takes both |
| TX2 NX | 4 | 1.33 TFLOPS | 7.5-15 | as the AGX Xavier 32 GB [13] | 4.6.6 | Orin Nano, on another board |
| TX2i | 8 | 1.26 TFLOPS | 10-20 | as the AGX Xavier 32 GB [13] | 4.6.6 | AGX Orin Industrial, on another board [14] |
| TX2 8 GB, 4 GB | 8, 4 | 1.33 TFLOPS | 7.5-15 | ended January 2025 | 4.6.6 | Orin NX or Nano, on another board |
| Nano | 4 | 0.47 TFLOPS | 5-10 | until January 2027; both kits, 4 GB and 2 GB, have ended | 4.6.6 | Orin Nano, on another board |

- All developer kits before the Orin have ended, and so has the TX1, in January 2021 [8].
- **"On another board":** the new module does not fit the plug of the old board, or fits it with other pins [1]. Which one to take instead is our advice where no source stands there.
- **Nobody should start a robot with an old one.** They have no rows with a price here for that reason. Shops may still sell what they have in stock. NVIDIA's
  list price of a bare Nano is two thirds of that of an Orin Nano 8 GB (computed from [1]), which NVIDIA calls up to 80 times as fast [5].
- NVIDIA's own pages disagree about the Xaviers: its FAQ still says that they stay until January 2028, the Industrial one until July 2031 [1]. The life cycle page [8] and the notice to buyers [13] are newer.

## Which JetPack, which ROS 2

JetPack is NVIDIA's Ubuntu with driver and CUDA. It decides which ROS 2 installs with `apt`.

| JetPack | Newest | Ubuntu | Runs on | ROS 2 as ready packages |
|---|---|---|---|---|
| **7** | 7.2.2, November 2026 | 24.04 | Thor; since 7.2 of June 2026 every Orin too [7][9] | **Jazzy**, until May 2029 [18]. Lyrical only from NVIDIA's own server for Isaac ROS [20]; the official packages are for Ubuntu 26.04 [19] |
| 6 | 6.2.3, August 2026 | 22.04 | every Orin | Humble, until May 2027 [18]. Jazzy in a container |
| 5 | 5.1.8, October 2026 | 20.04 | every Orin, every Xavier | none that is still cared for: Foxy ended in May 2023 [18]. Newer ones in a container or built from source |
| 4 | 4.6.6, November 2024, the last | 18.04 | Xavier, TX2, TX1, Nano | none that is still cared for: Dashing ended in May 2021 [18]. Newer ones in a container |

- **New robot: JetPack 7.2.** So a Xavier can never run Jazzy with ready packages, and an Orin can.
- **JetPack 4 is dead** since November 2024: no more fixes from NVIDIA. JetPack 5 and 6 are only kept in order, in NVIDIA's words "in sustaining mode" [1].
- **A container needs CUDA for the JetPack below it.** A plain ROS image runs on an old Jetson but does not see its graphics chip:
  [jetson-containers](../../software/ros2/jetson-containers.md).
- **NVIDIA's Isaac ROS 5 asks for JetPack 7.2.1** [20]. If you use it, stay there: for 7.2.2 NVIDIA writes "coming soon" [7]. Its release 3.0 dropped the Xaviers and JetPack 5 [21].
- A page of [TensorRT](../../robot-learning/frameworks/tensorrt.md) already names a JetPack 7.3 [22]. On 2026-12-29 it was not among NVIDIA's downloads [7].

## Which one

| Figure | Orin Nano Super kit | Orin NX 16 GB | AGX Orin 64 GB kit | AGX Thor kit |
|---|---|---|---|---|
| Dearer since July 2026 (computed) | by 60 % [1][4] | the module by 67 % [1][4] | by 75 % [1][4] | by 57 % [1][4] |
| Speed of the memory | 102 GB/s [5] | 102 GB/s [5] | 205 GB/s [5] | 273 GB/s [6] |
| Video encoder | **none** [5] | yes [5] | yes [5] | yes, two [6] |
| Runs | one depth or detector network, a small policy (ACT) | the same with SLAM and Nav2 beside it | small vision-language policies | large ones, humanoids |

What to take, here and below, is our own judgement from these figures.

**Wait for the new ones?** Only for a robot that you finish in the second half of 2027 or later.

- **T3000:** NVIDIA announces "similar" speed to the T5000 with a quarter of the memory and about half the size and power [10]. Its own test with Cosmos 3 Edge says less: 2.6 s for one answer on a
  Thor kit that acts as a T3000, 1.5 s on a T5000, and it warns that the real module may be slower [29]. It suits a walking robot on a battery. Start on a Thor kit now, which can act as a T3000 [10].
- **T2000:** as much memory as an Orin NX 16 GB, in a newer chip. NVIDIA has published neither power nor size nor price, so nobody can plan with it.
- **Orin Nano 2:** twice as fast as the Orin Nano Super, says NVIDIA [11], but again with 8 GB. If memory is what you lack, it does not help.

## Using it

- **Memory decides, not TOPS.** Processor and graphics share it. Add up what must run together: cameras, map, planner, policy.
- **Turn networks into TensorRT** before you judge the speed: [TensorRT](../../robot-learning/frameworks/tensorrt.md) and
  [jetson-containers](../../software/ros2/jetson-containers.md).
- **Seeed's boxes ship with JetPack 6.2** [2] and must be flashed for Jazzy. From JetPack 7.2 on, the Orin Nano kit has no picture for an SD card any more: flash it from a USB stick [7].
- **From a robot battery:** Seeed's reComputer Robotics J4012 takes a robot battery directly and has two network ports [3]. The Super J4012 is a box with the same module [2]. A bare kit wants its
  own [converter](../power/voltage-converter.md).

## DGX Spark, the box beside the robot

A desktop PC of 1.2 kg with an ARM processor, NVIDIA's graphics chip and 128 GB of shared memory [23]. It stays on the desk: it draws from a 240 W power supply [23].

- **Good for** what a usual graphics card has too little memory for: a large language or vision model that talks and plans for the robot, or fine-tuning
  [GR00T](../../robot-learning/models/gr00t.md), which wants 40 GB and more.
- **Slow for a policy.** One answer of GR00T N1.7 takes it 117 ms with TensorRT, a Thor kit 77 ms, an AGX Orin 149 ms and a server card L40 35 ms, all measured by NVIDIA: median, two small pictures, Jetsons at full clocks [24].
  With 4-bit engines a Thor needs only 36 ms; NVIDIA gives no such figure for the Spark [24]. One developer found
  an RTX 4090 three to four times as fast as a Spark at training and answering, as long as the model fits into its 24 GB [25].
- **So:** for training small policies, simulation and quick answers take a PC with a graphics card. If the large model must later run on the robot, the Thor kit has as much memory, was faster
  with GR00T and costs less.
- [Isaac Sim](../../software/simulation/isaac-sim.md) runs on it, but on no other ARM computer, no Jetson included [26].
- **It became dearer by 74 % in its first year** (computed from [27]). Acer, ASUS, Dell, Gigabyte, HP, Lenovo and MSI sell boxes with the same chip [28]. Since October 2026 most of them
  sell one with 64 GB too, which NVIDIA itself does not [23][27].

## Traps

- **Old parts lists are wrong.** NVIDIA raised its prices by up to 101 % on 22 July 2026 [4]. Check every list from before that.
- **No encoder in the Orin Nano.** Sending video costs one or two of its six cores [5].
- **Common video tools do not find the encoder** of the bigger Orins. Use GStreamer with NVIDIA's plug-ins.
- **A kit is for development.** NVIDIA gives it one year of warranty and no promise that it stays on sale; a product needs the module [1].
- **8 GB is 8 GB.** The Orin NX 8 GB is faster than the Orin Nano and has a video encoder, but no more memory [5]. For several networks
  only the 16 GB one helps.
- **The prices of the bare modules** are for a thousand and more [1]. One alone costs roughly a fifth to a quarter more at a shop (computed from the table above), and needs a carrier board and a cooler.
- **Full speed needs the right power mode and a fan.** Look which mode is set before you measure. The "Super" figures of an Orin NX need a board and a cooler for 40 W [1].

## Alternatives

- [Raspberry Pi 5](raspberry-pi.md): with 8 GB less than half the price of the Orin Nano kit, for robots that think on a PC.
- **A [mini PC](mini-pc.md)** without an NVIDIA chip: when no network runs on board.
- **A PC with an NVIDIA laptop chip:** more memory for a policy, but 100 W and more.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [NVIDIA: Jetson FAQ, list prices, warranty, which modules fit the same board](https://developer.nvidia.com/embedded/faq), accessed 2026-12-29
2. [Seeed: reComputer Super J4012](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html), accessed 2026-12-23
3. [Seeed: reComputer Robotics J4012](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), accessed 2026-12-23
4. [CNX Software: NVIDIA raises Jetson prices, 2026-07-22](https://www.cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101/), accessed 2026-12-29
5. [NVIDIA: Jetson Orin family table](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/), accessed 2026-12-29
6. [NVIDIA: Jetson Thor](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/), accessed 2026-12-29
7. [NVIDIA: JetPack archive](https://developer.nvidia.com/embedded/jetpack-archive), [downloads](https://developer.nvidia.com/embedded/jetpack/downloads) and [Jetson Linux archive](https://developer.nvidia.com/embedded/jetson-linux-archive) with the months, accessed 2026-12-29
8. [NVIDIA: Jetson product life cycle](https://developer.nvidia.com/embedded/lifecycle), accessed 2026-12-29
9. [NVIDIA: Jetson Linux 39.2.2, quick start with the list of modules](https://docs.nvidia.com/jetson/archives/r39.2.2/DeveloperGuide/IN/QuickStart.html), accessed 2026-12-29
10. [NVIDIA: T3000 and T2000 announced, 2026-07-15](https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/), accessed 2026-12-29
11. [NVIDIA: Jetson Orin Nano 2 announced, 2026-08-25](https://nvidianews.nvidia.com/news/nvidia-announces-jetson-orin-nano-2-robotics-computer-to-redefine-entry-level-edge-ai), accessed 2026-12-29
12. [ServeTheHome: Jetson Orin Nano 2](https://www.servethehome.com/nvidia-announces-jetson-orin-nano-2-entry-level-edge-board-gets-new-ampere-silicon/), accessed 2026-12-29
13. [NVIDIA: last orders for the modules with LPDDR4 memory, 2026-05-13](https://forums.developer.nvidia.com/t/jetson-product-eol-updates/370056), accessed 2026-12-29
14. [Connect Tech: from Xavier and TX2 to Orin](https://connecttech.com/jetson-xavier-eol-migration-guide/), accessed 2026-12-29
15. [NVIDIA: Jetson Xavier series](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-xavier-series/), accessed 2026-12-29
16. [NVIDIA: Jetson TX2 series](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-tx2/), accessed 2026-12-29
17. [NVIDIA: Jetson Nano](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-nano/product-development/), accessed 2026-12-29
18. [ROS: REP 2000, platforms and end dates of each ROS 2](https://github.com/ros-infrastructure/rep/blob/master/rep-2000.rst), accessed 2026-12-29
19. [ROS 2 Lyrical: supported platforms](https://github.com/ros2/ros2_documentation/blob/rolling/source/Releases/lyrical/supported-platforms.rst), accessed 2026-12-29
20. [Isaac ROS: system requirements](https://nvidia-isaac-ros.github.io/getting_started/requirements.html), accessed 2026-12-29
21. [Isaac ROS: release notes](https://nvidia-isaac-ros.github.io/releases/index.html), accessed 2026-12-29
22. [TensorRT: from 10.x to 11.x on Jetson](https://docs.nvidia.com/deeplearning/tensorrt/latest/api/migration/tensorrt-10x-to-11x-jetson.html), accessed 2026-12-29
23. [NVIDIA: DGX Spark, technical data](https://www.nvidia.com/en-us/products/workstations/dgx-spark/), accessed 2026-12-29
24. [NVIDIA Isaac GR00T: deployment guide, benchmark results](https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md), accessed 2026-12-29
25. [D. Bourke: DGX Spark against an RTX 4090](https://github.com/mrdbourke/gpu-benchmarking), accessed 2026-12-29
26. [Isaac Sim: requirements](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html), accessed 2026-12-29
27. [ServeTheHome: DGX Spark with 64 GB, and higher prices, October 2026](https://www.servethehome.com/nvidia-dgx-spark-64gb-launched-and-big-128gb-gb10-price-increases/), accessed 2026-12-29
28. [NVIDIA Marketplace: DGX Spark and its partners](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/dgx-spark/), accessed 2026-12-29
29. [NVIDIA: Cosmos 3 Edge policy, speed on each Jetson](https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID), accessed 2026-12-29
