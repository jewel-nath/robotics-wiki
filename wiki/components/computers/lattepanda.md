---
type: part
name: LattePanda
summary: "Bare Intel boards and modules that run straight from a robot's battery of 12 to 16 V: IOTA, Mu, Mu Ultra, Sigma and Sigma 2, with the pack that fits each, what they draw, their second chip for motors, and when one beats a Raspberry Pi 5, a mini PC or a Jetson."
tags: [ros2, nav2, moveit, edge-ai, power-design]
keywords: [latte-panda, lattepanda-iota, lattepanda-mu, lattepanda-mu-ultra, lattepanda-sigma, lattepanda-sigma-2, lattepanda-3-delta, lattepanda-alpha, lattepanda-v1, dfrobot, x86, intel, n100, n150, n305, n5105, i5-1340p, core-ultra, 226v, 256v, 358h, openvino, rp2040, rp2350, atmega32u4, compute-module, so-dimm, oculink, carrier, ups, single-board-computer, sbc, ubuntu]
kind: [single-board-computer, carrier-board]
alternatives: [mini-pc, raspberry-pi, nvidia-jetson-orin, seeed-recomputer-without-nvidia]
evidence: researched
last_verified: 2026-12-29
---

# LattePanda

Intel computers without a case, made to be built into something. They run the usual Ubuntu with every ROS 2 package, take 12 V directly, and most have a small microcontroller on them for motors and sensors.
LattePanda belongs to DFRobot, whose shop sells them.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Single-board computer**

| Model | Maker | Memory (GB) | Cores | Clock (MHz) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| LattePanda IOTA, 8 GB, 64 GB flash (DFR1226) | LattePanda | 8 | 4 | 3,600 | 10-15 | 88 × 70 × 19 | USB, ethernet, HDMI, PCIE, I2C, UART, GPIO | [$339](https://www.dfrobot.com/product-2989.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/iota_edition/specification/) | Needs a cooler before its first use, sold apart. No Wi-Fi: it goes into an M.2 slot. By USB-C only with 15 V. More than 15 V may destroy it. With a licence for Windows 11 it costs $409 |
| LattePanda IOTA, 16 GB, 128 GB flash (DFR1227) | LattePanda | 16 | 4 | 3,600 | 10-15 | 88 × 70 × 19 | USB, ethernet, HDMI, PCIE, I2C, UART, GPIO | [$459](https://www.dfrobot.com/product-2991.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/iota_edition/specification/) | Cooler and Wi-Fi are sold apart, as for the one with 8 GB |
| LattePanda Mu, N100, 8 GB, 64 GB flash (DFR1146) | LattePanda | 8 | 4 | 3,400 | 9-20 | 69.6 × 60 | USB, ethernet, HDMI, PCIE, sata, I2C, UART, GPIO | [$359](https://www.dfrobot.com/product-2820.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_edition/specification/) | Needs a carrier board and a cooler. The network plug is on the carrier. The volts are those of the bare module; the maker's own carriers want 12 V at least |
| LattePanda Mu, N100, 16 GB, 64 GB flash (DFR1147) | LattePanda | 16 | 4 | 3,400 | 9-20 | 69.6 × 60 | USB, ethernet, HDMI, PCIE, sata, I2C, UART, GPIO | [$499](https://www.dfrobot.com/product-2901.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_edition/specification/) | Needs a carrier board and a cooler |
| LattePanda Mu, Core i3-N305, 16 GB, 64 GB flash (DFR1149) | LattePanda | 16 | 8 | 3,800 | 9-20 | 69.6 × 60 | USB, ethernet, HDMI, PCIE, sata, I2C, UART, GPIO | [$599](https://www.dfrobot.com/product-2902.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_edition/specification/) | Needs a carrier board and a cooler |
| LattePanda Mu Ultra, Core Ultra 5 226V, 16 GB (DFR1294) | LattePanda | 16 | 8 | 4,500 | 12-20 | 69.6 × 60 | USB, ethernet, HDMI, PCIE, I2C, UART, GPIO | [$599](https://www.dfrobot.com/product-3147.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_ultra_edition/specification/) | No storage on it: add an SSD. The specification allows 9 V, but there it overheats under full load. $683 with the Mini carrier board and a cooler. The maker adds processor, graphics chip and NPU up to 97 TOPS; the graphics chip alone has 53 |
| LattePanda Mu Ultra, Core Ultra 7 256V, 16 GB (DFR1295) | LattePanda | 16 | 8 | 4,800 | 12-20 | 69.6 × 60 | USB, ethernet, HDMI, PCIE, I2C, UART, GPIO | [$699](https://www.dfrobot.com/product-3148.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_ultra_edition/specification/) | No storage on it: add an SSD. The specification allows 9 V, but there it overheats under full load. $783 with the Mini carrier board and a cooler. 115 TOPS in all by the maker's count, 64 in the graphics chip |
| LattePanda Sigma, Core i5-1340P, 16 GB (DFR1080) | LattePanda | 16 | 12 | 4,600 | 12-20 | 146 × 102 | USB, ethernet, HDMI, PCIE, sata, RS232, RS485, GPIO | [$709](https://www.dfrobot.com/product-2671.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/sigma_edition/Specification/) | Cooler and a 90 W supply are in the box, SSD and Wi-Fi are not; with both $798. By USB-C only with 20 V |
| LattePanda Sigma, Core i5-1340P, 32 GB (DFR1090) | LattePanda | 32 | 12 | 4,600 | 12-20 | 146 × 102 | USB, ethernet, HDMI, PCIE, sata, RS232, RS485, GPIO | [$819](https://www.dfrobot.com/product-2720.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/sigma_edition/Specification/) | Cooler and a 90 W supply are in the box, SSD and Wi-Fi are not; with both $928 |
| LattePanda Sigma 2, Core Ultra X7 358H, 64 GB, 1 TB SSD (DFR1316) | LattePanda | 64 | 16 | 4,800 | 12-20 | 146 × 102 | USB, ethernet, HDMI, PCIE, RS232, RS485, I2C, UART, GPIO | [$2,799](https://www.dfrobot.com/product-3164.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/sigma2_edition/specification/) | New in autumn 2026. The maker recommends 15 to 20 V, and the shop names only those. With cooler and a 180 W supply, and Ubuntu 26.04 on the SSD. 180 TOPS is the sum of three chips, 122 of them in the graphics chip |
| LattePanda 3 Delta, 8 GB, 64 GB flash (DFR0981) | LattePanda | 8 | 4 | 2,900 | 11-15 | 125 × 78 × 16 | USB, ethernet, Wi-Fi, bluetooth, HDMI, PCIE, sata, RS232, I2C, SPI, UART, GPIO | [$369](https://www.dfrobot.com/product-2594.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/3rd_delta_edition/specification/) | Intel Celeron N5105. Cooler, antennas and a 45 W supply are in the box |

**Carrier board**

| Model | Maker | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Mini Carrier Board for Mu and Mu Ultra (DFR1293) | LattePanda | 12-20 | 110 × 94 | USB, USB C, ethernet, HDMI, PCIE, I2C, UART, GPIO | [$69](https://www.dfrobot.com/product-3155.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_ultra_edition/mini_carrier/) | Without module and cooler. By USB-C with 20 V. With a Mu of the first kind, load another BIOS first, or USB-C and sound do not work |
| Lite Carrier Board for Mu (DFR1142) | LattePanda | 12-20 | 146 × 102 | USB, ethernet, HDMI, PCIE, I2C, UART, Gravity | [$39](https://www.dfrobot.com/product-2822.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_edition/lite_carrier/) | Without module and cooler. By USB-C with 15 V. For the supply its page says 12 to 20 V and 12 to 19 V. Its PCIe slot works only from 12 V at the round plug. With a Mu Ultra two of its plugs and the upper fast USB socket carry the wrong voltage: leave them empty |
| Full-Function Evaluation Carrier Board for Mu (DFR1141) | LattePanda | 12-20 | — | USB, USB C, ethernet, HDMI, PCIE, sata, CSI, RS232, I2S, I2C, UART, GPIO | [$89](https://www.dfrobot.com/product-2821.html), 2026-12-29 | [2026-12-29](https://docs.lattepanda.com/content/mu_edition/full_eval/) | Without module and cooler. A Mu Ultra in it is destroyed, says the maker. As large as a Mini-ITX board. The documents say 12 to 19 V |

**Voltage converter**

| Model | Maker | Supply (V) | Charges with (mA) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| UPS board for LattePanda IOTA, Mini and Lite carrier (DFR1247) | DFRobot | 12-24 | 1,000 | 88 × 70 | USB C, barrel plug | [$39.90](https://www.dfrobot.com/product-2983.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2983.html) | The cells are not in the box. The maker supports only Windows 10 and 11. Linux sees it, but nobody shows that it reads the charge there. Charge it with 36 W or more, by USB-C or the round plug, never both. The input ends at 24 V: no full 24 V pack |
| UPS board for LattePanda Sigma (DFR1095) | DFRobot | 19-24 | 2,000 | — | USB C, barrel plug | [$49.90](https://www.dfrobot.com/product-2888.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1095) | The cells are not in the box, and feed the computer directly. 90 W at least. By USB-C with 20 V, says the shop; the maker's wiki says 15 V |
| UPS HAT for LattePanda 3 Delta (DFR0682) | DFRobot | 4.5-24 | 1,000 | — | USB C, barrel plug | [$39.90](https://www.dfrobot.com/product-2735.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0682) | The cells are not in the box. 30 W at least. In its questions the maker says 12 to 24 V in place of 4.5. An owner's switched off at 27.4 V. Fits the Alpha and the 2 Delta too |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| LattePanda IOTA, 8 GB, 64 GB flash (DFR1226); LattePanda IOTA, 16 GB, 128 GB flash (DFR1227) | [STEP](https://github.com/LattePandaTeam/LattePanda-3D-Models/blob/master/LattePanda%20IOTA/LattePanda%20IOTA%20Mainboard.zip) | — | — | — | — |
| LattePanda Mu, N100, 8 GB, 64 GB flash (DFR1146); LattePanda Mu, N100, 16 GB, 64 GB flash (DFR1147); LattePanda Mu, Core i3-N305, 16 GB, 64 GB flash (DFR1149) | [DXF](https://github.com/LattePandaTeam/LattePanda-Mu/blob/main/Mechanicals/LattePanda_Mu_Dimension_Drawing.dxf), licence MIT, LattePanda_Mu.step.7z beside it is the solid | — | — | — | — |
| LattePanda Sigma, Core i5-1340P, 16 GB (DFR1080); LattePanda Sigma, Core i5-1340P, 32 GB (DFR1090) | [STEP](https://github.com/LattePandaTeam/LattePanda-3D-Models/blob/master/LattePanda%20Sigma/LattePanda%20Sigma%203D%20Model%20V2.zip), 126 MB unpacked | — | — | — | — |
| LattePanda Sigma 2, Core Ultra X7 358H, 64 GB, 1 TB SSD (DFR1316) | [STEP](https://github.com/LattePandaTeam/LattePanda-3D-Models/blob/master/LattePanda%20Sigma%202/LattePanda%20Sigma%202%20with%20cooling%20fan.stp), 68 MB, with its fan | — | — | — | — |
| LattePanda 3 Delta, 8 GB, 64 GB flash (DFR0981) | [STEP](https://github.com/LattePandaTeam/LattePanda-3D-Models/blob/master/LattePanda%203%20Delta/LattePanda%203%20Delta%203D%20Model%20V1.1%20step%2020250221.zip), 68 MB unpacked | — | — | — | — |
| Mini Carrier Board for Mu and Mu Ultra (DFR1293) | [STEP](https://github.com/LattePandaTeam/LattePanda-Mu/blob/main/Mechanicals/Carrier-Boards/DFR1293_Mini_Carrier_Board_for_LattePanda_Mu_and_Mu_Ultra.zip), licence MIT | 110 × 94 × 1.6 | 4 × Ø3.5, 103 × 66 apart, the first at (3.5, 3.5) | 16.4 above, 9.25 below | 1.19 past the upper edge |
| Lite Carrier Board for Mu (DFR1142) | [STEP](https://github.com/LattePandaTeam/LattePanda-Mu/blob/main/Mechanicals/Carrier-Boards/DFR1142_Lite_Carrier_for_LattePanda_Mu%28V2.0.1%29.zip), licence MIT | 146 × 102 × 1.52 | 4 × Ø3.2, at (3, 3.5), (3.5, 98.5), (142.5, 3.5), (142.5, 98.5) | 16.29 above, 3.3 below | 1.89 past the lower edge |
| Full-Function Evaluation Carrier Board for Mu (DFR1141) | [STEP](https://github.com/LattePandaTeam/LattePanda-Mu/blob/main/Mechanicals/Carrier-Boards/DFR1141_Full_EVA_Carrier_Board_for_LattePanda_Mu.zip), licence MIT | 170 × 170 × 1.6 | 4 × Ø4, at (6.35, 4.9), (6.35, 159.84), (163.83, 4.9), (163.83, 136.98) | 16.25 above, 2.81 below | 6.4 past the lower edge |
| UPS board for LattePanda IOTA, Mini and Lite carrier (DFR1247) | [STEP](https://github.com/LattePandaTeam/LattePanda-3D-Models/blob/master/Accessories/%5BDFR1247%5DUPS%20Expansion%20Board%20for%20LattePanda/%5BDFR1247%5DUPS%20Expansion%20Board%20for%20LattePanda%28V1.0%29.step) | 88 × 70 × 1.47 | 4 × Ø3.15, 81 × 63 apart, the first at (3.5, 3.5) | 16.47 above, 11.09 below | — |
| UPS board for LattePanda Sigma (DFR1095) | [STEP](https://github.com/LattePandaTeam/LattePanda-3D-Models/blob/master/Accessories/%5BDFR1095%5DUPS%20Expansion%20Board%20for%20LattePanda%20Sigma/%5BDFR1095%5DUPS%20Expansion%20Board%20for%20LattePanda%20Sigma%28V1.0%29.step) | — | — | — | — |
<!-- models:end -->

A price is for the board or module named in the first column. A line below without a source number is the wiki's own advice, or follows from the figures.

## Which one

| The robot | Take | Know before |
|---|---|---|
| **Drives with a lidar, SLAM and Nav2 on a 12 V battery** | **IOTA**, 8 GB; 16 GB with MoveIt or long recordings | buy the cooler and a Wi-Fi card with it [1] |
| **Your own robot in numbers, with a circuit board of your own** | **Mu** on a carrier that you change from the [open Lite carrier](https://github.com/LattePandaTeam/LattePanda-Mu) | the design files are for KiCad 9 or newer [6]. No microcontroller on it |
| **An arm with MoveIt, two depth cameras and logging** | **Sigma**, 16 GB | a supply for 90 W: it takes 80 to 90 W for a moment when it starts [10] |
| Networks on board, without CUDA | Mu Ultra 226V as a set with carrier and cooler | read [networks](#networks-without-nvidia) first, and add an SSD: it has no storage [8] |
| A language and vision model of 30 billion parameters on the robot | Sigma 2 | a kit with an [AGX Orin](nvidia-jetson-orin.md) and as much memory costs a quarter more and runs CUDA. Look at it first |
| Two servo arms and cameras for LeRobot | none: a [Raspberry Pi 5](raspberry-pi.md) | |
| Stands beside a socket | none: a [mini PC](mini-pc.md) | with case, memory and SSD it costs less than a bare IOTA with the same memory |

**Leave out for a new robot:** the 3 Delta, an older chip for the price of an IOTA with cooler and Wi-Fi card, which Intel sells only to makers of industrial devices after its last ordinary orders in December 2026 [27]; and the V1 and the 2 Alpha, which the shop still sells. The V1 has an old Atom chip and 4 GB, and the IOTA took over its shape [1].

### Against the others

| What | Raspberry Pi 5 | LattePanda with an N100 or N150 | Small mini PC | Jetson Orin Nano Super |
|---|---|---|---|---|
| Speed of the processor, all cores | 1 | **about 1.6** (computed from one tester's Geekbench 6: 3,393 against 2,164 [11]) | the same chips | not compared |
| Draws | 2.8 W at rest, 7.9 W in that test [11] | 5.5 W at rest, 25 W in that test [11] | 8 to 32 W ([measured](mini-pc.md)) | 7 to 25 W |
| Battery | 5 V, always a converter | **12 V directly** | 19 V, a converter; some only from the wall | [by its box or carrier](seeed-recomputer.md#which-battery) |
| Pins | on the computer | on a microcontroller beside it | none | on the computer |
| Networks | [an added card](ai-accelerator.md) | OpenVINO, slowly | the same | **CUDA** |
| Flat camera cables (CSI) | yes | none on the IOTA: USB or network cameras | none | yes |

**So take a LattePanda** when the robot has a 12 V battery, wants the common Ubuntu packages and more speed than a Pi, and has no room for a box. Per watt it computes no more than a Pi [11].

## Which battery

Full and empty, at 4.2 and 3.0 V for each lithium-ion cell in a row, and at 3.65 and 2.5 V for LiFePO4 (computed).

| Board | Takes | Packs that stay inside | Packs that do not |
|---|---|---|---|
| **IOTA** | **10 to 15 V** at the white plug [2] | 4 LiFePO4 cells: 10 to 14.6 V. 3 lithium-ion cells down to 3.33 V each | **4 lithium-ion cells: 16.8 V when full** |
| 3 Delta | 11 to 15 V; its page of questions says 12 to 15 V [12] | 3 lithium-ion cells down to 3.67 V each; 4 LiFePO4 cells down to 2.75 V each | the same |
| **Mu or Mu Ultra on one of the maker's carriers, Sigma** | 12 to 20 V [6][7][9] | **4 lithium-ion cells,** just: they are empty at 12.0 V; 5 LiFePO4 cells | 5 lithium-ion cells: 21 V when full. 3 lithium-ion cells and 4 LiFePO4 cells: 9 and 10 V when empty |
| Sigma 2 | 12 to 20 V, 15 to 20 V recommended [13] | the same packs, but below 3.75 V a cell under the recommended range | the same |
| Mu alone, on your own carrier | 9 to 20 V [4] | 3 or 4 lithium-ion cells, 4 or 5 LiFePO4 cells | 5 lithium-ion cells |
| Mu Ultra alone | 12 to 20 V: from 9 V on it starts, but overheats at full load [8] | 4 lithium-ion cells, 5 LiFePO4 cells | 3 lithium-ion cells, 4 LiFePO4 cells; 5 lithium-ion cells |

- **None takes a 24 V pack.** Put a [converter](../power/voltage-converter.md) to 12 V before it, or to 19 V for a Sigma. The battery boards are no way round: their input ends at 24 V, and a full pack has 25.2 or 29.2 V. One owner's switched off at 27.4 V [23].
- **An IOTA has only 0.4 V to spare over 4 full LiFePO4 cells.** Motors that brake push current back into the pack, and a wrong charger does the same: soon it is above 15 V, which may destroy the board. Let motors and computer share a pack only with a converter, or at least a part that cuts off voltage peaks, before the computer. A bare Mu or Mu Ultra may be destroyed above 22.3 V [4][8].
- **The plugs differ:** IOTA and 3 Delta have the white one, PH 2.0 with 4 pins, and the maker's cable for it ends in a socket of 5.5 x 2.1 mm [2][12]. The carriers have a round one of 5.5 x 2.5 mm [6][7], the Sigmas that and a white one with 8 pins [9][13]. Round and white plug are one wire: never two supplies there [7].
- **The maker's battery board feeds the Mini and the Lite carrier from 3 cells** [22], although the Mini's page names 12 to 20 V for that plug too [7]. Ask the maker before you copy that with a pack of your own.
- **USB-C is no way round:** the IOTA wants 15 V there and the Sigmas 20 V, from a supply that speaks USB PD [2][9][13].
- **Two of the maker's pages differ for the IOTA:** 10 to 15 V at the white plug, 9 to 15 V at the plug for its battery board [2][3]. Plan with 10.
- **Motors pull a battery down when they start.** With 3 cells the computer goes off before the pack is empty. A converter that can step up, or 4 LiFePO4 cells, cure that.
- **Check plus and minus twice.** At the white plug swapped wires can destroy the board, says the maker [2].

## What they draw

| Board | At rest | Working | Who measured |
|---|---|---|---|
| Mu, N100 | 5.5 W | 22 to 25 W | a tester, at the wall, Ubuntu 22.04 [11] |
| Mu, N100 | 5.6 W | 22 W, processor at 84 °C | another, Ubuntu 24.04 [14] |
| IOTA | 5 to 7 W with a screen | 15 to 20 W | a tester on Linux [15] |
| Mu Ultra on its carrier | about 10 W | up to 55 W | a tester, Windows [16] |
| Sigma, 32 GB | 5 to 15 W | about 60 W, 80 to 85 W for half a minute | the maker, Windows [10] |
| Sigma 2 | 4.5 W | 38 W with a language model on its graphics chip | the maker says so [17] |

The BIOS can hold the processor of an IOTA at 6 W, and then a plain heat sink is enough [1]; that of a Mu goes from 6 to 35 W [4]. A supply for an IOTA must give 24 W, for a Mu on a carrier 30 to 45 W, for a Mu Ultra 50 W, for a Sigma 90 W, for a Sigma 2 120 W [2][6][7][9][13].

## The second chip

| Board | Chip | Its pins |
|---|---|---|
| IOTA | RP2040 | 17, of which 3 analog, 3.3 V [3] |
| Sigma 2 | RP2350 | 18, of which 4 analog, 3.3 V [18] |
| Sigma, 3 Delta | ATmega32U4, as in an Arduino Leonardo | 12 analog, 20 digital on the 3 Delta [12]. **5 V** as on a Leonardo, not 3.3 V |
| Mu, Mu Ultra | none | serial, I2C and plain pins of the processor |

- **It is a Raspberry Pi Pico that hangs on USB inside the board** [3]. So what holds for a [Pico](../microcontrollers/raspberry-pi-rp2040.md) holds here: wheel encoders, servos, micro-ROS over USB serial.
- **Let it stop the motors.** Set the switch `MCU` to ON, and it runs as soon as there is power, before the computer does [3]. Its program must stop the wheels when no command comes, as on any other board.
- **Three analog pins have a capacitor on them** (GP26 to GP28). Use no fast signal and no I2C there [3].
- **It is no motor driver.** That comes on top, and so does a transceiver for CAN.

## Which system

| Board | Ubuntu, by the maker | So ROS 2 |
|---|---|---|
| IOTA | 22.04 and 24.04 [1] | Jazzy on 24.04 |
| Mu | 22.04 with the newer kernel, 24.04 [5] | the same |
| Mu Ultra | 24.04 or later, kernel 6.11 or newer [19] | Jazzy |
| Sigma | the shop names 22.04 [9]; an owner ran 24.04.1 in 2024 [25] | Humble on 22.04, Jazzy on 24.04 |
| **Sigma 2** | comes with **26.04**. For 24.04 take release 24.04.4 or later and its newer kernel: the first one does not know the chip [20] | Lyrical as it comes, Jazzy after a new installation. That also removes the models on the SSD |

**We found no robot with published ROS 2 measurements on any of the five.** They are normal PCs for the software, so nothing speaks against it. One open robot, MIKRIK, drives with ROS 2, a depth camera and a 3 Delta or a Mu [26].

## Networks without NVIDIA

- **The graphics chip and the NPU want [OpenVINO](https://docs.openvino.ai/).** The maker names it for language models and for YOLO on the Mu Ultra, and shows how to export the network [21]. A ZED camera, Isaac ROS and code for CUDA do not run.
- **Do not compare the TOPS.** 97, 115 and 180 are the sums of processor, graphics chip and NPU. For the Sigma 2 the maker writes itself that no single task gets them together [17].
- **What is known:** the maker reads 28 words or parts of words a second from Qwen3.5 with 4 billion parameters on the Mu Ultra 226V, and 32 on the Sigma 2 [8][17]. **For robot policies we found no figure.** Export yours and measure before you buy.
- **An IOTA runs no language model worth the name:** 8 parts of words a second with 1.7 billion parameters [15].
- **An extra card** fits: M.2 on a small board for the IOTA, OCuLink on the Mini carrier and the Sigma 2. Then you carry two computers' worth of heat.

## Carriers of the Mu

| Carrier | Take it for | Trap |
|---|---|---|
| **Mini** | a robot: the smallest, for both modules, and a full-size SSD fits [7] | a Mu of the first kind needs another BIOS before USB-C and sound work [7] |
| Lite | the cheapest, and the model for your own | only a short SSD (2230). Its PCIe slot works only from 12 V at the round plug, so **not from a battery of 4 cells** [6] |
| Full | testing a product | **destroys a Mu Ultra** [5]. Large as a Mini-ITX board |

**The slot looks like that for laptop memory and is not.** In a memory slot, or in the carrier of another maker's module, a Mu Ultra is destroyed, says the maker [21]. On a Lite carrier with a Mu Ultra leave the two white plugs and the upper fast USB socket empty: their
voltages do not match [6].

## Traps

- **An IOTA, a Mu or a Mu Ultra without a cooler breaks or throttles.** None is in the box. The Sigmas and the 3 Delta have theirs.
- **It does not start by itself.** Set the switch `APO` (IOTA, Sigma 2) or the jumper on the carrier. On the Sigma and the 3 Delta that setting is lost when the small clock battery is empty [9][12].
- **The first start takes minutes** and restarts by itself. An old clock battery makes every start slow [3][6].
- **The battery board is made for Windows.** The maker says that other systems cannot read how full it is [24]. On Linux the board is seen; a tester got an error for the charge, but he had no cells in it yet [22]. A driver was proposed for the kernel in May 2026 and was not in it on 2026-12-29 [24]. Try the board's switch "Safe OFF" first: by the maker it shuts the computer down without any program [24].
- **Not all boards fit an IOTA at once:** the one for an SSD excludes that for network power and that for batteries [22].
- **A Sigma with a real-time kernel** answers late on its network plugs, up to 450 µs, until you switch off two power savers of those plugs, ASPM and L1 Substates, in the BIOS [25]. It matters for joints on EtherCAT.
- **The fans are loud** under load: 50 dB at one metre on the Mu Ultra [16].
- **Room temperature:** the Sigma 2 only to 40 °C, the Sigma to 45 °C, the others to 60 °C [13][9][1]. Inside a closed body that is soon reached.
- **Prices rose with those of memory.** The Mu with 8 GB cost well under half of today's price in 2024 [11].

## Alternatives

- [Mini PC](mini-pc.md): the same chips with case, memory and SSD for less money, on 19 V.
- [Raspberry Pi 5](raspberry-pi.md): half the power at rest and a third at work [11], camera plugs, more help on the net.
- [NVIDIA Jetson](nvidia-jetson-orin.md): when a network must run on board.
- [Seeed's boxes](seeed-recomputer-without-nvidia.md) with a Rockchip chip or a Raspberry Pi: in a case, with CAN, and from a 24 V battery.
- [Boards with a Qualcomm chip](qualcomm-boards.md): the Radxa Dragon Q8B is fast and cheap on 12 to 20 V, the Arduino VENTUNO Q has a CAN bus. Both are ARM, so a few programs for Intel are missing.
- Compared in [Choose a robot computer](../../guides/choose-a-robot-computer.md).

## Sources

1. [DFRobot: LattePanda IOTA, 8 GB](https://www.dfrobot.com/product-2989.html), accessed 2026-12-29
2. [LattePanda: IOTA, power](https://docs.lattepanda.com/content/iota_edition/powering/), accessed 2026-12-29
3. [LattePanda: IOTA, plugs, pins and switches](https://docs.lattepanda.com/content/iota_edition/io_playability_Internal/) and [questions](https://docs.lattepanda.com/content/iota_edition/faq/), accessed 2026-12-29
4. [LattePanda: Mu, power supply](https://docs.lattepanda.com/content/mu_edition/design_guide_power/) and [figures](https://docs.lattepanda.com/content/mu_edition/specification/), accessed 2026-12-29
5. [LattePanda: Mu, operating systems](https://docs.lattepanda.com/content/mu_edition/os_compatible/) and [which module in which carrier](https://docs.lattepanda.com/content/mu_edition/module_carrier_compatibility/), accessed 2026-12-29
6. [LattePanda: Lite carrier](https://docs.lattepanda.com/content/mu_edition/lite_carrier/), accessed 2026-12-29
7. [LattePanda: Mini carrier](https://docs.lattepanda.com/content/mu_ultra_edition/mini_carrier/), accessed 2026-12-29
8. [LattePanda: Mu Ultra](https://www.lattepanda.com/lattepanda-mu-ultra) and [its power supply](https://docs.lattepanda.com/content/mu_ultra_edition/design_guide_power/), accessed 2026-12-29
9. [LattePanda: Sigma, power](https://docs.lattepanda.com/content/sigma_edition/Powering_On/), [figures](https://docs.lattepanda.com/content/sigma_edition/Specification/), [questions](https://docs.lattepanda.com/content/sigma_edition/FAQ/) and [the shop](https://www.dfrobot.com/product-2671.html), accessed 2026-12-29
10. [LattePanda: what a Sigma draws, 2023](https://www.lattepanda.com/forum/topic/329004), accessed 2026-12-29
11. [J. Geerling's measurements: LattePanda Mu](https://github.com/geerlingguy/sbc-reviews/issues/42) and [Raspberry Pi 5](https://github.com/geerlingguy/sbc-reviews/issues/21), accessed 2026-12-29
12. [LattePanda: 3 Delta, power](https://docs.lattepanda.com/content/3rd_delta_edition/powering/), [questions](https://docs.lattepanda.com/content/3rd_delta_edition/faq/) and [the shop](https://www.dfrobot.com/product-2594.html), accessed 2026-12-29
13. [LattePanda: Sigma 2, power](https://docs.lattepanda.com/content/sigma2_edition/powering/) and [figures](https://docs.lattepanda.com/content/sigma2_edition/specification/), accessed 2026-12-29
14. [CNX Software: LattePanda Mu on Ubuntu 24.04, 2024](https://www.cnx-software.com/2024/07/30/lattepanda-mu-intel-n100-som-and-carrier-board-review-part-2-ubuntu-24-04/), accessed 2026-12-29
15. [Boiling Steam: LattePanda IOTA on Linux](https://boilingsteam.com/lattepanda-iota-sbc-review/), accessed 2026-12-29
16. [TechRadar: LattePanda Mu Ultra](https://www.techradar.com/pro/lattepanda-mu-ultra-review), accessed 2026-12-29
17. [LattePanda: Sigma 2](https://www.lattepanda.com/lattepanda-sigma-2), accessed 2026-12-29
18. [LattePanda: Sigma 2, plugs and pins](https://docs.lattepanda.com/content/sigma2_edition/io_playability_internal/), accessed 2026-12-29
19. [LattePanda: Mu Ultra, Linux](https://docs.lattepanda.com/content/mu_ultra_edition/os_linux/), accessed 2026-12-29
20. [LattePanda: Sigma 2, Linux](https://docs.lattepanda.com/content/sigma2_edition/os_linux/), accessed 2026-12-29
21. [LattePanda: Mu Ultra, questions](https://docs.lattepanda.com/content/mu_ultra_edition/faq/), accessed 2026-12-29
22. [R. Carmo: LattePanda IOTA with its boards](https://taoofmac.com/space/reviews/2025/11/09/1930) and [the battery board](https://www.dfrobot.com/product-2983.html), accessed 2026-12-29
23. [DFRobot forum: highest voltage of the battery board, 2026](https://www.dfrobot.com/forum/topic/403768), accessed 2026-12-29
24. [DFRobot wiki: battery board for the IOTA](https://wiki.dfrobot.com/dfr1247), [its switches](https://wiki.dfrobot.com/dfr1247/docs/19075) and [a driver proposed for Linux](https://lkml.iu.edu/2605.2/10270.html), accessed 2026-12-29
25. LattePanda forum: [a Sigma with Ubuntu 24.04.1](https://www.lattepanda.com/forum/topic/338817) and [with a real-time kernel](https://www.lattepanda.com/forum/topic/357364), accessed 2026-12-29
26. [LattePanda: MIKRIK, a robot with ROS 2](https://www.lattepanda.com/blog-323298.html), accessed 2026-12-29
27. [Intel: change notice 920784, Celeron N5105](https://cdrdv2-public.intel.com/920784/PCN920784-00.pdf), accessed 2026-12-29
