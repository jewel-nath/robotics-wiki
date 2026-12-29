---
type: part
name: Flash lidar (ToFFuture XT-M60 Pro)
summary: "A lidar without a moving part that lights the whole scene at once and measures 160 x 60 distances, in full sun too: what it is good for on a base, why it sees ghosts beside shiny walls, and when a depth camera or a lidar that turns is the better buy."
tags: [lidar, point-cloud, outdoor, ros2]
keywords: [flash-lidar, solid-state, itof, tof, toffuture, xintan, xt-m60, xt-m60-pro, sen0768, dfrobot, blind-spot, obstacle-avoidance, multipath, agv, amr, 3d-lidar]
kind: 3d-lidar
alternatives: [orbbec-gemini-330, livox-mid-360, slamtec-rplidar]
evidence: vendor-claim
last_verified: 2026-12-29
---

# Flash lidar (ToFFuture XT-M60 Pro)

A camera that measures: one flash of infrared light, and each of its 160 x 60 pixels gets a distance. Nothing turns, so nothing wears. It fills the blind place
in front of a base: pallets, kerbs, forks of a truck. DFRobot sells it as the SEN0768.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Range on dark (m) | Nearest (m) | View (°) | Pixels | Points a second | Rate (Hz) | Angle step (°) | Sunlight (lux) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XT-M60 Pro (SEN0768 at DFRobot) | 15 | 7 | 0.3 | 120 × 45 | 160 × 60 | 96,000 | 1-30 | 0.75 | 100,000 | 6 | 9-36 | 179 | 80 × 40 × 45 | ethernet | [$299](https://www.dfrobot.com/product-3181.html), 2026-12-29 | [2026-12-29](https://www.toffuture.com/AppUpload/File/d5c95323f2324dd6a9c2d70613a9ee17.pdf) | Both ranges are outdoors, 15 m on a thing of 50 %. Indoors 20 m. IP65. The supply must give 3 A. DFRobot names no maker, but links to the code of ToFFuture and prints the figures of its XT-M60 Pro. 13 pieces in stock on the day |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above. We found no measurement by anybody but the maker.

**Whose is it?** DFRobot names no maker. Its wiki links to the code of ToFFuture in Shanghai [7][3], and size, mass, view, range and supply are those in ToFFuture's manual of the XT-M60 Pro [2]. So we take it for the same product.
ToFFuture sells a smaller XT-M60 too: 12 to 24 V and IP55, with other figures [4].

## Take it or not

| The robot | Take | Why |
|---|---|---|
| Works outdoors by day, and must see low things in front | **this one** | made for 100,000 lux, IP65, and straight from a 12 or 24 V battery [2] |
| Drives indoors | a depth camera such as the [Gemini 335](orbbec-gemini-330.md) | cheaper, many more pixels, a colour picture too, and tested drivers |
| Needs a map | a [2D lidar](slamtec-rplidar.md), or a [Mid-360](livox-mid-360.md) | they see all round. This one sees a third of the circle |
| Is small, and runs on a microcontroller | an [8 x 8 or 64 x 8 matrix](distance-sensor.md) | a serial line in place of Ethernet, less than a tenth of the power |

**What 160 x 60 is worth:** 0.75° are 2.6 cm at 2 m and 6.5 cm at 5 m (computed). From 2.3 m on a chair leg of 3 cm is thinner than one pixel; a kerb stays.

## Using it

- **Range:** outdoors 15 m on a thing that returns half of the light, 7 m on a dark one of 10 %; indoors 0.3 to 20 m [1][2]. ToFFuture's page says 20 m on white and 8 m on dark outdoors [4]. Plan with the 7 m.
- **Error:** 1 to 2 % [4], so 2 to 4 cm at 2 m (computed). A cable or a thin mat on the floor is lost in that.
- **Supply:** 9 to 36 V, and the source must give 3 A, though it takes 6 W on average [2]. A full pack of 8 LiFePO4 cells has 29.2 V: fine by the manual. ToFFuture's page says 10 to 36 V [4], and its general note for all its lidars 12 to 25 V [5]: ask before you go above 25.
- **Ethernet:** its address is 192.168.0.101. Give the computer another one in the same range [5].
- **ROS 2:** [xtsdk_ros](https://github.com/XT-Toffuture/xtsdk_ros) names Foxy, Humble and Jazzy, on a PC and on ARM, and publishes points, a depth picture and a grey picture. Its guide is in Chinese, with a second one in English. The repository has **no licence** and calls itself confidential, though it is public [3].
  Ask before you build a product on it. We did not run it.
- **Set it up with the maker's Windows program first,** as the maker asks: the exposure time is tuned by the strength of the signal, which RViz does not show well [5].
- **Dark and shiny things in one picture:** switch on HDR, with two or three exposure times. It costs pictures a second [6].

## Traps

- **Ghosts from the wall beside it.** All the light goes out at once. What bounces off a wall, a floor or the robot's own bumper onto another thing changes its distance [5]. Keep the front clear: the light goes out over 130 x 52°, wider than it sees [2].
- **Nothing nearer than 30 cm counts** [1]. Add a [bumper](touch-sensor.md).
- **It gets hot.** The maker asks for cooling so that the case stays under 60 °C; much too hot, it switches off until it has cooled [2]. Screw it onto metal.
- **Never pull its plug under power:** that can destroy it [2].
- **Two of them** may disturb each other. ToFFuture's front page promises protection against that, for its lidars in general and without a figure: try it.
- **No safety device.** It is no certified safety scanner, whatever "obstacle detection" sounds like.

## Alternatives

- [Livox Mid-360](livox-mid-360.md) and Unitree's lidars: all round.
- [Orbbec Gemini 330](orbbec-gemini-330.md) and [RealSense D400](realsense-d400.md): depth with colour.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [DFRobot: flash solid-state lidar SEN0768](https://www.dfrobot.com/product-3181.html), accessed 2026-12-29
2. [ToFFuture: manual of the XT-M60 Pro, v3.1, 2026-08, in Chinese](https://www.toffuture.com/AppUpload/File/d5c95323f2324dd6a9c2d70613a9ee17.pdf), accessed 2026-12-29
3. [ToFFuture: xtsdk_ros](https://github.com/XT-Toffuture/xtsdk_ros), accessed 2026-12-29
4. [ToFFuture: the XT-M60 family compared, in Chinese](https://www.toffuture.com/products/m60), accessed 2026-12-29
5. [ToFFuture: notes on starting its lidars, in Chinese](https://www.toffuture.com/AppUpload/File/24ba4cc29bca4ba6a2590c46c23ff9ea.pdf), accessed 2026-12-29
6. [ToFFuture: common questions, written for its XT-S240, in Chinese](https://www.toffuture.com/AppUpload/File/505d030ee86e48c387be62b757ca01e1.pdf), accessed 2026-12-29
7. [DFRobot wiki: SEN0768](https://wiki.dfrobot.com/sen0768), accessed 2026-12-29
