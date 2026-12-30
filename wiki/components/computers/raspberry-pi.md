---
type: part
name: Raspberry Pi 5
summary: The small Linux computer inside most open robots, four 2.4 GHz cores with 1 to 16 GB of memory, much dearer since the price rises of 2026; enough for ROS 2, Nav2 and as the link between a robot and a stronger PC, not for running large learned policies.
tags: [ros2, raspberry-pi]
keywords: [raspberry-pi-5, raspberry-pi-4, compute-module-4, compute-module-5, cm4, cm5, ai-hat, hailo, raspberry-pi-zero-2-w, sbc, arm, linux, ubuntu, nav2, lerobot, usb-power]
kind: [single-board-computer, ai-accelerator]
alternatives: [nvidia-jetson-orin, mini-pc, lattepanda]
evidence: researched
last_verified: 2026-12-24
---

# Raspberry Pi 5

A credit-card computer that runs Linux, ROS 2 and everything people write for it. One robot in six in this wiki carries a Raspberry Pi. It
talks to servos, cameras and lidar on board, while a PC with a graphics card does the learning.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Single-board computer**

| Model | Memory (GB) | Cores | Clock (MHz) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| Raspberry Pi 5, 4 GB | 4 | 4 | 2,400 | 5 | — | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, PCIE, UART, I2C, SPI, GPIO | [$110](https://www.pishop.us/product/raspberry-pi-5-4gb/), 2026-12-23 | [2026-12-23](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf) | — |
| Raspberry Pi 5, 8 GB | 8 | 4 | 2,400 | 5 | — | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, PCIE, UART, I2C, SPI, GPIO | [$175](https://www.pishop.us/product/raspberry-pi-5-8gb/), 2026-12-23 | [2026-12-23](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf) | — |
| Raspberry Pi 5, 16 GB | 16 | 4 | 2,400 | 5 | — | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, PCIE, UART, I2C, SPI, GPIO | [$385](https://www.pishop.us/product/raspberry-pi-5-16gb/), 2026-12-23 | [2026-12-23](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf) | — |
| Raspberry Pi Zero 2 W | 0.5 | 4 | 1,000 | 5 | 65 × 30 | USB, Wi-Fi, bluetooth, CSI, GPIO | [$17.25](https://www.pishop.us/product/raspberry-pi-zero-2-w/), 2026-12-24 | [2026-12-24](https://datasheets.raspberrypi.com/rpizero2/raspberry-pi-zero-2-w-product-brief.pdf) | Out of stock at this shop on 2026-12-24 |
| Raspberry Pi 4 Model B, 4 GB | 4 | 4 | 1,800 | 5 | — | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, UART, I2C, SPI, GPIO | [$100](https://www.pishop.us/product/raspberry-pi-4-model-b-4gb/), 2026-12-24 | [2026-12-24](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-product-brief.pdf) | — |
| Compute Module 4, 4 GB, with 16 GB flash and Wi-Fi (CM4104016) | 4 | 4 | 1,500 | 5 | 55 × 40 | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, PCIE, GPIO | [$120](https://datasheets.raspberrypi.com/cm4/cm4-product-brief.pdf), 2026-12-24 | [2026-12-24](https://datasheets.raspberrypi.com/cm4/cm4-product-brief.pdf) | Needs a carrier board. The price is the maker's list price of July 2026 |
| Compute Module 5, 4 GB, with 32 GB flash and Wi-Fi (CM5104032) | 4 | 4 | 2,400 | 5 | 55 × 40 × 4.7 | USB, ethernet, Wi-Fi, bluetooth, CSI, DSI, PCIE, UART, I2C, SPI, GPIO | [$140](https://datasheets.raspberrypi.com/cm5/cm5-product-brief.pdf), 2026-12-24 | [2026-12-24](https://datasheets.raspberrypi.com/cm5/cm5-product-brief.pdf) | Needs a carrier board. The price is the maker's list price of November 2026 |

**AI accelerator**

| Model | AI speed (TOPS) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|
| AI HAT+, 13 TOPS | 13 | PCIE | [$76.95](https://www.pishop.us/product/raspberry-pi-ai-hat-13-tops/), 2026-12-24 | [2026-12-24](https://datasheets.raspberrypi.com/ai-hat-plus/raspberry-pi-ai-hat-plus-product-brief.pdf) | Only for the Raspberry Pi 5, whose one PCIe port it takes |
| AI HAT+, 26 TOPS | 26 | PCIE | [$119.95](https://www.pishop.us/product/raspberry-pi-ai-hat-26-tops/), 2026-12-24 | [2026-12-24](https://datasheets.raspberrypi.com/ai-hat-plus/raspberry-pi-ai-hat-plus-product-brief.pdf) | Only for the Raspberry Pi 5, whose one PCIe port it takes. Out of stock at this shop on 2026-12-24 |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| Raspberry Pi 5, 4 GB; Raspberry Pi 5, 8 GB; Raspberry Pi 5, 16 GB | [STEP](https://datasheets.raspberrypi.com/rpi5/RaspberryPi5-step.zip), licence MIT | 85 × 56 × 1.28 | 4 × Ø2.7, 58 × 49 apart, the first at (3.5, 3.5) | 16.22 above, 1.48 below | 0.45 past the left edge, 3.07 past the right edge, 1.63 past the lower edge. The board has two more holes of 3.1 mm, at (3.5, 9.5) and (61.5, 46.5) |
| Raspberry Pi Zero 2 W | [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/pizero2w.step), by sin1’s studio | 65 × 30 × 1.4 | 4 × Ø2.75, 58 × 23 apart, the first at (3.5, 3.5) | 3.3 above, 0 below | 1.2 past the lower edge. Heights of small parts are estimated by the author, and the diameter of the holes too. The rest is that of the maker's drawing |
| Raspberry Pi 4 Model B, 4 GB | [DXF](https://pip-assets.raspberrypi.com/categories/545-raspberry-pi-4-model-b/documents/RP-008342-DS-1-raspberry-pi-4-mechanical-drawing.dxf), We found no 3D file of it by Raspberry Pi, its PDF drawing gives the heights | 85 × 56 | 4 × Ø2.7, 58 × 49 apart, the first at (3.5, 3.5) | 16 above | From the maker's drawing. USB and network plugs stand out at the right edge, power and HDMI at the lower one, without a number |
| Compute Module 4, 4 GB, with 16 GB flash and Wi-Fi (CM4104016) | [STEP](https://datasheets.raspberrypi.com/cm4/CM4-step.zip), the file shows no holes, the data sheet has four for M2.5 screws, 3.5 mm from the edges | — | — | — | — |
| Compute Module 5, 4 GB, with 32 GB flash and Wi-Fi (CM5104032) | [STEP](https://pip-assets.raspberrypi.com/categories/1096-design-files/documents/RP-007222-DD-2-rpi-cm5%203D_STEP.zip) | 55 × 40 × 1.08 | 4 × Ø2.7, 48 × 33 apart, the first at (3.5, 3.5) | 2.4 above, 1.14 below | The file draws the board 1.08 mm thick, the data sheet says 1.24 mm |
<!-- models:end -->

## Specs

| Spec | Value | Source |
|---|---|---|
| Processor | Cortex-A76 | [1] |
| Memory | 1, 2, 4, 8 or 16 GB | [1] |
| Network, PCIe | Ethernet at 1 Gbit/s; one lane of PCIe 2.0 | [1] |
| USB | two USB 3 ports, 5 Gbit/s each at the same time, and two USB 2 | [1] |
| Supply | 5 V, 5 A over USB-C. All USB devices together get 1.6 A, **only 0.6 A when the supply gives less than 5 A** | [1][2] |
| Draw | about 0.8 A for the board alone at work | [2] |
| Made until | at least January 2036 | [1] |

**Prices rose three times in 2026, because memory is short.** On 2026-12-23
Adafruit asked 18 % more than PiShop.us for the 4 GB board [3][4], 14 % more for the 8 GB one [5][6] and the same for the 16 GB one [7][8]
(computed). The 16 GB board cost less than a third of today's price at its launch in January 2025 [9].

- **4 GB** is enough for servos, cameras and a link to a PC, as in [LeKiwi](../../robots/lekiwi.md).
- **8 GB** is enough for ROS 2 with a lidar, SLAM and Nav2.
- **The Raspberry Pi 4** costs little less than the 5 with the same memory. Take it only for a robot whose software or board asks for it, such
  as [TurtleBot 4](../../robots/turtlebot.md) or [Upkie](../../robots/upkie.md). It is made until at least January 2034 [10].
- **A Compute Module** is for a circuit board of your own: it has no plugs, only two connectors below. Seeed sells it as a [ready box](seeed-recomputer-without-nvidia.md) with CAN, a Hailo-8 and a plug for 9 to 36 V. [Reachy Mini](../../robots/reachy-mini.md) has a
  CM4 inside.
- **16 GB** is seldom worth it: a [Jetson Orin Nano Super](nvidia-jetson-orin.md) costs about the same.

## Using it

- **System:** Ubuntu 24.04 for ROS 2 Jazzy without tricks. Raspberry Pi OS needs [Docker](../../software/ros2/docker.md) for ROS 2.
- **Power from a battery:** a [converter](../power/voltage-converter.md) that holds 5.1 V at 5 A. Most do not tell the Pi that they can give 5 A, and then it cuts its USB
  ports to 0.6 A. Set `usb_max_current_enable=1` in its boot file when you are sure of the converter.
- **Cooling:** fit the fan. Inside a closed body it slows down without one.
- **Camera:** [Raspberry Pi cameras](../sensors/raspberry-pi-camera.md) on the flat cable, or [USB cameras](../sensors/usb-camera.md).
- **Storage:** a small SSD on the PCIe port or USB. Memory cards wear out when a robot logs data.

## Traps

- **Cameras and a lidar vanish when a motor starts.** It is nearly always the supply. Give the Pi its own converter, not the servos' rail.
- **Two depth cameras are too many** for its USB power and processor. One works.
- **No graphics card.** The AI HAT+ runs networks made for its Hailo chip, such as finding objects or poses [11], not a CUDA program. A ZED camera, Isaac ROS and most learned policies want NVIDIA. Run the policy on a PC over the network.
- **Do not cut its power while it writes.** Shut down first, or make the file system read-only.

## Alternatives

- [NVIDIA Jetson](nvidia-jetson-orin.md): when a network must run on board.
- **A [mini PC](mini-pc.md)** with an Intel or AMD chip: with a small N100 about 1.6 times as fast on all cores (computed from one tester's Geekbench 6 [12]), with a Core chip more. Most want 19 V, and at work they draw 15 to 60 W.
- **A [LattePanda](lattepanda.md):** the same small Intel chips on a bare board that takes 12 V from the battery.
- **A [NanoPi M5](rockchip-boards.md)** with a Rockchip chip: cheaper than a Pi 5 with the same 8 GB, with Ubuntu 24.04, a supply of 6 to 20 V and a chip that finds things in pictures. Far fewer guides are written for it.
- **No computer on board:** an [ESP32-S3](../microcontrollers/espressif-esp32-s3.md) with micro-ROS, and a PC that thinks.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [Raspberry Pi 5 product brief](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf), accessed 2026-12-23
2. [Raspberry Pi documentation: power supply](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#power-supply), accessed 2026-12-23
3. [PiShop.us: Raspberry Pi 5, 4 GB](https://www.pishop.us/product/raspberry-pi-5-4gb/), accessed 2026-12-23
4. [Adafruit: Raspberry Pi 5, 4 GB](https://www.adafruit.com/product/5812), accessed 2026-12-23
5. [PiShop.us: Raspberry Pi 5, 8 GB](https://www.pishop.us/product/raspberry-pi-5-8gb/), accessed 2026-12-23
6. [Adafruit: Raspberry Pi 5, 8 GB](https://www.adafruit.com/product/5813), accessed 2026-12-23
7. [PiShop.us: Raspberry Pi 5, 16 GB](https://www.pishop.us/product/raspberry-pi-5-16gb/), accessed 2026-12-23
8. [Adafruit: Raspberry Pi 5, 16 GB](https://www.adafruit.com/product/6125), accessed 2026-12-23
9. [TechRadar: the 16 GB Pi 5 costs three times its launch price](https://www.techradar.com/pro/raspberry-pi-5-price-hike-means-the-16gb-model-now-costs-three-times-what-it-did-at-launch-and-of-course-the-global-ram-shortage-is-to-blame), accessed 2026-12-23
10. [Raspberry Pi 4 Model B product brief](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-product-brief.pdf), accessed 2026-12-24
11. [Raspberry Pi AI HAT+ product brief](https://datasheets.raspberrypi.com/ai-hat-plus/raspberry-pi-ai-hat-plus-product-brief.pdf), accessed 2026-12-24
12. [J. Geerling's measurements: Raspberry Pi 5](https://github.com/geerlingguy/sbc-reviews/issues/21) and [an Intel N100](https://github.com/geerlingguy/sbc-reviews/issues/42), accessed 2026-12-29
