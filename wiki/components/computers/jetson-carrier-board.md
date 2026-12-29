---
type: part
name: Carrier boards for a Jetson
summary: A bare Jetson module has no plugs - which carrier board gives it power, network, CAN and cameras in a robot, which modules fit the same board, and the voltage of the battery that decides most choices.
tags: [jetson, edge-ai]
keywords: [carrier-board, base-board, yahboom, jetson-orin-nano, orin-nx, agx-orin, thor, t5000, t4000, recomputer, j401, super-j401, j501, reserver-j501, j601, dsboard-ornx, jetson-orin-io-base, gmsl, so-dimm, super-mode, bsp, connect-tech, auvidea]
kind: carrier-board
alternatives: [seeed-recomputer, nvidia-jetson-orin]
evidence: researched
last_verified: 2026-12-29
---

# Carrier boards for a Jetson

NVIDIA sells its [Jetsons](nvidia-jetson-orin.md) as kits for development and as bare modules for robots that are sold. A module is a small card with one connector. The carrier board holds it
and gives it power, USB, network, CAN and cameras. Building one robot for yourself? Take the kit or a [ready box](seeed-recomputer.md), and leave this page.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| JETSON-ORIN-IO-BASE | Waveshare | 9-19 | — | 103 × 90.5 | USB, ethernet, CSI, PCIE, UART, I2C, SPI, GPIO | [$89.99](https://www.waveshare.com/jetson-orin-io-base.htm), 2026-12-29 | [2026-12-29](https://www.waveshare.com/jetson-orin-io-base.htm) | Without module and cooler. Two camera plugs, two M.2 slots for an SSD. Its page names no CAN |
| reComputer Robotics J401 carrier board (114110327) | Seeed Studio | 19-54 | 200 | 115 × 115 × 38 | USB, ethernet, CAN, UART, I2C, PCIE | [$189](https://www.seeedstudio.com/reComputer-Robotics-Carrier-board-p-6442.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Robotics-Carrier-board-p-6442.html) | Without module and cooler. Two CAN buses, two network ports, six USB 3.2 sockets. GMSL2 cameras need an extra board |
| reComputer Super J401 carrier board (100090211) | Seeed Studio | 12-19 | 155.8 | 109 × 113.2 × 33 | USB, ethernet, CSI, CAN, UART, I2C, SPI, GPIO, PCIE | [$159](https://www.seeedstudio.com/reComputer-Super-J401-Carrier-Board-p-6642.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Super-J401-Carrier-Board-p-6642.html) | Without module and cooler. Four CSI camera plugs, two network ports. Its CAN plug carries the logic signal only and needs a transceiver |
| DSBOARD-ORNX | Forecr | 9-32 | 82.8 | 100 × 100 | USB, ethernet, CSI, CAN, RS232, RS422, I2C, SPI, PCIE | — | [2026-12-29](https://www.forecr.io/products/carrier-board-dsboard-ornx) | The maker's shop shows euros only, €251 without module and cooler. Its table says 9-32 V, its text 9-28 V |
| reComputer Mini J501 carrier board (100094378) | Seeed Studio | 19-48 | 90 | 110 × 110 × 38 | USB, ethernet, CAN, RS485, UART, GPIO, PCIE | [$279](https://www.seeedstudio.com/reComputer-Mini-J501-Carrier-Board-without-GMSL-p-6688.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Mini-J501-Carrier-Board-without-GMSL-p-6688.html) | For the AGX Orin 32 and 64 GB, without module and cooler. Two CAN-FD buses, 10 Gbit network. One with plugs for GMSL cameras costs more |
| reServer Industrial J501 carrier board (102991854) | Seeed Studio | 12-36 | 225 | 176 × 163 | USB, ethernet, CAN, RS232, RS422, RS485, GPIO, PCIE, sata | [$379](https://www.seeedstudio.com/reServer-Industrial-J501-Carrier-board-for-Jetson-AGX-Orin-p-5950.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reServer-Industrial-J501-Carrier-board-for-Jetson-AGX-Orin-p-5950.html) | Without module and cooler, with a 24 V adapter but no cord. One CAN bus, one network port of 1 Gbit and one of 10. An extra board brings eight GMSL2 cameras. Seeed has JetPack 6.2 for it, no 7.2 |
| reComputer J601 carrier board (100066562) | Seeed Studio | 19-48 | 312 | 168 × 155 | USB, ethernet, GMSL, CAN, RS485, RS232, I2C, GPIO, PCIE | [$579](https://www.seeedstudio.com/reComputer-J601-Carrier-Board-for-Jetson-AGX-Thor-p-6937.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-J601-Carrier-Board-for-Jetson-AGX-Thor-p-6937.html) | With a T5000 four CAN-FD buses and four network ports of 10 Gbit, with a T4000 two and three. Eight GMSL2 cameras. Without module and cooler. Its text says 168 x 153 mm. Out of stock at the maker's shop on 2026-12-29 |
<!-- models:end -->

## Which modules fit which board

| Connector | Modules | What NVIDIA says about swapping them |
|---|---|---|
| 260 pins, like the memory of a laptop | Orin Nano 4 and 8 GB, Orin NX 8 and 16 GB | the same size and the same pins: any of them fits [1] |
| the same 260 pins, older | Nano, TX2 NX, Xavier NX | they fit each other. **Not the pins of the Orins:** only a board that was made for both takes both [1] |
| 699 pins | AGX Orin 32 GB, 64 GB, Industrial; AGX Xavier | the same size and pins, if the board uses the fast lanes for USB, PCIe and network alike [1] |
| 699 pins | T5000, T4000 | they fit each other. **An AGX Orin has the same size, but other pins** [1] |

**So a Thor never goes onto a board for the AGX Orin.** Both measure 100 x 87 mm and have 699 pins [2][3], and even the same connector [15], so the wrong one goes in.
For the T3000, about half as large, and the T2000 NVIDIA had published no connector on 2026-12-29.

## Which one

What to take is our own judgement from the makers' figures.

| The robot | Take |
|---|---|
| A trial, or a small robot on 12 to 16 V without CAN | Waveshare's JETSON-ORIN-IO-BASE: the cheapest here, as NVIDIA's kit but bare. For CAN add a [USB adapter](../communication/can.md) |
| A small robot with four CSI cameras, or an Orin NX at full speed, on a battery of 4 cells | Seeed's Super J401. Its CAN plug needs a [transceiver](../communication/can.md) |
| A driving robot with motors on CAN and a 24 V battery (6 cells) | Forecr's DSBOARD-ORNX |
| The same with 7 to 12 cells, or with 8 LiFePO4 cells | Seeed's Robotics J401: two CAN buses, two network ports, GMSL as an extra. A 6-cell pack falls below its 19 V before it is empty |
| A humanoid or a dog with an AGX Orin | Seeed's Mini J501: 110 x 110 mm, two CAN-FD buses |
| A large robot with an AGX Orin and a 24 V battery (6 cells) | Seeed's reServer Industrial J501: larger, one CAN bus, GMSL as an extra, and no JetPack 7.2 from Seeed on 2026-12-29 [17] |
| A robot with a Thor, many joints and cameras | Seeed's J601: eight GMSL2 cameras, and four CAN-FD buses with a T5000, but only two with a T4000 [16] |

**The battery decides.** Compare it full and empty, at 4.2 and 3.0 V for each lithium-ion cell in a row (computed):

| Board | Takes [4][5][6][7][8][18][19] | Packs that stay inside | Packs that do not |
|---|---|---|---|
| Waveshare | 9 to 19 V | 4 cells; 3 cells only until they are nearly empty (9.0 V) | 5 cells: 21 V when full |
| Super J401 | 12 to 19 V | 4 cells, just: they are empty at 12.0 V | 3 cells, 5 cells |
| DSBOARD-ORNX | 9 to 32 V in its table, 9 to 28 V in its text | 4 to 6 cells; 3 as above | 7 cells reach 29.4 V: ask the maker |
| reServer Industrial J501 | 12 to 36 V | 4 to 8 cells | 9 cells reach 37.8 V |
| Robotics J401 | 19 to 54 V | 7 to 12 cells | 6 cells fall to 18 V when empty; 13 cells, sold as "48 V", reach 54.6 V |
| Mini J501, J601 | 19 to 48 V in the table, "max 54 V" in the text | 7 to 11 cells | 6 cells, as above; 12 cells reach 50.4 V, over the 48 V of the table: ask the maker; 13 cells reach 54.6 V |

The table is for lithium-ion. Eight LiFePO4 cells, also sold as 24 V, reach 29.2 V (computed at 3.65 V a cell): too much for the careful value of the DSBOARD-ORNX, right for all Seeed boards but the Super J401.

Motors that brake push the voltage of the battery up. Stay well below the limit, or put a [converter](../power/voltage-converter.md) between them.

## Using it

- **Add up the whole price.** Module, board, cooler and an NVMe SSD: the Orin Nano and NX have no storage of their own [2]. A [ready box from Seeed](seeed-recomputer.md) is often the shorter way.
- **Ask for the maker's own JetPack.** The board needs its maker's version of NVIDIA's Linux, or plugs stay dead. NVIDIA describes what must be changed for a foreign board [9]. Seeed has JetPack 7.2 for the
  Robotics J401 [10], the Super J401 [17] and the Mini J501 [11], Forecr names 5, 6 and 7 for the DSBOARD-ORNX [6].
- **After a jump from JetPack 6 to 7** the drivers for cameras, WiFi and field buses must be built again [12].
- **Cameras far from the computer** want GMSL2, which is made for longer cables than the CSI plug of a small camera [1]. Look first [which camera runs on which board](../sensors/gmsl-camera.md#what-runs-where).

## Traps

- **"Super" is not for every board.** For the full 40 W of an Orin NX the board must feed the module with a higher voltage, and the cooler must take away 40 W [1]. Seeed warns that this mode **may damage an Orin NX for
  good on its older reComputer J401 board**, whose cooling is too weak [13]. The Robotics J401 and the Super J401 are made for it, with a cooler of your own [5][18].
  Waveshare's page does not say whether its board can do it. Yahboom's carrier for the Orin Nano and NX, built after NVIDIA's own and also for 9 to 19 V, names 45 W and Super mode, for two fifths more money than Waveshare's [21].
- **The price is that of the board alone.** Module, cooler and SSD come on top, for all of them.
- **CAN on the module is not CAN at a plug.** Every Orin module has a CAN controller [2]; the board needs a transceiver and a plug too. Look for "CAN" in the board's own list, and then
  whether a transceiver is behind it: on Seeed's Super J401 and its older J401 there is none [20].

## More makers

Forecr, Connect Tech and Auvidea make many more, also for the AGX Orin and Thor, some with locking plugs or for trains and drones. Connect Tech has a list of which of its boards replaces which old one [14].
Their prices are not compared here.

## Sources

1. [NVIDIA: Jetson FAQ, "Are all Jetson modules compatible?" and Super Mode](https://developer.nvidia.com/embedded/faq), accessed 2026-12-29
2. [NVIDIA: Jetson Orin family table](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/), accessed 2026-12-29
3. [NVIDIA: Jetson Thor](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/), accessed 2026-12-29
4. [Waveshare: JETSON-ORIN-IO-BASE](https://www.waveshare.com/jetson-orin-io-base.htm), accessed 2026-12-29
5. [Seeed: reComputer Robotics J401 carrier board](https://www.seeedstudio.com/reComputer-Robotics-Carrier-board-p-6442.html), accessed 2026-12-29
6. [Forecr: DSBOARD-ORNX](https://www.forecr.io/products/carrier-board-dsboard-ornx), accessed 2026-12-29
7. [Seeed: reComputer Mini J501 carrier board](https://www.seeedstudio.com/reComputer-Mini-J501-Carrier-Board-without-GMSL-p-6688.html), accessed 2026-12-29
8. [Seeed: reComputer J601 carrier board](https://www.seeedstudio.com/reComputer-J601-Carrier-Board-for-Jetson-AGX-Thor-p-6937.html), accessed 2026-12-29
9. [NVIDIA: Jetson Linux 39.2.2, bring-up of the Orin NX and Nano on another board](https://docs.nvidia.com/jetson/archives/r39.2.2/DeveloperGuide/HR/JetsonModuleAdaptationAndBringUp/JetsonOrinNxNanoSeries.html), accessed 2026-12-29
10. [Seeed: getting started with the Robotics J401](https://wiki.seeedstudio.com/recomputer_robotics_j401_getting_started/), accessed 2026-12-29
11. [Seeed: getting started with the Mini J501](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/), accessed 2026-12-29
12. [Seeed: JetPack 7.2 hub](https://wiki.seeedstudio.com/jetpack_7_2_resource_hub/), accessed 2026-12-29
13. [Seeed: flash JetPack to the reComputer J401](https://wiki.seeedstudio.com/reComputer_J4012_Flash_Jetpack/), accessed 2026-12-29
14. [Connect Tech: from Xavier and TX2 to Orin](https://connecttech.com/jetson-xavier-eol-migration-guide/), accessed 2026-12-29
15. [NVIDIA: from AGX Orin to Thor, application note DA-11926-001](https://developer.nvidia.com/downloads/assets/embedded/secure/jetson/thor/docs/jetson-orin-thor-migration-application-note_da.pdf), accessed 2026-12-29
16. [Seeed: hardware of the reComputer J601](https://wiki.seeedstudio.com/jetson/recomputer_robotics_j601/hardware_and_interface_usage/), accessed 2026-12-29
17. [Seeed: JetPack images for each product](https://wiki.seeedstudio.com/flash/jetpack_to_selected_product/), accessed 2026-12-29
18. [Seeed: reComputer Super J401 carrier board](https://www.seeedstudio.com/reComputer-Super-J401-Carrier-Board-p-6642.html), accessed 2026-12-29
19. [Seeed: reServer Industrial J501 carrier board](https://www.seeedstudio.com/reServer-Industrial-J501-Carrier-board-for-Jetson-AGX-Orin-p-5950.html), accessed 2026-12-29
20. [Seeed: hardware of the reComputer Super](https://wiki.seeedstudio.com/recomputer_jetson_super_hardware_interfaces_usage/) and [of the older J401](https://wiki.seeedstudio.com/J401_carrierboard_Hardware_Interfaces_Usage/), accessed 2026-12-29
21. [Yahboom: Jetson carrier boards](https://www.yahboom.store/products/jetson-carrier-board), figures in its pictures, accessed 2026-12-29
