---
type: part
name: Mini PCs for robots
summary: "Small desktop PCs with an Intel or AMD chip as a robot's computer: when one beats a Raspberry Pi or a Jetson, how much of it a robot needs, and the point that decides most choices, whether it can run from a battery."
tags: [ros2, nav2, moveit]
keywords: [mini-pc, nuc, intel-nuc, asus-nuc, beelink, mini-s12-pro, eq14, n95, n97, n100, n150, core-ultra, x86, 19v, on-board-computer, industrial-pc]
kind: mini-pc
alternatives: [lattepanda, raspberry-pi, nvidia-jetson-orin]
evidence: researched
last_verified: 2026-12-24
---

# Mini PCs for robots

A whole PC of a hand's size, with the usual Ubuntu and every package made for it. It suits a mobile robot with a lidar, Nav2 and MoveIt, or
one whose joints need a fast and steady control loop. It has no NVIDIA chip, so large networks run elsewhere.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Memory (GB) | Cores | Clock (MHz) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NUC 14 Essential kit (NUC14MNK-B) | ASUS | up to 16 | — | — | — | 19 | 470 | 135 × 115 × 36 | USB, ethernet, Wi-Fi, bluetooth | [$320](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-14-essential/), 2026-12-24 | [2026-12-24](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-14-essential/techspec/) | Sold with an Intel N97, N150, N250 or Core 3 N355, without memory and SSD. Out of stock at the maker's shop on 2026-12-24 |
| NUC 15 Pro | ASUS | up to 96 | — | — | — | 19 | 510 | 117 × 112 × 36.8 | USB, ethernet, Wi-Fi, bluetooth | [$429](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-15-pro/techspec/), 2026-12-24 | [2026-12-24](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-15-pro/techspec/) | The price is the lowest of its versions; the kits come without memory and SSD. Mass and size are those of the flat case. The maker's shop had it out of stock on 2026-12-24 |
| EQ14, Intel N150, 16 GB | Beelink | 16 | 4 | 3,600 | — | — | 490 | 126 × 126 × 39 | USB, ethernet, Wi-Fi, bluetooth | [$359](https://www.bee-link.com/products/beelink-eq14-n150), 2026-12-24 | [2026-12-24](https://www.bee-link.com/products/beelink-eq14-n150) | Its power supply is inside and takes 100-240 V from the wall. With a 500 GB SSD |
| Mini S12 Pro, Intel N100 | Beelink | — | — | — | 8-32 | — | 335 | 115 × 102 × 39.1 | USB, ethernet, Wi-Fi, bluetooth | — | [2026-12-24](https://www.notebookcheck.net/Intel-N100-performance-debut-Beelink-Mini-S12-Pro-mini-PC-review.758950.0.html), a news site's figures | No longer in the maker's shop on 2026-12-24. The power is what a test site measured, at rest and at the most |
| NUC8i3BEH | Intel | up to 32 | 2 | 3,600 | — | — | — | 117 × 112 × 51 | USB, ethernet, Wi-Fi, bluetooth | — | [2026-12-24](https://cdn.shopify.com/s/files/1/1913/0443/files/nuc8i3bek-nuc8i3beh-product-brief.pdf) | An old model that Intel's site no longer shows. ASUS makes the NUC now |
<!-- models:end -->

## Which one

| The robot | Take | Seen in |
|---|---|---|
| Motor control, a lidar, Nav2 | a small chip: Intel N97, N100 or N150 | [TidyBot++](../../robots/tidybot.md): its makers say an N100 is enough for low-level control and draws only 20 W under load [1]. [Berkeley Humanoid Lite](../../robots/berkeley-humanoid-lite.md) walks with an N95 |
| The same with a depth camera, MoveIt and logging | a Core or Core Ultra such as the NUC 15 Pro | [AgiBot X1](../../robots/agibot-x1.md) and [Fourier GR-1](../../robots/fourier-gr-1.md) carry a 13th-generation Core i7 |
| Motor control, a lidar, Nav2 on a 12 V battery | no box: a [LattePanda IOTA](lattepanda.md) with an N150 | it takes 10 to 15 V directly |
| Networks on board | no mini PC: a [Jetson](nvidia-jetson-orin.md), or a laptop with an NVIDIA chip | [Mobile ALOHA](../../robots/mobile-aloha.md) |
| Only servo arms and cameras | a [Raspberry Pi 5](raspberry-pi.md) | [LeKiwi](../../robots/lekiwi.md) |

**Beside a Raspberry Pi 5 with 16 GB** a small mini PC with memory and SSD costs about the same since the price rises of 2026. A NUC kit
looks cheaper than it is: memory, SSD and system come on top.

## Using it

- **Look at the power plug first.** The NUCs take 19 V from an outside brick [2][3], so a [converter](../power/voltage-converter.md) that gives a
  steady 19 V feeds them from a battery. **The Beelink EQ14 has its supply inside and takes only the wall's 100 to 240 V** [4]: on a battery robot it needs an inverter, or somebody
  who opens it.
- **Size the converter for the brick, not for the average.** The brick of the NUC 14 Essential gives 65 W, that of the NUC 15 Pro 90 to 120 W
  [2][3].
- **What a small one draws:** a test site measured the Mini S12 Pro at 8 to 9 W at rest, 20 W at work and 32 W at the most [5].
- **Let it start by itself.** Turn on "power on after power loss" in the BIOS, or the robot needs a finger on its button. Beelink names it "Auto
  Power On" [4].
- **System:** ASUS names Ubuntu 24.04 as supported for both NUCs [2][3], which is what ROS 2 Jazzy wants.
- **CAN and servo buses** come in over USB adapters: Berkeley's robot reaches four CAN buses that way. See
  [Servo adapters](../motor-drivers/servo-adapter.md).

## Traps

- **Plug and socket shake loose.** A barrel plug has no lock. Hold the cable, and screw the PC down by its VESA plate, which the NUCs bring [2][3].
- **The voltage of the battery is not 19 V.** A 6-cell pack goes from about 25 V down to 18 V (computed with 4.2 and 3.0 V a cell), so a converter that
  only steps down fails near the end.
- **Memory has a limit.** The NUC 14 Essential and the EQ14 take 16 GB in one slot, no more [2][4].
- **Old parts lists name PCs that are gone.** Intel's NUC is ASUS's now, and Beelink no longer shows the Mini S12 Pro. Copy the class of
  chip, not the model.

## Alternatives

- [LattePanda](lattepanda.md): the same kind of chips on a bare board that runs from 12 V, with a microcontroller on it.
- [Raspberry Pi 5](raspberry-pi.md): runs from 5 V, draws less, and has pins.
- [NVIDIA Jetson](nvidia-jetson-orin.md): when a network must run on board.
- **[Seeed's small boxes](seeed-recomputer-without-nvidia.md)** with a Rockchip chip or a Raspberry Pi: some run straight from a 24 V battery and have CAN.
- **A [Radxa Dragon Q8B](qualcomm-boards.md):** a laptop's ARM chip on a bare board for 12 to 20 V, without memory card or SSD.
- **An industrial PC** without a fan and with a wide input, such as the one in [Reachy 2](../../robots/reachy.md): for a product.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [TidyBot++ bill of materials, with its notes on the mini PC](https://tidybot2.github.io/docs/bom/), accessed 2026-12-24
2. [ASUS: NUC 14 Essential kit, technical data](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-14-essential/techspec/), accessed 2026-12-24
3. [ASUS: NUC 15 Pro, technical data](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-15-pro/techspec/), accessed 2026-12-24
4. [Beelink: EQ14](https://www.bee-link.com/products/beelink-eq14-n150), accessed 2026-12-24
5. [Notebookcheck: Beelink Mini S12 Pro measured](https://www.notebookcheck.net/Intel-N100-performance-debut-Beelink-Mini-S12-Pro-mini-PC-review.758950.0.html), accessed 2026-12-24
