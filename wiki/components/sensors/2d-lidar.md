---
type: part
name: 2D lidars of other makers
summary: "The lidars that are neither SLAMTEC's nor LDROBOT's: three small ones from robot kits and four for work, from racing cars to factory floors. What the forty times higher price buys, and how each wants to be fed."
tags: [lidar, slam, nav2]
keywords: [2d-lidar, laser-scanner, ydlidar, t-mini-plus, x3-pro, 4ros, tw3, yahboom, lds-03, lds-02, turtlebot3, n10, leishen, lslidar, lakibeam, richbeam, hokuyo, ust-10lx, utm-30lx, sick, tim571, benewake, vls-h5, underwater, pool]
kind: 2d-lidar
alternatives: [slamtec-rplidar, ldrobot-ld19]
evidence: researched
last_verified: 2026-12-29
---

# 2D lidars of other makers

You meet these on robots that you copy or buy. For a robot of your own start with the [guide](../../guides/choose-a-lidar-and-a-depth-camera.md): for a flat it
says [RPLIDAR C1](slamtec-rplidar.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Range (m) | Range on dark (m) | Nearest (m) | Points a second | Rate (Hz) | Angle step (°) | Logic (V) | Error (mm) | Sunlight (lux) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-mini Plus | YDLIDAR | 12 | 4 | 0.05 | 4,000 | 6-12 | 0.54 | 3.3 | 20 | 60,000 | — | 4.8-5.2 | 45 | 38.6 × 38.6 × 33.9 | UART | [$79](https://www.yahboom.store/products/t-mini-plus-lidar), 2026-12-29 | [2026-12-24](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/YDLIDAR_T-mini_Plus_Datasheet.pdf?v=1771759127) | 0.54° at 6 turns a second. Takes up to 1 A for a moment at the start; more than 5.2 V can damage it. At Yahboom, with a USB adapter and its cable |
| LDS-03 | ROBOTIS | 12 | — | 0.05 | 4,000 | 10 | 0.9 | 3.3 | 10-20 | 60,000 | — | 5 | 42 | 54.7 × 39.7 × 34 | UART | — | [2026-12-24](https://docs.robotis.com/docs/systems/turtlebot3/more_info/lds_03/) | Error 10 mm up to 1 m, 20 mm beyond. It only sends. No price in USD was found on 2026-12-24 |
| N10 | LSLIDAR | 12 | — | 0.02 | 4,500 | 6-12 | 0.48-0.96 | — | 30-45 | 4,000 | 1 | 4.75-5.25 | 60 | Ø52 × 36.1 | UART | [$100](https://aifitlab.com/products/lslidar-n10-lidar), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/lslidar-n10-lidar), a seller's figures | Only 4,000 lux, so not beside a sunny window. With its serial adapter |
| LakiBeam 1 | RichBeam | 25 | 15 | — | — | 10-30 | 0.1-0.25 | — | 20 | — | 2 | 9-36 | 160 | 60 × 60 × 80 | ethernet, USB | [$399](https://aifitlab.com/products/richbeam-lakibeam-lidar), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/richbeam-lakibeam-lidar), a seller's figures | Sees 270°. 0.1° at 10 turns a second. The 1S and the 1L have the same figures at this shop and other prices |
| UST-10LX | Hokuyo | 10 | 4 | 0.06 | — | 40 | 0.25 | — | 40 | 80,000 | — | 10-30 | 130 | 50 × 50 × 70 | ethernet | [$1,200](https://acroname.com/store/scanning-laser-rangefinder-ethernet-r359-ust-10lx), 2026-12-24 | [2026-12-24](https://www.hokuyo-aut.jp/search/single.php?serial=167) | Sees 270°. 40 Hz is computed from 25 ms a scan. The maker warns of direct sun all the same |
| UTM-30LX | Hokuyo | 30 | — | 0.1 | — | 40 | 0.25 | — | 30-50 | — | — | 10.8-13.2 | 370 | 60 × 60 × 87 | USB | [$3,975](https://acroname.com/store/r314-hokuyo-laser4), 2026-12-24 | [2026-12-24](https://www.hokuyo-aut.jp/search/single.php?serial=169) | Sees 270°. 12 V within 10 %, so never straight on a battery of 4 cells or more. 40 Hz is computed from 25 ms a scan |
| TiM571-2050101 | SICK | 25 | 8 | 0.05 | — | 15 | 0.33 | — | — | 80,000 | 4 | 9-28 | 250 | 60 × 60 × 86 | ethernet | [$3,737.20](https://www.digikey.com/en/products/detail/sick-inc/1075091/12661837), 2026-12-24 | [2026-12-24](https://www.sick.com/media/pdf/4/44/444/dataSheet_TiM571-2050101_1075091_en.pdf) | Sees 270°. It measures; it is not one of SICK's safety scanners. Out of stock at this shop on 2026-12-24 |
| LD14P | LDROBOT | 8 | — | 0.1 | 4,000 | 2-8 | — | — | — | — | 1.5 | 5 | — | — | UART | [$59](https://makerspet.com/product/ldrobot-ld14p-lidar/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/ldrobot-ld14p-lidar/), a seller's figures | Power computed from its usual 300 mA at 5 V |
| VLS-H5 (SEN0756 at DFRobot) | Benewake | 5 | — | 0.1 | — | 6 | 1 | — | — | 100,000 | — | 5.4 | — | 52 × 75 × 53.1 | UART | [$199](https://www.dfrobot.com/product-3138.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-3138.html), a seller's figures | In clear water, on a thing of 30 %. In cloudy water, 4 NTU, 1.5 m are left. IPX8, down to 4 m. 5.4 V within 5 %. The shop says 100,000 lux in its table and 160,000 above it |
| T-mini Plus, 25 m version | YDLIDAR | 25 | — | 0.05 | 4,000 | 6-12 | 0.54 | 3.3 | 20 | 60,000 | — | 4.8-5.2 | 45 | 38.6 × 38.6 × 33.9 | UART | [$129](https://www.yahboom.store/products/t-mini-plus-lidar), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/t-mini-plus-lidar), a seller's figures | The error is up to 12 m, then 80 mm. Not more points than the 12 m one: at 25 m and 6 turns a second they lie 24 cm apart (computed). No figure for dark things. Takes 0.84 A as it starts. With a USB adapter and its cable |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| T-mini Plus; T-mini Plus, 25 m version | [STEP](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/YDLIDAR_T-mini_Plus.STEP), from the shop AIFITLAB |
| UST-10LX | [STEP](https://www.hokuyo-aut.jp/search/single.php?serial=167), Hokuyo asks for a login |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Robot | Take | Why |
|---|---|---|
| Of a kilogram, on 5 V | T-mini Plus | the smallest case. On [Yahboom's ESP32 car](../../robots/yahboom-microros-cars.md) |
| The same in a hall | T-mini Plus, 25 m version | twice the range in the same case, but not one point more [9] |
| A TurtleBot3 | LDS-03 | the one its software knows. ROBOTIS replaced the LDS-02 by it in 2025 [1] |
| A cheap indoor one | N10 | on [FastBot](../../robots/fastbot.md). Bad in sunlight |
| 24 V battery, Ethernet, two or more lidars | LakiBeam 1 | takes 9 to 36 V straight. Two are on the [ROBOTIS AI Worker](../../robots/robotis-ai-worker.md) |
| Fast: races, or arms that move | UST-10LX | a scan every 25 ms. On [RoboRacer](../../robots/f1tenth.md) cars |
| Works in a factory all day | TiM571 | IP67, and SICK gives a mean time to failure of 100 years [2]. On [Fetch](../../robots/fetch.md) |
| Cleans or maps a pool, under water | VLS-H5 | the only one here that works there, to 5 m in clear water [8] |
| You repair a [PR2](../../robots/pr2.md) | UTM-30LX | in a new design the UST family is lighter and takes 10 to 30 V |

**What the money buys:** 25 to 40 scans a second instead of 6 to 12, a finer step, a tight case, and a wide supply. The map of a flat does not get better by it. A
robot faster than about 1 m/s does need it: at 2 m/s and 10 scans a second it moves 20 cm between two looks (computed).

## Using it

- **Small ones speak 3.3 V serial.** Each has its own speed: 230,400 baud for the T-mini Plus [3] and the N10 [4], 115,200 for the LDS-03 [5].
- **Give the T-mini Plus its own 5 V.** It takes up to 1 A as it starts, and more than 5.2 V may damage it [3].
- **Ethernet ones have a fixed address.** Give the computer's port one in the same range, and with two lidars change one of them first.
- **270° leaves a blind quarter.** Put it at a front corner; two on opposite corners see all round.
- **ROS 2:** drivers and filters are in [perception-lidar](../../../skills/perception-lidar/SKILL.md).

## Traps

- **None here is a safety scanner.** They measure, and nobody promises that they never miss a leg. A certified safety lidar is another
  product, from SICK and Hokuyo too.
- **The UTM-30LX wants 12 V within 10 %** [6]. A 4-cell pack is above that when full: feed it from a [converter](../power/voltage-converter.md).
- **"Range" is on white.** On black the T-mini Plus sees 4 m [3], the UST-10LX 4 m [7], the TiM571 8 m [2].
- **4,000 lux for the N10** [4] is a bright office. Beside a sunny window it loses points.
- **The X3 Pro of YDLIDAR costs the same as the T-mini Plus** at Yahboom and sees 8 m by angle, not by time of flight [10]. Take the T-mini Plus.
- **Waterproof means dear.** YDLIDAR's 4ROS, IP65, 30 m and made for full sun, costs a quarter more than an [RPLIDAR S2](slamtec-rplidar.md), which has IP65 and 30 m too [11]. Its TW3 for pools costs three times as much as the VLS-H5 for the same 5 m [12].
- **Names nearly the same:** N10 and N10P, LakiBeam 1, 1S and 1L, UST-10LX and UST-10LX-H01 have other figures or prices.

## Alternatives

- [SLAMTEC RPLIDAR](slamtec-rplidar.md) and [LDROBOT LD19](ldrobot-ld19.md): the usual ones, with their own pages.
- [Livox Mid-360](livox-mid-360.md) and other 3D lidars: they see table tops too.

## Sources

1. [ROBOTIS e-Manual: LDS-03, which replaced the LDS-02](https://emanual.robotis.com/docs/en/platform/turtlebot3/appendix_lds_03/), accessed 2026-12-24
2. [SICK: TiM571-2050101 data sheet](https://www.sick.com/media/pdf/4/44/444/dataSheet_TiM571-2050101_1075091_en.pdf), accessed 2026-12-24
3. [YDLIDAR: T-mini Plus data sheet, at AIFITLAB](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/YDLIDAR_T-mini_Plus_Datasheet.pdf?v=1771759127), accessed 2026-12-24
4. [AIFITLAB: LSLIDAR N10](https://aifitlab.com/products/lslidar-n10-lidar), accessed 2026-12-24
5. [ROBOTIS Docs: LDS-03](https://docs.robotis.com/docs/systems/turtlebot3/more_info/lds_03/), accessed 2026-12-24
6. [Hokuyo: UTM-30LX](https://www.hokuyo-aut.jp/search/single.php?serial=169), accessed 2026-12-24
7. [Hokuyo: UST-10LX and 20LX](https://www.hokuyo-aut.jp/search/single.php?serial=167), accessed 2026-12-24
8. [DFRobot: VLS-H5 of Benewake](https://www.dfrobot.com/product-3138.html), accessed 2026-12-29
9. [Yahboom: T-mini Plus, 12 and 25 m](https://www.yahboom.store/products/t-mini-plus-lidar), accessed 2026-12-29
10. [Yahboom: YDLIDAR X3 Pro](https://www.yahboom.store/products/eai-x3), accessed 2026-12-29
11. [Yahboom: YDLIDAR 4ROS](https://www.yahboom.store/products/ydlidar-4ros), accessed 2026-12-29
12. [Yahboom: YDLIDAR TW3](https://www.yahboom.store/products/ydlidar-tw3), accessed 2026-12-29
