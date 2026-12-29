---
type: part
name: Seeed reComputer
summary: Seeed's ready computers for a robot, with an NVIDIA Jetson, a Rockchip chip or a Raspberry Pi inside - the right box from three questions, which module, which battery and which cameras, then which have a fan, a WiFi card, a real CAN plug and JetPack 7.2.
tags: [jetson, edge-ai, nvidia-gpu, ros2]
keywords: [seeed, recomputer, reserver, reserver-industrial, recomputer-classic, recomputer-super, recomputer-robotics, recomputer-mini, recomputer-industrial, recomputer-rugged, j3010, j3011, j4011, j4012, j5011, j5012, j6014, j6015, j401, j501, j601, gmsl, gmsl2, poe, fanless, ip66, zed-box, dsbox-ornx, box-pc, recomputer-rk, recomputer-r, rk3576, rk3588, hailo-8]
kind: gpu-module
alternatives: [seeed-recomputer-without-nvidia, nvidia-jetson-orin, jetson-carrier-board, mini-pc]
evidence: researched
last_verified: 2026-12-29
---

# Seeed reComputer

A bare [Jetson](nvidia-jetson-orin.md) module needs a board, a cooler, an SSD and a case. Seeed sells all of that as one box, with NVIDIA's Linux on it. The boxes differ in the module, the battery they take,
the cameras they read and the plugs for motors. With the same module most compute alike; the older ones and those without a fan hold an Orin NX back.

**The number says the module:** J30 is an Orin Nano, J40 an Orin NX, J50 an AGX Orin, J60 a Thor. J3011 and J4011 have 8 GB of memory, J4012 16, J5011 32, J5012 and J6014 64, J6015 128.
The name before it, such as Super or Robotics, says the board and the case.

**Boxes of the same name without NVIDIA** have RK or R in the number: a Rockchip chip, or a Raspberry Pi with a Hailo-8. They cost less and take more kinds of battery, but run no CUDA. They stand in the two tables below;
when one of them is the better choice, and their figures and prices, is on [their own page](seeed-recomputer-without-nvidia.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Memory (GB) | AI speed (TOPS) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| reComputer Classic J3011 | Seeed Studio | 8 | 67 | 9-19 | 451.9 | 130 × 120 × 58.5 | USB, ethernet, Wi-Fi, bluetooth, CSI, CAN, UART, I2C, SPI, GPIO | [$749](https://www.seeedstudio.com/reComputer-J3011-p-5590.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-J3011-p-5590.html) | Ships with JetPack 5.1; 67 TOPS only from JetPack 6.2 on, 40 before. SSD of 128 GB, WiFi card and power adapter inside, no power cord. CAN without a transceiver. The mass is from Seeed's product guide, which gives the same one for every Classic with an Orin Nano or NX |
| reComputer Classic J4012 | Seeed Studio | 16 | 100 | 9-19 | 451.9 | 130 × 120 × 58.5 | USB, ethernet, CSI, CAN, UART, I2C, SPI, GPIO | [$1,399](https://www.seeedstudio.com/reComputer-J4012-p-5586.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-J4012-p-5586.html) | No Super mode: 100 TOPS, not 157, and forcing it may damage the module. Ships with JetPack 5.1. SSD of 128 GB and power adapter inside, no WiFi card. CAN without a transceiver. The mass is from Seeed's product guide |
| reComputer Super J3011 | Seeed Studio | 8 | 67 | 12-19 | 1,110 | 130 × 120 × 66 | USB, ethernet, CSI, CAN, UART, I2C, SPI, GPIO | [$769](https://www.seeedstudio.com/reComputer-Super-J3011-p-6444.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Super-J3011-p-6444.html) | Four CSI camera plugs, two network ports, SSD of 128 GB. No WiFi card, no power adapter. CAN without a transceiver |
| reComputer Super J4011 | Seeed Studio | 8 | 117 | 12-19 | 1,110 | 130 × 120 × 66 | USB, ethernet, CSI, CAN, UART, I2C, SPI, GPIO | [$1,049](https://www.seeedstudio.com/reComputer-Super-J4011-p-6445.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Super-J4011-p-6445.html) | Four CSI camera plugs, two network ports, SSD of 128 GB. No WiFi card, no power adapter. CAN without a transceiver |
| reComputer Super J4012 | Seeed Studio | 16 | 157 | 12-19 | 1,110 | 130 × 120 × 66 | USB, ethernet, CSI, CAN, UART, I2C, SPI, GPIO | [$1,449](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html) | Four CSI camera plugs, two network ports, SSD of 128 GB. No WiFi card, no power adapter. CAN without a transceiver |
| reComputer Robotics J3011 | Seeed Studio | 8 | 67 | 19-54 | 1,100 | 130 × 120 × 66 | USB, ethernet, CAN, UART, I2C | [$789](https://www.seeedstudio.com/reComputer-Robotics-J3011-p-6503.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Robotics-J3011-p-6503.html) | Two CAN buses with transceivers, two network ports, SSD of 128 GB. No WiFi card, no power adapter. With the board for four GMSL2 cameras it cost $819 on 2026-12-29 |
| reComputer Robotics J4011 | Seeed Studio | 8 | 117 | 19-54 | 1,100 | 130 × 120 × 66 | USB, ethernet, CAN, UART, I2C | [$1,119](https://www.seeedstudio.com/reComputer-Robotics-J4011-p-6504.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Robotics-J4011-p-6504.html) | Two CAN buses with transceivers, two network ports, SSD of 128 GB. No WiFi card, no power adapter. The board for four GMSL2 cameras is extra |
| reComputer Robotics J4012 | Seeed Studio | 16 | 157 | 19-54 | 1,100 | 130 × 120 × 66 | USB, ethernet, CAN, UART, I2C | [$1,599](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html) | Two CAN buses with transceivers, two network ports, SSD of 128 GB. No WiFi card, no power adapter. With the board for four GMSL2 cameras it cost $1,639 on 2026-12-29 |
| reComputer Industrial J3011 | Seeed Studio | 8 | 40 | 12-24 | 1,570 | 159 × 155 × 57 | USB, ethernet, CSI, CAN, RS232, RS422, RS485, GPIO | [$999](https://www.seeedstudio.com/reComputer-Industrial-J3011-p-5682.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Industrial-J3011-p-5682.html) | Fanless, IP40. Ships with JetPack 5.1. One of its two network ports feeds a PoE camera. SSD of 128 GB and 19 V adapter inside, no power cord. WiFi only on a custom order |
| reComputer Industrial J4011 | Seeed Studio | 8 | 70 | 12-24 | 1,570 | 159 × 155 × 57 | USB, ethernet, CSI, CAN, RS232, RS422, RS485, GPIO | [$1,299](https://www.seeedstudio.com/reComputer-Industrial-J4011-p-5681.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Industrial-J4011-p-5681.html) | Fanless, IP40. Ships with JetPack 5.1. One of its two network ports feeds a PoE camera. SSD of 128 GB and 19 V adapter inside, no power cord. WiFi only on a custom order |
| reComputer Industrial J4012 | Seeed Studio | 16 | 100 | 12-24 | 1,570 | 159 × 155 × 57 | USB, ethernet, CSI, CAN, RS232, RS422, RS485, GPIO | [$1,749](https://www.seeedstudio.com/reComputer-Industrial-J4012-p-5684.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Industrial-J4012-p-5684.html) | Fanless, IP40. Ships with JetPack 5.1. One of its two network ports feeds a PoE camera. SSD of 128 GB and 19 V adapter inside, no power cord. WiFi only on a custom order |
| reServer Industrial J4012 | Seeed Studio | 16 | 100 | 12-36 | 2,800 | 194.33 × 187 × 95.5 | USB, ethernet, CAN, RS232, RS422, RS485, GPIO | [$1,899](https://www.seeedstudio.com/reServer-industrial-J4012-p-5747.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reServer-industrial-J4012-p-5747.html) | Fanless. Ships with JetPack 5.1. Five network ports, four of them with PoE; two drive bays. No CSI plug. SSD of 128 GB and 24 V adapter inside, no power cord. The J3011 with an Orin Nano 8 GB cost $1,199 on 2026-12-29 |
| reComputer Rugged J3011 | Seeed Studio | 8 | 40 | 19-48 | 3,500 | 210 × 190 × 95 | USB, ethernet, Wi-Fi, bluetooth, CAN, RS232, RS422, RS485, GPIO | [$1,299](https://www.seeedstudio.com/reComputer-Rugged-J3011-p-6921.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Rugged-J3011-p-6921.html) | IP66, fanless, plugs that lock (M12). Five network ports, four of them with PoE; two CAN buses. SSD of 128 GB and WiFi card inside. Its bottom plate is 250 x 210 mm. Seeed has only JetPack 5.1.3 for it |
| reComputer Rugged J4012 | Seeed Studio | 16 | 100 | 19-48 | 3,500 | 210 × 190 × 95 | USB, ethernet, Wi-Fi, bluetooth, CAN, RS232, RS422, RS485, GPIO | [$2,299](https://www.seeedstudio.com/reComputer-Rugged-J4012-p-6920.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Rugged-J4012-p-6920.html) | IP66, fanless, plugs that lock (M12). Five network ports, four of them with PoE; two CAN buses. SSD of 128 GB and WiFi card inside. Its bottom plate is 250 x 210 mm. Seeed has only JetPack 5.1.3 for it |
| reComputer Mini J5011 | Seeed Studio | 32 | 200 | 19-48 | 1,315 | 119 × 119 × 100 | USB, ethernet, CAN, RS485, GPIO | [$2,859](https://www.seeedstudio.com/reComputer-Mini-J5011-p-6879.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Mini-J5011-p-6879.html) | Two CAN-FD buses, 10 Gbit network. The text allows 54 V at most. SSD of 128 GB inside. No WiFi card, no power adapter. With the board for eight GMSL2 cameras it cost $2,959 on 2026-12-29. Seeed gives 200 TOPS; the 241 of JetPack 7.2 are not promised for it |
| reComputer Mini J5012 | Seeed Studio | 64 | 275 | 19-48 | 1,315 | 119 × 119 × 100 | USB, ethernet, CAN, RS485, GPIO | [$4,479](https://www.seeedstudio.com/reComputer-Mini-J5012-p-6877.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Mini-J5012-p-6877.html) | Two CAN-FD buses, 10 Gbit network. The text allows 54 V at most. SSD of 128 GB inside. No WiFi card, no power adapter. With the board for eight GMSL2 cameras it cost $4,579 on 2026-12-29 |
| reComputer Robotics J5011 with GMSL | Seeed Studio | 32 | 200 | 19-48 | 2,950 | 210 × 180 × 87 | USB, ethernet, GMSL, CAN, RS232, RS422, RS485, I2C, SPI, GPIO | [$3,159](https://www.seeedstudio.com/reComputer-Robotics-J5011-with-GMSL-extension-board-p-6681.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Robotics-J5011-with-GMSL-extension-board-p-6681.html) | Eight GMSL2 cameras, four CAN-FD buses, one network port of 10 Gbit and four of 1 Gbit, two SSD slots, one with 128 GB. No WiFi card, no power adapter |
| reComputer Robotics J5012 with GMSL | Seeed Studio | 64 | 275 | 19-48 | 2,950 | 210 × 180 × 87 | USB, ethernet, GMSL, CAN, RS232, RS422, RS485, I2C, SPI, GPIO | [$4,699](https://www.seeedstudio.com/reComputer-Robotics-J5012-with-GMSL-extension-board-p-6682.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Robotics-J5012-with-GMSL-extension-board-p-6682.html) | Eight GMSL2 cameras, four CAN-FD buses, one network port of 10 Gbit and four of 1 Gbit, two SSD slots, one with 128 GB. No WiFi card, no power adapter |
| reComputer Classic J5011 | Seeed Studio | 32 | 241 | 9-20 | — | 110 × 110 × 73 | USB, ethernet, Wi-Fi, bluetooth, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$2,699](https://www.seeedstudio.com/reComputer-Classic-J5011-p-6880.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Classic-J5011-p-6880.html) | Built like NVIDIA's own kit, with a PCIe slot and a 40-pin header. SSD of 128 GB, WiFi card and 19 V adapter with cords inside. CAN without a transceiver. One year of warranty. 241 TOPS only with JetPack 7.2, 200 as it comes |
| reComputer Classic J5012 | Seeed Studio | 64 | 275 | 9-20 | — | 110 × 110 × 73 | USB, ethernet, Wi-Fi, bluetooth, CSI, PCIE, CAN, UART, I2C, SPI, GPIO | [$3,999](https://www.seeedstudio.com/reComputer-Classic-J5012-p-6881.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Classic-J5012-p-6881.html) | Built like NVIDIA's own kit, with a PCIe slot and a 40-pin header. SSD of 128 GB, WiFi card and 19 V adapter with cords inside. CAN without a transceiver. One year of warranty |
| reComputer J6014 | Seeed Studio | 64 | — | 19-48 | — | 178 × 160 × 98 | USB, ethernet, GMSL, CAN, RS232, RS422, RS485, I2C, GPIO | [$5,999](https://www.seeedstudio.com/reComputer-J6014-p-7069.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-J6014-p-7069.html) | Two CAN-FD buses, three network ports of 10 Gbit. Eight GMSL2 cameras. Ships with JetPack 7.2, SSD of 1 TB and 24 V adapter. No WiFi card. Seeed's page gives 312 g, which is the mass of its bare board. 1,200 TFLOPS, counted another way than TOPS |
| reComputer J6015 | Seeed Studio | 128 | — | 19-48 | — | 178 × 160 × 98 | USB, ethernet, GMSL, CAN, RS232, RS422, RS485, I2C, GPIO | [$8,499](https://www.seeedstudio.com/reComputer-J6015-p-7070.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-J6015-p-7070.html) | Four CAN-FD buses, four network ports of 10 Gbit. Eight GMSL2 cameras. Ships with JetPack 7.2, SSD of 1 TB and 24 V adapter. No WiFi card. Seeed's page gives 312 g, which is the mass of its bare board. 2,070 TFLOPS, counted another way than TOPS |
| DSBOX-ORNX, 16 GB | Forecr | 16 | — | 9-28 | 760 | 126 × 108 × 67 | USB, ethernet, CAN, RS232, RS422, GPIO | — | [2026-12-29](https://www.forecr.io/products/jetson-orin-nx-industrial-fanless-pc-dsbox-ornx) | The maker's shop shows euros only, €1,990 with an SSD of 128 GB, without WiFi and power adapter. One network port, no camera plug but USB. Its page says 157 TOPS; its manual says 100 and allows the Super mode only on newer boards. JetPack 5, 6 and, by the manual, 7.2 |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| reComputer Classic J3011; reComputer Classic J4012 | [STEP](https://files.seeedstudio.com/wiki/reComputer-J4012/reComputer-J4012.stp) |
| reComputer Super J3011; reComputer Super J4011; reComputer Super J4012 | [STEP](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer%20Super%20J401.stp) |
| reComputer Robotics J3011; reComputer Robotics J4011; reComputer Robotics J4012 | [STEP](https://files.seeedstudio.com/products/NVIDIA-Jetson/recomputer_robotics_j401.stp) |
<!-- models:end -->

## Which box

Three questions: which module, which battery, which cameras. All figures are Seeed's own [1-12][26-28].

| Box | Which module | Which battery | Which cameras, besides USB | CAN buses | Network ports | Cooling |
|---|---|---|---|---|---|---|
| **Super** | Orin Nano 8 GB, NX 8 or 16 GB | 4 cells | 4 small ones on CSI | 1, logic signal only | 2 | fan |
| **Robotics J30, J40** | the same | 7 to 12 cells | 4 on GMSL2, with an extra board | 2 | 2 | fan |
| **Classic J30, J40** | the same, the NX not at full speed | 3 or 4 cells | 2 small ones on CSI | 1, logic signal only | 1 | fan |
| **Industrial** | the same, the NX not at full speed | 4 or 5 cells | 2 small ones on CSI, 1 on PoE | 1 | 2 | no fan |
| **reServer Industrial** | the same, the NX not at full speed | 4 to 8 cells | 4 on PoE | 1 | 5 | no fan |
| **Rugged** | Orin Nano 8 GB, NX 16 GB, the NX not at full speed | 7 to 11 cells | 4 on PoE | 2 | 5 | no fan, IP66 |
| **Mini J50** | AGX Orin 32 or 64 GB | 7 to 11 cells | 8 on GMSL2, with an extra board | 2 | 2, one of 10 Gbit | fan |
| **Robotics J50** | AGX Orin 32 or 64 GB | 7 to 11 cells | 8 on GMSL2 | 4 | 5, one of 10 Gbit | fan |
| **Classic J50** | AGX Orin 32 or 64 GB | 3 or 4 cells | one large CSI plug, as on NVIDIA's kit | 2, logic signals only, on the pin header | 1 of 10 Gbit | fan |
| **J6014, J6015** | Thor T4000, T5000 | 7 to 11 cells | 8 on GMSL2 | 2, 4 | 3, 4, all of 10 Gbit | fan |
| *Without NVIDIA:* | | | | | | |
| **RK3576, RK3588** | the Rockchip chip of that name | 3 or 4 cells | 2 small ones on CSI, inside the case | RK3576: up to 2, logic signals only, on the pin header; RK3588: none | 2 | fan |
| **Industrial RK3576** | Rockchip RK3576 | 4 to 8 cells | none | 1 | 2 | no fan |
| **AI R2130** | Raspberry Pi 5 with Hailo-8 | none: 5 V only | the two CSI plugs of the Pi, inside the closed case | none | 1 | fan |
| **AI Industrial R2136** | Raspberry Pi CM5 with Hailo-8 | 4 to 8 cells | none | none | 1 | fan |
| **Industrial R21** | Raspberry Pi CM5, with or without Hailo-8 | 4 to 8 cells | none | 2 | 2, one of them slow | no fan |
| **Industrial R22** | Raspberry Pi CM5 with Hailo-8 | 4 to 8 cells | 4 on PoE | 1 | 5 | no fan |

**What to take** is our own judgement from these figures:

- **A small robot with one or two networks on board:** Super J4012, with a battery of 4 cells or a [converter](../power/voltage-converter.md).
- **A driving or walking robot with motors on CAN:** Robotics J4012, with a battery of 7 to 12 cells or of 8 LiFePO4 cells.
- **A humanoid or a dog that needs more memory:** Mini J5012. With many cameras and joints: Robotics J5012, or J6015 for a large policy.
- **A dry place where a fan would clog:** Industrial. Its IP40 keeps out wires and screws, but no dust. **Dust or rain:** Rugged with IP66, if you can live with JetPack 5 (see below).
- **No network on board, or only one that finds things, and a battery of 6 cells:** a box [without NVIDIA](seeed-recomputer-without-nvidia.md), at less than the price of any Jetson box.
- **Only a detector or ACT:** NVIDIA's own Orin Nano kit costs about half as much as a Classic, Super or Robotics J3011 (computed). Pay for the box only if you need its battery input, CAN or its case.

### Which battery

Compare a pack full and empty, at 4.2 and 3.0 V for each lithium-ion cell in a row, and at 3.65 and 2.5 V for LiFePO4 (computed).

| Box | Takes | Packs that stay inside | Packs that do not |
|---|---|---|---|
| Classic J30, J40; Classic J50 | 9 to 19 V; 9 to 20 V | 4 cells, 4 or 5 LiFePO4 cells; 3 cells only until they are nearly empty (9.0 V) | 5 cells: 21 V when full |
| Super | 12 to 19 V | 4 cells, just: they are empty at 12.0 V; 5 LiFePO4 cells | 3 cells, 5 cells; 4 LiFePO4 cells: 10 V when empty |
| Industrial | 12 to 24 V | 4 cells, as above; 5 cells | **6 cells: 25.2 V when full** |
| reServer Industrial | 12 to 36 V | 4 to 8 cells, 8 LiFePO4 cells | 9 cells: 37.8 V |
| **RK3576, RK3588** | 9 to 19 V | as the Classic | 5 cells |
| **Industrial RK3576, AI Industrial R2136, Industrial R21 and R22** | 9 to 36 V | 4 to 8 cells, **so the 24 V pack of 6 too**, 4 to 9 LiFePO4 cells; 3 cells only until they are nearly empty | 9 cells: 37.8 V; 10 LiFePO4 cells: 36.5 V |
| AI R2130 | 5 V at 5 A | none without a [converter](../power/voltage-converter.md) | all |
| Robotics J30, J40 | 19 to 54 V | 7 to 12 cells, 8 LiFePO4 cells | **6 cells: 18 V when empty**; 13 cells: 54.6 V |
| Rugged, Mini J50, Robotics J50, J6014, J6015 | 19 to 48 V | 7 to 11 cells, 8 LiFePO4 cells | **6 cells**, as above; 12 cells: 50.4 V. For the Mini J50, J6014 and J6015 Seeed also writes "max 54 V" [9][12]: ask before you use 12 |

**The common 24 V pack of 6 lithium-ion cells fits none of the small boxes with a Jetson.** A Robotics runs on one only down to 3.17 V a cell (computed), and switches off earlier when the motors start and the voltage dips. Put a converter before a Super,
take 7 cells, take a box without NVIDIA, or another maker's ([below](#other-makers-boxes)). Motors that brake push the voltage up, so keep some distance from the upper limit.
One line on the shop's page of the Robotics J4012 says 12 to 54 V; its table and its manual say 19 V, so do not trust the 12 [4].

## Which JetPack

A new robot wants JetPack 7.2, because ROS 2 Jazzy installs on it with ready packages ([why](nvidia-jetson-orin.md#which-jetpack-which-ros-2)). Only the J6014 and J6015 come with it. State of 2026-12-29:

| Box | Comes with | Seeed's image of JetPack 7.2 [13] |
|---|---|---|
| Classic J30, J40, Industrial, reServer Industrial | JetPack 5.1 [2][6][7] | yes |
| Super, Robotics J30, J40, J50, Mini J50 | JetPack 6.2 | yes |
| Classic J50 | JetPack 6.2.2 on the shop's page [11], 7.2 in Seeed's own product guide [21] | yes |
| J6014, J6015 | JetPack 7.2 [12] | yes |
| **Rugged** | **JetPack 5.1.3** [8] | **no: only 5.1.3**, though the product guide says 6.2 [21] |

**To flash 7.2 in short** [13][14]:

1. Save your data: flashing erases the disk. `apt upgrade` is no way from 6 to 7.
2. Take a PC with Ubuntu 20.04, 22.04 or 24.04, not a virtual machine, and a USB cable that carries data.
3. Choose **exactly your box and module** in [Seeed's list](https://wiki.seeedstudio.com/flash/jetpack_to_selected_product/) and download its image. An image for a similar board leaves plugs dead.
4. Put the box into recovery mode, as its page shows. `lsusb` on the PC then lists "NVIDIA Corp".
5. Run the script in the image, or Seeed's own program with buttons. Then test network, CAN, cameras and WiFi one by one.

These images are JetPack 7.2.0, made between June and November 2026 [13]. NVIDIA's own newest is 7.2.2, and Isaac ROS 5 asks for 7.2.1 ([sources](nvidia-jetson-orin.md#which-jetpack-which-ros-2)). We found no word from Seeed on whether its boxes may be lifted to that.

## Traps

- **"CAN" on a Super or any Classic is not a CAN bus yet.** The plug, or the pin header of the Classic J50, carries the logic signal of the module. You need a [transceiver](../communication/can.md) between it and the motors [11][15][16].
  The Robotics and the Industrial have it on the board [17][6].
- **CAN is silent on a new Robotics J30 or J40.** Its transceivers sleep until a program pulls one pin low for each bus, and holds it. The switches for the end resistors are under the bottom cover [17]. It has five CAN plugs, but only two buses.
- **The Super mode can kill a Classic.** Seeed warns that the cooling of the Classic board is too weak for an Orin NX in that mode, and that forcing it may damage the module for good [20].
  It forbids it on the Industrial too [6]. Boxes without a fan run the NX at 100 TOPS, not at 157 [6][7][8].
- **"Without a fan" still wants moving air.** The 60 °C of the Industrial, reServer and Rugged hold with an airflow of 0.7 m/s [6][7][18].
- **PoE is off on a new Rugged.** Cameras stay dark until a program switches one pin on and keeps running; Seeed shows how to start it with the system [18].
- **WiFi is seldom inside.** Only the Classic J3011, the Classic J50 and the Rugged list the card. The Classic J4012, Super, Robotics, Mini and the Thor boxes have an empty slot; the Industrial gets WiFi only on a custom order [6].
  After JetPack 7.2 some cards need their driver installed by hand, so keep a network cable ready [19].
- **Super, Robotics and Mini come without a power adapter,** by their lists of parts. The Classic J30 and J40, the Industrial and the reServer bring one without its power cord.
- **They are heavy for a small robot.** A Super weighs 1.1 kg, a Rugged 3.5 kg. The same Orin NX on Seeed's open board with cooler weighs 0.2 kg, for the same price, with WiFi and an adapter but without a case [22].
- **Not every GMSL2 camera works.** Seeed's JetPack has drivers for four cameras of Sensing and for Orbbec's Gemini 335Lg [5][9][10]. Since autumn 2026 Stereolabs' ZED X cameras run too, on the Robotics J30 to J50, the Mini J50 and the J6014 and J6015, with Seeed's image of JetPack 7.2 or its driver package [29].
  Any other one needs a driver from its maker: [which camera runs on which box](../sensors/gmsl-camera.md#what-runs-where).
- **No box lists a motion sensor.** Plan an [IMU](../sensors/imu.md) of your own.
- **The price is that of the warehouse in China or Germany.** From the one in the USA each box costs about 4 % more (computed). On 28 February 2026 Seeed announced higher prices for all its Jetson boxes because modules and SSDs were in demand [10], so old parts lists are wrong.

## Box, kit or bare board?

| You want | Take |
|---|---|
| to try out an Orin Nano, an AGX Orin 64 GB or a Thor on the desk | [NVIDIA's own kit](nvidia-jetson-orin.md): Seeed's J6015 costs about half as much again as the Thor kit, a Super J3011 nearly twice as much as the Orin Nano kit (computed) |
| an Orin NX or an AGX Orin 32 GB | **a box.** NVIDIA sells no kit with them. A single Orin NX 16 GB costs five sixths of the whole Super J4012 (computed), without board, cooler and SSD |
| one robot that runs on its battery, with CAN or GMSL cameras | **a box:** a kit needs a converter, a transceiver and a case of your own |
| the least mass, an odd shape or many robots | a module on a [carrier board](jetson-carrier-board.md) |

### Other makers' boxes

- **Forecr DSBOX-ORNX,** Orin NX, no fan, 760 g: 9 to 28 V, so **it takes the 24 V pack of 6 cells**, but not 8 LiFePO4 cells (29.2 V). One CAN bus, one network port, no camera plug but USB. With 16 GB and an SSD
  of 128 GB €1,990 on 2026-12-29. Its manual of December 2026 names JetPack 7.2 too; the shop's page still says 5 and 6. The page promises 157 TOPS, the manual denies the Super mode to boards of revision 1.2: ask which one you get [23].
- **Stereolabs ZED Box Mini,** Orin Nano or NX, 600 g: made for ZED cameras, with two GMSL2 plugs. It wants 10.5 to 13.5 V, so it always needs a converter. Its CAN needs a transceiver too, and the Super mode works only on boards of revision 2, sold since late 2026 [24].

## No longer sold, or left out

- **reComputer Mini J30 and J40,** the smallest ones, 63 x 95 mm and 462 g with CAN, for 12 to 54 V: discontinued [25]. The nearest today is a Robotics J30 or J40, at more than twice the mass.
- **J10 and J20** with a Jetson Nano or Xavier NX: [too old for a new robot](nvidia-jetson-orin.md#every-module-in-one-look).
- **The versions with 4 GB** (J3010) cost little less than those with 8 GB and are too small for most networks. The "B" versions of the Classic have two USB sockets fewer and a slot for a mobile network card. Neither has a row here.

## Alternatives

- [Seeed's boxes without NVIDIA](seeed-recomputer-without-nvidia.md): which networks run, which Linux, whether ROS 2 installs.
- [Every Jetson](nvidia-jetson-orin.md), and which module a robot needs.
- [Carrier boards](jetson-carrier-board.md), Seeed's own among them.
- [Choose a robot computer](../../guides/choose-a-robot-computer.md): whether it must be a Jetson at all.

## Sources

1. [Seeed: reComputer Super J4012](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html), accessed 2026-12-29
2. [Seeed: reComputer Classic J4012](https://www.seeedstudio.com/reComputer-J4012-p-5586.html), accessed 2026-12-29
3. [Seeed: reComputer Classic J3011](https://www.seeedstudio.com/reComputer-J3011-p-5590.html), accessed 2026-12-29
4. [Seeed: reComputer Robotics J4012](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), accessed 2026-12-29
5. [Seeed: reComputer Robotics J4012 with GMSL](https://www.seeedstudio.com/reComputer-Robotics-J4012-with-GMSL-extension-board-p-6537.html), accessed 2026-12-29
6. [Seeed: reComputer Industrial J4012](https://www.seeedstudio.com/reComputer-Industrial-J4012-p-5684.html), [its hardware](https://wiki.seeedstudio.com/reComputer_Industrial_J40_J30_Hardware_Interfaces_Usage/) and [its start page](https://wiki.seeedstudio.com/reComputer_Industrial_Getting_Started/), accessed 2026-12-29
7. [Seeed: reServer Industrial J4012](https://www.seeedstudio.com/reServer-industrial-J4012-p-5747.html) and [its start page](https://wiki.seeedstudio.com/reServer_Industrial_Getting_Started/), accessed 2026-12-29
8. [Seeed: reComputer Rugged J4012](https://www.seeedstudio.com/reComputer-Rugged-J4012-p-6920.html), accessed 2026-12-29
9. [Seeed: reComputer Mini J5012](https://www.seeedstudio.com/reComputer-Mini-J5012-p-6877.html) and [with GMSL](https://www.seeedstudio.com/reComputer-Mini-J5012-with-GMSL-Extension-p-6878.html), accessed 2026-12-29
10. [Seeed: reComputer Robotics J5012 with GMSL](https://www.seeedstudio.com/reComputer-Robotics-J5012-with-GMSL-extension-board-p-6682.html), accessed 2026-12-29
11. [Seeed: reComputer Classic J5012](https://www.seeedstudio.com/reComputer-Classic-J5012-p-6881.html) and [data sheet of the Classic J501](https://files.seeedstudio.com/products/NVIDIA-Jetson/reComputer_classic_j501_datasheet.pdf), accessed 2026-12-29
12. [Seeed: reComputer J6015](https://www.seeedstudio.com/reComputer-J6015-p-7070.html) and [J6014](https://www.seeedstudio.com/reComputer-J6014-p-7069.html), accessed 2026-12-29
13. [Seeed: JetPack images for each product](https://wiki.seeedstudio.com/flash/jetpack_to_selected_product/), accessed 2026-12-29
14. [Seeed: flash JetPack 7.2](https://wiki.seeedstudio.com/flash_and_ota_jetpack_7.2/), accessed 2026-12-29
15. [Seeed: hardware of the reComputer Super](https://wiki.seeedstudio.com/recomputer_jetson_super_hardware_interfaces_usage/), accessed 2026-12-29
16. [Seeed: hardware of the reComputer J401, the Classic](https://wiki.seeedstudio.com/J401_carrierboard_Hardware_Interfaces_Usage/), accessed 2026-12-29
17. [Seeed: Robotics J401, plugs and their use](https://wiki.seeedstudio.com/recomputer_jetson_robotics_j401_getting_started/), accessed 2026-12-29
18. [Seeed: hardware of the reComputer Rugged](https://wiki.seeedstudio.com/jetson/recomputer_rugged_j401/hardware_and_interface_usage/) and [its start page](https://wiki.seeedstudio.com/jetson/recomputer_rugged_j401/getting_started/), accessed 2026-12-29
19. [Seeed: WiFi cards after JetPack 7.2](https://wiki.seeedstudio.com/jetpack72_ax210_ax200_wifi_setup_guide/), accessed 2026-12-29
20. [Seeed: flash JetPack to the reComputer Classic](https://wiki.seeedstudio.com/reComputer_J4012_Flash_Jetpack/), accessed 2026-12-29
21. [Seeed: Jetson product selection guide](https://wiki.seeedstudio.com/jetson-product-selection-guide/), accessed 2026-12-29
22. [Seeed: reComputer Super J401 NX Bundle](https://www.seeedstudio.com/reComputer-Super-J401-NX-Bundle-p-6686.html), accessed 2026-12-29
23. [Forecr: DSBOX-ORNX](https://www.forecr.io/products/jetson-orin-nx-industrial-fanless-pc-dsbox-ornx) and [its manual, revision 1.1](https://8770915.fs1.hubspotusercontent-na1.net/hubfs/8770915/UM-DSBXORNX-01-R11.pdf), accessed 2026-12-29
24. [Stereolabs: ZED Box Mini, specifications](https://docs.stereolabs.com/docs/products/embedded/zed-box-series/zed-box-mini/specifications), accessed 2026-12-29
25. [Seeed: reComputer Mini J4012 with extension, discontinued](https://www.seeedstudio.com/reComputer-Mini-J4012-with-Extension-p-6353.html), accessed 2026-12-29
26. Seeed: [reComputer RK3576-30](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html), [RK3588-30](https://www.seeedstudio.com/reComputer-RK3588-30-p-6817.html) and [Industrial RK3576](https://www.seeedstudio.com/reComputer-Industrial-RK3576-0864-p-7015.html), accessed 2026-12-29
27. Seeed: [reComputer AI R2130](https://www.seeedstudio.com/reComputer-AI-R2130-12-p-6368.html) and [AI Industrial R2136](https://www.seeedstudio.com/reComputer-AI-Industrial-R2136-12-p-6956.html), its voltage in the [manual of the box before it](https://files.seeedstudio.com/wiki/reComputer-R1000/reComputer_AI_Industrial_R2135-12_User_Manual.pdf), accessed 2026-12-29
28. Seeed: [reComputer Industrial R2135](https://www.seeedstudio.com/reComputer-Industrial-R2135-12-p-6547.html) and [R2235](https://www.seeedstudio.com/reComputer-Industrial-R2235-12-p-6654.html), accessed 2026-12-29
29. [Seeed: ZED X cameras on the reComputer Robotics](https://wiki.seeedstudio.com/zed_x_gmsl_cameras_on_recomputer_robotics/), accessed 2026-12-29
