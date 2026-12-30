---
type: part
name: Rockchip boards, bought bare
summary: Bare boards with a Rockchip RK3576 or RK3588 for a robot - which ones can be bought, which bring Ubuntu 24.04 so that ROS 2 Jazzy installs, and the kernel that decides whether the chip for neural networks works at all.
tags: [edge-ai, ros2]
keywords: [rockchip, rk3576, rk3588, rk3588s, rknn, rknn-toolkit2, rknpu, rocket, npu, armbian, friendlyelec, nanopi-m5, nanopc-t6, nanopc-t6-lts, nanopc-t6-plus, radxa, rock-5b, rock-5t, rock-5c, orange-pi, orange-pi-5, orange-pi-5-plus, khadas, edge2, vim4, sbc]
kind: single-board-computer
alternatives: [seeed-recomputer-without-nvidia, qualcomm-boards, d-robotics-rdk, raspberry-pi]
evidence: researched
last_verified: 2026-12-30
---

# Rockchip boards, bought bare

Dozens of small makers put the same two chips on a board: the **RK3576** and the faster **RK3588**. Both have eight cores and a small chip for neural networks, an NPU, that finds things in pictures. The chip is the same everywhere. **What differs is who keeps the
Linux alive, and whether you can buy the board.**

Which networks run, how fast, and how one gets onto the chip: [Seeed's boxes with the same chips](seeed-recomputer-without-nvidia.md#which-networks-run).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Memory (GB) | AI speed (TOPS) | Cores | Clock (MHz) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| NanoPi M5, 8 GB | 8 | 6 | 8 | 2,200 | 6-20 | 58 | 90 × 62 | USB, ethernet, CSI, DSI, HDMI, PCIE, UART, I2C, SPI, PWM, GPIO | [$139](https://www.friendlyelec.com/index.php?route=product/product&path=69&product_id=309), 2026-12-30 | [2026-12-30](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M5) | The shop preselects 3 GB for $75, so choose 8 GB. With 4 GB $87, with a case and Wi-Fi $21 more. No storage but a microSD card, one M.2 slot for an SSD, one for a UFS module of its maker. No heat sink and no supply in the box. Power by USB-C. Two USB sockets, two network ports of 1 Gbit. Its pin header names no CAN |
| NanoPC-T6-LTS, 8 GB, 64 GB flash | 8 | 6 | 8 | 2,400 | 5-20 | 91.5 | 110 × 80 | USB, USB C, ethernet, CSI, DSI, HDMI, PCIE, UART, I2C, SPI, PWM, GPIO | [$269](https://www.friendlyelec.com/index.php?route=product/product&path=69&product_id=292), 2026-12-30 | [2026-12-30](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T6) | The shop preselects 4 GB for $179, so choose 8 GB, bare board. The volts are those of its wiki, which advises 12 V; the shop says 12 V only. No heat sink and no supply in the box. Two network ports of 2.5 Gbit. Its pin list names no CAN. The Wi-Fi card is extra. The NanoPC-T6 Plus with 16 GB cost $359 |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| NanoPi M5, 8 GB | [DXF](https://wiki.friendlyelec.com/wiki/images/e/e1/NanoPi_M5_2411_DXF.zip) |
| NanoPC-T6-LTS, 8 GB, 64 GB flash | [DXF](https://wiki.friendlyelec.com/wiki/images/0/08/NanoPC-T6_LTS_2310_DXF.zip) |
<!-- models:end -->

## Which one

Our own judgement.

| You want | Take |
|---|---|
| **the cheapest good computer for ROS 2 and a ready-made detector** | **NanoPi M5 with 8 GB:** Ubuntu 24.04, so Jazzy, and 6 to 20 V. It costs a fifth less than a Raspberry Pi 5 with 8 GB (computed). The detectors are measured on other boards with this chip; we found nobody who shows them with ROS 2 on this one |
| a faster processor, storage on the board, three pictures at once on the NPU | NanoPC-T6-LTS with 8 GB |
| CAN, a case and a plug for the battery | no bare board, but [a box by Seeed](seeed-recomputer-without-nvidia.md) |
| more speed for MoveIt and maps, no detector | a [Radxa Dragon Q8B](qualcomm-boards.md): 2.4 times as fast as an RK3588 on all cores (computed from one tester's Geekbench 6 [11]), for less than the T6-LTS |

## Which Linux: the point that decides

| System | ROS 2 | The NPU with Rockchip's tools |
|---|---|---|
| **FriendlyElec's Ubuntu 24.04,** kernel 6.1 [1][2] | **Jazzy from ready packages** | yes, its wiki has a guide [12], shown there on another of its boards |
| [Armbian](https://armbian.com/boards/nanopi-m5) with Ubuntu 26.04, kernel "vendor" 6.1 [3][4] | Lyrical from ready packages | the driver is in it; the rest you install yourself [5] |
| Armbian with Ubuntu 26.04, kernel "current" 6.18, **the image it recommends** [3][4] | Lyrical from ready packages | **not as it comes:** the driver is in the vendor kernel [5]. For the RK3588 volunteers offer [Rockchip's driver for new kernels](https://github.com/lurenJBD/rknpu-mainline-dkms), tried on an Orange Pi 5 Plus only; for the RK3576 we found none that works |
| Radxa's own system for its ROCK 5 boards | Humble, which its guide builds from source [6] | yes |

- **Take the "vendor" kernel when you want the NPU.** Armbian marks the newer kernel as the tested one. It is good for a robot without a network on board, but Rockchip's tools find no chip there until you add a driver.
- **Python fits by luck.** Rockchip's library ends at Python 3.12 [7][12], and Ubuntu 24.04 has just that. So a detector can be a usual ROS 2 program in Python there (concluded, we have not run it). On Ubuntu 26.04 it cannot: write the node in C++, or run the detector as a program of its own in Python 3.12, as FriendlyElec's guide does there [12].
- **A free driver is on its way:** "Rocket" in the usual Linux kernel runs the NPU of the RK3588, not of the RK3576 [8]. It takes its networks through Mesa and not as RKNN files.
- **Armbian's best mark, "Platinum",** both FriendlyElec boards have [3][4]. The Orange Pi 5 Plus has "Standard".

## Power and plugs

| Board | Supply | Lithium-ion pack that fits full and empty (computed with 4.2 and 3.0 V a cell) |
|---|---|---|
| NanoPi M5 | 6 to 20 V by USB-C [1] | 2 cells, just: they are empty at 6 V. **3 or 4 cells.** Not 5: 21 V when full |
| NanoPC-T6-LTS | 12 V in the shop; its wiki says 5 to 20 V, 12 V advised [2] | **3 or 4 cells** by the wiki. Whoever wants to be sure puts a [converter](../power/voltage-converter.md) to 12 V before it |

- **A USB-C plug shakes loose.** Hold its cable at the board. The T6 has a screw terminal beside its round plug.
- **No CAN** in the lists of pins of either board. Take a [USB adapter](../communication/can.md).
- **More speed for networks:** a card in the M.2 slot, where the SSD would sit. [Which one, and why seldom](ai-accelerator.md#which-one-or-none).
- **CSI cameras:** FriendlyElec has a guide for one, its own CAM415 [1][2]. For anything else plan with [USB](../sensors/usb-camera.md).
- **Video:** both chips have an encoder for H.264 and H.265, which a Raspberry Pi 5 and an Orin Nano lack.
- **No fan in the box.** The NPU at work without a heat sink slows down.

## Traps

- **The shop preselects the smallest memory.** Choose 8 GB. With 3 or 4 GB a map, Nav2 and a detector do not fit together.
- **Memory is short, and prices of 2025 are gone.** Radxa's ROCK 5B+, 5T and 5C were all sold out at its partner Arace on 2026-12-30. Other sellers had a few, for two to three times the first price. An Orange Pi 5 Ultra with 16 GB cost two and a half times its first price in April 2026 [9].
- **The default passwords stand in the wiki:** user `pi`, password `pi`, and one for `root` [2]. Change both.
- **"6 TOPS" is the whole chip.** One network on one picture uses one core of two (RK3576) or three (RK3588).
- **Storage for the M5:** besides the microSD card and an SSD it takes FriendlyElec's own small UFS module, which its shop sells beside the board. It starts from the card or that module, never from the SSD alone [1].

## Left out

- **Radxa ROCK 5B+, 5T, 5C:** well kept boards, 5B+ and 5T with "Platinum" at Armbian. Hard to get: on 2026-12-30 [RS in Ireland](https://ie.rs-online.com/web/p/rock-sbc-boards/0162223) had the 5B+ with 8 GB and [ameriDroid](https://ameridroid.com/products/radxa-rock-5c-8gb) the 5C with 4 GB, each dearer than a NanoPC-T6-LTS or with half its memory.
- **Orange Pi 5, 5 Plus, 5 Max, 5 Ultra:** cheap and much used. Their maker's site leads to AliExpress and Amazon, and for the [5 Plus](http://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-5-plus.html) it names Ubuntu 22.04 as the newest; take Armbian.
- **Khadas VIM4 and Edge2:** its own shop showed only its "Mind" PCs on 2026-12-30.
- **Boards with the CIX P1,** such as Radxa's Orion O6 and the Orange Pi 6 Plus: fast, but they draw over 15 W at rest [10] and have no Ubuntu that is finished.

## Alternatives

- [Seeed's boxes](seeed-recomputer-without-nvidia.md): the same chips with case, supply, fan, and some with CAN and 9 to 36 V.
- [D-Robotics RDK X5](d-robotics-rdk.md): a faster chip for networks, and CAN, but only Humble.
- [Raspberry Pi 5](raspberry-pi.md): slower, but every guide is written for it.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. FriendlyElec: [NanoPi M5](https://www.friendlyelec.com/index.php?route=product/product&path=69&product_id=309) and [its wiki](https://wiki.friendlyelec.com/wiki/index.php/NanoPi_M5), accessed 2026-12-30
2. FriendlyElec: [NanoPC-T6-LTS](https://www.friendlyelec.com/index.php?route=product/product&path=69&product_id=292) and [its wiki](https://wiki.friendlyelec.com/wiki/index.php/NanoPC-T6), accessed 2026-12-30
3. [Armbian: NanoPi M5](https://www.armbian.com/boards/nanopi-m5), accessed 2026-12-30
4. [Armbian: NanoPC-T6-LTS](https://www.armbian.com/boards/nanopct6-lts), accessed 2026-12-30
5. [Armbian forum: the NPU on a NanoPC-T6 and a NanoPi M5](https://forum.armbian.com/topic/56993-npu-and-rkllm-support-on-rockchip-rk3588-nanopc-t6-and-rk3576-nanopi-m5/), accessed 2026-12-30
6. [Radxa: ROS 2 on the ROCK 5B](https://docs.radxa.com/en/rock5/rock5b/app-development/ros2-humble), accessed 2026-12-30
7. [Rockchip: RKNN-Toolkit2, version 2.5.0](https://github.com/airockchip/rknn-toolkit2), accessed 2026-12-30
8. [Linux: the driver "rocket" for Rockchip's NPU](https://docs.kernel.org/accel/rocket/index.html), accessed 2026-12-30
9. [CNX Software: prices of small computers in 2024 and 2026](https://www.cnx-software.com/2026/04/28/what-a-difference-two-years-make-comparing-sbc-prices-in-2024-and-2026/), accessed 2026-12-30
10. [CNX Software: Radxa Dragon Q8B reviewed, beside an Orion O6](https://www.cnx-software.com/2026/11/30/radxa-dragon-q8b-review-a-qualcomm-snapdragon-8cx-gen-3-sbc-tested-with-armbian-ubuntu-26-04/), accessed 2026-12-30
11. [bret.dk: Radxa Dragon Q8B measured beside other boards](https://bret.dk/radxa-dragon-q8b-a-laptop-cosplaying-as-an-sbc/), accessed 2026-12-30
12. [FriendlyElec: how to use the NPU](https://wiki.friendlyelec.com/wiki/index.php/NPU), accessed 2026-12-30
