---
type: part
name: NVIDIA Jetson
summary: Every NVIDIA Jetson in one table, sold now, announced or old, with its memory, its newest JetPack, the ROS 2 that runs on it and what takes its place; which one a robot needs, from the Orin Nano (4 GB) to the Thor (128 GB), and when a DGX Spark on the desk is worth it.
tags: [ros2, edge-ai, nvidia-gpu, jetson]
keywords: [nvidia, orin, thor, orin-nano, orin-nano-super, orin-nano-2, orin-nx, agx-orin, agx-orin-industrial, agx-thor, t2000, t3000, t4000, t5000, xavier, agx-xavier, xavier-nx, tx2, tx2-nx, tx2i, jetson-nano, dgx-spark, gb10, cuda, tensorrt, isaac-ros, jetpack, l4t]
kind: gpu-module
alternatives: [seeed-recomputer, raspberry-pi, mini-pc]
evidence: researched
last_verified: 2026-12-29
---

# NVIDIA Jetson

An ARM computer and an NVIDIA graphics chip that share one memory. Take one when a camera, a map or a learned policy needs CUDA on the robot
itself. If a cable or good WiFi to a PC will do, a PC with a graphics card is stronger for the money.

It is sold as a **kit**, ready to use but for development only, and as a bare **module**, which needs a [carrier board](jetson-carrier-board.md). Other makers sell the module
as a **ready box** with case, cooler and SSD, such as [Seeed's reComputer](seeed-recomputer.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Memory (GB) | AI speed (TOPS) | Cores | Clock (MHz) | Power (W) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Jetson Orin Nano Super kit | 8 | 67 | 6 | — | 7-25 | — | 100 × 79 × 21 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$399](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | This price holds since the rise of 22 July 2026; older parts lists give a much lower one |
| Jetson Orin NX 16 GB module | 16 | 157 | 8 | 2,000 | 10-40 | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $1,199.99 at Waveshare on 2026-12-29. Needs a carrier board and a cooler |
| Jetson Orin Nano 8 GB module | 8 | 67 | 6 | 1,700 | 7-25 | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$399](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $497.99 at Waveshare on 2026-12-29. Needs a carrier board and a cooler |
| Jetson Orin NX 8 GB module | 8 | 117 | 6 | 2,000 | 10-40 | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$649](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $799.99 at Waveshare on 2026-12-29. Needs a carrier board and a cooler |
| Jetson AGX Orin 32 GB module | 32 | 241 | 8 | 2,200 | 15-60 | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$1,799](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more. Needs a carrier board and a cooler. 241 TOPS only in the Super mode that JetPack 7.2 brought, 200 without it |
| Jetson T4000 module | 64 | — | 12 | 2,600 | 40-70 | — | 100 × 87 | USB, ethernet, CSI, PCIE, UART, I2C, SPI, GPIO | [$2,999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) | The price is for 1,000 and more; one alone cost $3,749 at Waveshare on 2026-12-29. NVIDIA gives 1,200 TFLOPS, counted another way than the TOPS of the Orins |
| Jetson Orin Nano 4 GB module | 4 | 34 | 6 | 1,700 | 7-25 | — | 69.6 × 45 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$349](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more; one alone cost $439.99 at Waveshare on 2026-12-29. Its memory is half as fast as that of the 8 GB one. Needs a carrier board and a cooler |
| Jetson AGX Orin 64 GB module | 64 | 275 | 12 | 2,200 | 15-60 | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$2,999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more. Needs a carrier board and a cooler |
| Jetson AGX Orin Industrial module | 64 | 248 | 12 | 2,000 | 15-75 | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$3,199](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | The price is for 1,000 and more. From -40 to 85 °C at its cooling plate, made to run for 10 years. Needs a carrier board and a cooler |
| Jetson T5000 module | 128 | — | 14 | 2,600 | 40-130 | — | 100 × 87 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$4,999](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) | The price is for 1,000 and more; one alone cost $5,959 at Waveshare on 2026-12-29. NVIDIA gives 2,070 TFLOPS, counted another way than the TOPS of the Orins |
| Jetson AGX Orin 64 GB kit | 64 | 275 | 12 | — | 15-60 | — | 110 × 110 × 71.65 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$3,499](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) | For development only. It can also play the part of every other Orin, to try whether a smaller one is enough |
| Jetson AGX Thor kit | 128 | — | 14 | — | 40-130 | — | 243.19 × 112.4 × 56.88 | USB, ethernet, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$5,499](https://developer.nvidia.com/embedded/faq), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/) | For development only. NVIDIA gives 2,070 TFLOPS, counted another way than the TOPS of the Orins |
| DGX Spark, 128 GB, 4 TB | 128 | — | 20 | — | up to 240 | 1,200 | 150 × 150 × 50.5 | USB, ethernet, Wi-Fi, bluetooth | [$6,950](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/dgx-spark/), 2026-12-29 | [2026-12-29](https://www.nvidia.com/en-us/products/workstations/dgx-spark/) | The power is that of its power supply; the chip alone takes up to 140 W. NVIDIA gives 1,000 TFLOPS |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| Jetson Orin Nano Super kit | [STEP](https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/orin_nano/docs/jetson_orin_nano_devkit_3d_step_model.zip), 74 MB unpacked, the module in it is only an envelope | 100 × 79 × 1.57 | 4 × Ø2.75, 86 × 58 apart, the first at (4, 17) | 28.31 above, 4.91 below | 1.5 past the left edge, 1.5 past the right edge, 1.88 past the lower edge, 10 past the upper edge. The heights are with the heat sink and fan. The file has four more holes of this size, at (16.2, 75.5), (79.8, 75.5), (96, 17) and (96, 75) |
| Jetson Orin NX 16 GB module; Jetson Orin Nano 8 GB module; Jetson Orin NX 8 GB module; Jetson Orin Nano 4 GB module | [STEP](https://developer.nvidia.com/downloads/jetson-orin-nx-series-jetson-orin-nano-module-3d-cad-step-model), the module as a simple envelope | 69.6 × 45 × 1.2 | 2 × Ø2.75, at (3, 42), (66.6, 42) | 5.08 above, 1.4 below | The module alone, as an envelope. Four holes of 3.2 mm hold its heat sink |
| Jetson AGX Orin 32 GB module; Jetson AGX Orin 64 GB module; Jetson AGX Orin Industrial module | [STEP](https://developer.nvidia.com/downloads/jetson-agx-orin-module-3d-step-modelzip), simplified | — | — | — | — |
| Jetson T4000 module; Jetson T5000 module | [STEP](https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/thor/docs/jetson_thor_series_modules_3d_cad_step_model.stp) | — | — | — | — |
| Jetson AGX Orin 64 GB kit | [STEP](https://developer.nvidia.com/jetson-agx-orin-developer-kit-p3730-3d-cad-step-model), NVIDIA asks for a login | — | — | — | — |
| Jetson AGX Thor kit | [STEP](https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/thor/docs/Jetson_Thor_DevKit_V01.zip), 251 MB unpacked | — | — | — | — |
<!-- models:end -->

## Every module in one look

State of 2026-12-29. Figures are NVIDIA's own [3][4][13][14][15], but for one that is marked; dates are from [6] and JetPacks from [5]. TOPS and TFLOPS are counted in different ways and
cannot be compared.

| Module | Memory (GB) | AI speed | Power (W) | Sold | Newest JetPack | Take instead |
|---|---|---|---|---|---|---|
| **Now** | | | | | | |
| T5000 | 128 | 2,070 TFLOPS | 40-130 | until August 2035 | 7.2.2 | |
| T4000 | 64 | 1,200 TFLOPS | 40-70 | until January 2036 | 7.2.2 | |
| AGX Orin 64 GB | 64 | 275 TOPS | 15-60 | until January 2032 | 7.2.2 | |
| AGX Orin Industrial | 64, corrects errors | 248 TOPS | 15-75 | until July 2033 | 7.2.2 [7] | |
| AGX Orin 32 GB | 32 | 241 TOPS | 15-60 | until January 2032 | 7.2.2 | |
| Orin NX 16 GB, 8 GB | 16, 8 | 157, 117 TOPS | 10-40 | until January 2032 | 7.2.2 | |
| Orin Nano 8 GB, 4 GB | 8, 4 | 67, 34 TOPS | 7-25 | until January 2032 | 7.2.2 | |
| **Announced: cannot be bought, no price** | | | | | | |
| T3000 | 32 | 865 TFLOPS | about half of a T5000's | from the first quarter of 2027 on [8] | tried on a Thor kit since 7.2.1 [8] | |
| T2000 | 16 | 400 TFLOPS | not published | from the first quarter of 2027 on [8] | not published | |
| Orin Nano 2 | 8 | 78 TOPS | 15-40, a news site's figure [10] | from the first half of 2027 on [9] | not published | |
| **Old, still in robots** | | | | | | |
| AGX Xavier 32 GB, Industrial | 32 | 32, 30 TOPS | 10-30, 20-40 | last orders were in July 2026, last delivery July 2027 [11] | 5.1.8 | AGX Orin, on the same board if its fast lanes are used alike [1] |
| AGX Xavier 64 GB | 64 | 32 TOPS | 10-30 | ended January 2025 | 5.1.8 | AGX Orin 64 GB, as above |
| Xavier NX 16 GB, 8 GB | 16, 8 | 21 TOPS | 10-20 | as the AGX Xavier 32 GB [11] | 5.1.8 | Orin NX, on another board unless its maker says that it takes both |
| TX2 NX | 4 | 1.33 TFLOPS | 7.5-15 | as the AGX Xavier 32 GB [11] | 4.6.6 | Orin Nano, on another board |
| TX2i | 8 | 1.26 TFLOPS | 10-20 | as the AGX Xavier 32 GB [11] | 4.6.6 | AGX Orin Industrial, on another board [12] |
| TX2 8 GB, 4 GB | 8, 4 | 1.33 TFLOPS | 7.5-15 | ended January 2025 | 4.6.6 | Orin NX or Nano, on another board |
| Nano | 4 | 0.47 TFLOPS | 5-10 | until January 2027; both kits, 4 GB and 2 GB, have ended | 4.6.6 | Orin Nano, on another board |

- All developer kits before the Orin have ended, and so has the TX1, in January 2021 [6].
- **"On another board":** the new module does not fit the plug of the old board, or fits it with other pins [1]. Which one to take instead is our advice where no source stands there.
- **Nobody should start a robot with an old one.** They have no rows with a price here for that reason. Shops may still sell what they have in stock. NVIDIA's
  list price of a bare Nano is two thirds of that of an Orin Nano 8 GB (computed from [1]), which NVIDIA calls up to 80 times as fast [3].
- NVIDIA's own pages disagree about the Xaviers: its FAQ still says that they stay until January 2028, the Industrial one until July 2031 [1]. The life cycle page [6] and the notice to buyers [11] are newer.

## Which JetPack, which ROS 2

JetPack is NVIDIA's Ubuntu with driver and CUDA. It decides which ROS 2 installs with `apt`.

| JetPack | Newest | Ubuntu | Runs on | ROS 2 as ready packages |
|---|---|---|---|---|
| **7** | 7.2.2, November 2026 | 24.04 | Thor; since 7.2 of June 2026 every Orin too [5][7] | **Jazzy**, until May 2029 [16]. Lyrical only from NVIDIA's own server for Isaac ROS [18]; the official packages are for Ubuntu 26.04 [17] |
| 6 | 6.2.3, August 2026 | 22.04 | every Orin | Humble, until May 2027 [16]. Jazzy in a container |
| 5 | 5.1.8, October 2026 | 20.04 | every Orin, every Xavier | none that is still cared for: Foxy ended in May 2023 [16]. Newer ones in a container or built from source |
| 4 | 4.6.6, November 2024, the last | 18.04 | Xavier, TX2, TX1, Nano | none that is still cared for: Dashing ended in May 2021 [16]. Newer ones in a container |

- **New robot: JetPack 7.2.** So a Xavier can never run Jazzy with ready packages, and an Orin can.
- **JetPack 4 is dead** since November 2024: no more fixes from NVIDIA. JetPack 5 and 6 are only kept in order, in NVIDIA's words "in sustaining mode" [1].
- **A container needs CUDA for the JetPack below it.** A plain ROS image runs on an old Jetson but does not see its graphics chip:
  [jetson-containers](../../software/ros2/jetson-containers.md).
- **NVIDIA's Isaac ROS 5 asks for JetPack 7.2.1** [18]. If you use it, stay there: for 7.2.2 NVIDIA writes "coming soon" [5]. Its release 3.0 dropped the Xaviers and JetPack 5 [19].
- A page of [TensorRT](../../robot-learning/frameworks/tensorrt.md) already names a JetPack 7.3 [20]. On 2026-12-29 it was not among NVIDIA's downloads [5].

## Which one

| Figure | Orin Nano Super kit | Orin NX 16 GB | AGX Orin 64 GB kit | AGX Thor kit |
|---|---|---|---|---|
| Dearer since July 2026 (computed) | by 60 % [1][2] | the module by 67 % [1][2] | by 75 % [1][2] | by 57 % [1][2] |
| Speed of the memory | 102 GB/s [3] | 102 GB/s [3] | 205 GB/s [3] | 273 GB/s [4] |
| Video encoder | **none** [3] | yes [3] | yes [3] | yes, two [4] |
| Runs | one depth or detector network, a small policy (ACT) | the same with SLAM and Nav2 beside it | small vision-language policies | large ones, humanoids |

What to take, here and below, is our own judgement from these figures.

**Wait for the new ones?** Only for a robot that you finish in the second half of 2027 or later.

- **T3000:** NVIDIA announces "similar" speed to the T5000 with a quarter of the memory and about half the size and power [8]. Its own test with Cosmos 3 Edge says less: 2.6 s for one answer on a
  Thor kit that acts as a T3000, 1.5 s on a T5000, and it warns that the real module may be slower [27]. It suits a walking robot on a battery. Start on a Thor kit now, which can act as a T3000 [8].
- **T2000:** as much memory as an Orin NX 16 GB, in a newer chip. NVIDIA has published neither power nor size nor price, so nobody can plan with it.
- **Orin Nano 2:** twice as fast as the Orin Nano Super, says NVIDIA [9], but again with 8 GB. If memory is what you lack, it does not help.

## Using it

- **Memory decides, not TOPS.** Processor and graphics share it. Add up what must run together: cameras, map, planner, policy.
- **Turn networks into TensorRT** before you judge the speed: [TensorRT](../../robot-learning/frameworks/tensorrt.md) and
  [jetson-containers](../../software/ros2/jetson-containers.md).
- **From JetPack 7.2 on, the Orin Nano kit has no picture for an SD card** any more: flash it from a USB stick [5].
- **From a robot battery:** a bare kit wants its own [converter](../power/voltage-converter.md). Some ready boxes take the battery directly and have plugs for CAN and GMSL cameras:
  [Seeed's reComputer](seeed-recomputer.md) says which box fits which module, battery and camera. Most of them must be flashed for Jazzy.

## DGX Spark, the box beside the robot

A desktop PC of 1.2 kg with an ARM processor, NVIDIA's graphics chip and 128 GB of shared memory [21]. It stays on the desk: it draws from a 240 W power supply [21].

- **Good for** what a usual graphics card has too little memory for: a large language or vision model that talks and plans for the robot, or fine-tuning
  [GR00T](../../robot-learning/models/gr00t.md), which wants 40 GB and more.
- **Slow for a policy.** One answer of GR00T N1.7 takes it 117 ms with TensorRT, a Thor kit 77 ms, an AGX Orin 149 ms and a server card L40 35 ms, all measured by NVIDIA: median, two small pictures, Jetsons at full clocks [22].
  With 4-bit engines a Thor needs only 36 ms; NVIDIA gives no such figure for the Spark [22]. One developer found
  an RTX 4090 three to four times as fast as a Spark at training and answering, as long as the model fits into its 24 GB [23].
- **So:** for training small policies, simulation and quick answers take a PC with a graphics card. If the large model must later run on the robot, the Thor kit has as much memory, was faster
  with GR00T and costs less.
- [Isaac Sim](../../software/simulation/isaac-sim.md) runs on it, but on no other ARM computer, no Jetson included [24].
- **It became dearer by 74 % in its first year** (computed from [25]). Acer, ASUS, Dell, Gigabyte, HP, Lenovo and MSI sell boxes with the same chip [26]. Since October 2026 most of them
  sell one with 64 GB too, which NVIDIA itself does not [21][25].

## Traps

- **Old parts lists are wrong.** NVIDIA raised its prices by up to 101 % on 22 July 2026 [2]. Check every list from before that.
- **No encoder in the Orin Nano.** Sending video costs one or two of its six cores [3].
- **Common video tools do not find the encoder** of the bigger Orins. Use GStreamer with NVIDIA's plug-ins.
- **A kit is for development.** NVIDIA gives it one year of warranty and no promise that it stays on sale; a product needs the module [1].
- **8 GB is 8 GB.** The Orin NX 8 GB is faster than the Orin Nano and has a video encoder, but no more memory [3]. For several networks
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
2. [CNX Software: NVIDIA raises Jetson prices, 2026-07-22](https://www.cnx-software.com/2026/07/22/nvidia-increases-the-price-of-jetson-modules-and-devkits-by-up-to-101/), accessed 2026-12-29
3. [NVIDIA: Jetson Orin family table](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/), accessed 2026-12-29
4. [NVIDIA: Jetson Thor](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/), accessed 2026-12-29
5. [NVIDIA: JetPack archive](https://developer.nvidia.com/embedded/jetpack-archive), [downloads](https://developer.nvidia.com/embedded/jetpack/downloads) and [Jetson Linux archive](https://developer.nvidia.com/embedded/jetson-linux-archive) with the months, accessed 2026-12-29
6. [NVIDIA: Jetson product life cycle](https://developer.nvidia.com/embedded/lifecycle), accessed 2026-12-29
7. [NVIDIA: Jetson Linux 39.2.2, quick start with the list of modules](https://docs.nvidia.com/jetson/archives/r39.2.2/DeveloperGuide/IN/QuickStart.html), accessed 2026-12-29
8. [NVIDIA: T3000 and T2000 announced, 2026-07-15](https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/), accessed 2026-12-29
9. [NVIDIA: Jetson Orin Nano 2 announced, 2026-08-25](https://nvidianews.nvidia.com/news/nvidia-announces-jetson-orin-nano-2-robotics-computer-to-redefine-entry-level-edge-ai), accessed 2026-12-29
10. [ServeTheHome: Jetson Orin Nano 2](https://www.servethehome.com/nvidia-announces-jetson-orin-nano-2-entry-level-edge-board-gets-new-ampere-silicon/), accessed 2026-12-29
11. [NVIDIA: last orders for the modules with LPDDR4 memory, 2026-05-13](https://forums.developer.nvidia.com/t/jetson-product-eol-updates/370056), accessed 2026-12-29
12. [Connect Tech: from Xavier and TX2 to Orin](https://connecttech.com/jetson-xavier-eol-migration-guide/), accessed 2026-12-29
13. [NVIDIA: Jetson Xavier series](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-xavier-series/), accessed 2026-12-29
14. [NVIDIA: Jetson TX2 series](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-tx2/), accessed 2026-12-29
15. [NVIDIA: Jetson Nano](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-nano/product-development/), accessed 2026-12-29
16. [ROS: REP 2000, platforms and end dates of each ROS 2](https://github.com/ros-infrastructure/rep/blob/master/rep-2000.rst), accessed 2026-12-29
17. [ROS 2 Lyrical: supported platforms](https://github.com/ros2/ros2_documentation/blob/rolling/source/Releases/lyrical/supported-platforms.rst), accessed 2026-12-29
18. [Isaac ROS: system requirements](https://nvidia-isaac-ros.github.io/getting_started/requirements.html), accessed 2026-12-29
19. [Isaac ROS: release notes](https://nvidia-isaac-ros.github.io/releases/index.html), accessed 2026-12-29
20. [TensorRT: from 10.x to 11.x on Jetson](https://docs.nvidia.com/deeplearning/tensorrt/latest/api/migration/tensorrt-10x-to-11x-jetson.html), accessed 2026-12-29
21. [NVIDIA: DGX Spark, technical data](https://www.nvidia.com/en-us/products/workstations/dgx-spark/), accessed 2026-12-29
22. [NVIDIA Isaac GR00T: deployment guide, benchmark results](https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md), accessed 2026-12-29
23. [D. Bourke: DGX Spark against an RTX 4090](https://github.com/mrdbourke/gpu-benchmarking), accessed 2026-12-29
24. [Isaac Sim: requirements](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html), accessed 2026-12-29
25. [ServeTheHome: DGX Spark with 64 GB, and higher prices, October 2026](https://www.servethehome.com/nvidia-dgx-spark-64gb-launched-and-big-128gb-gb10-price-increases/), accessed 2026-12-29
26. [NVIDIA Marketplace: DGX Spark and its partners](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/dgx-spark/), accessed 2026-12-29
27. [NVIDIA: Cosmos 3 Edge policy, speed on each Jetson](https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID), accessed 2026-12-29
