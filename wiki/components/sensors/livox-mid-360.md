---
type: part
name: Livox Mid-360
summary: A 265 g 3D lidar that sees all round and up to 52° above the horizon, 200,000 points a second out to 40 m on dark things, with an IMU inside; the eye of humanoids, dogs and robots that must see table tops.
tags: [lidar, point-cloud, sensor-fusion]
keywords: [livox, mid-360, mid-360s, mid-360l, 3d-lidar, imu, lidar-inertial, fast-lio, unitree-g1, ethernet, vanjee, wlr-722]
kind: 3d-lidar
alternatives: [slamtec-rplidar, realsense-d400]
evidence: researched
last_verified: 2026-12-29
---

# Livox Mid-360

A 3D lidar the size of a tennis ball. Its rays go all round and upwards, never along the same path twice, so a standing robot sees more
of the room every second. [Unitree's G1](../../robots/unitree-g1.md) and [Pixel](../../robots/cmu-pixel.md) carry one.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Range (m) | Range on dark (m) | Nearest (m) | View (°) | Points a second | Rate (Hz) | Angle step (°) | Axes | Error (mm) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mid-360 | Livox | 70 | 40 | 0.1 | 360 × 59 | 200,000 | 10 | — | — | 20 | 6.5 | 9-27 | 265 | 65 × 65 × 60 | ethernet | [$979](https://dronexl.co/2026/09/21/livox-mid-360l-lidar-half-point-rate-robots/), 2026-09-21 | [2026-12-23](https://www.livoxtech.com/mid-360/specs) | Error at 10 m. The price is Livox's list price before US tariffs, as DroneXL reports it |
| Mid-360S | Livox | — | 40 | 0.1 | 360 × 59 | 200,000 | — | — | — | — | — | — | 265 | 65 × 65 × 60 | ethernet | [$899](https://aifitlab.com/products/livox-mid-360-lidar), 2026-12-24 | [2026-12-24](https://www.livoxtech.com/mid-360s) | — |
| Mid-360L | Livox | — | 45 | 0.1 | 360 × 44 | 100,000 | — | — | — | — | — | — | 245 | 65 × 65 × 63 | ethernet | [$600](https://aifitlab.com/products/livox-mid-360l-lidar), 2026-12-24 | [2026-12-24](https://www.livoxtech.com/mid-360l) | — |
| 4D lidar L1 | Unitree | — | — | — | — | — | — | — | — | — | — | — | — | — | — | [$249](https://shop.unitree.com/products/unitree-4d-lidar-l2), 2026-12-23 | [2026-12-23](https://shop.unitree.com/products/unitree-4d-lidar-l2) | — |
| 4D lidar L2 | Unitree | — | — | — | — | — | — | — | — | — | — | — | — | — | — | [$419](https://shop.unitree.com/products/unitree-4d-lidar-l2), 2026-12-23 | [2026-12-23](https://shop.unitree.com/products/unitree-4d-lidar-l2) | — |
| Airy Lite | RoboSense | 60 | 30 | 0.1 | 360 × 45 | 144,000 | 10 | — | — | 10 | 6 | 9-32 | 235 | 72.5 × 64.2 × 65 | ethernet | [$760](https://aifitlab.com/products/robosense-airy-lite-lidar), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/robosense-airy-lite-lidar), a seller's figures | 24 lines, 1.96° apart. The cable with its plug costs extra |
| WLR-722, 32 lines | Vanjee | — | 40 | 0.2 | 360 × 62 | — | 10 | 0.3 | 6 | 20 | 5 | 12-32 | 265 | Ø75 × 75 | ethernet | [$749](https://www.yahboom.store/products/wlr-722-32), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/wlr-722-32), a seller's figures | Sees from 12° below to 50° above the horizon, with 2° between the lines. IP67. The supply must give more than 20 W. With Yahboom's cable for network, power and GPS |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Mid-360 | [STEP](https://terra-1-g.djicdn.com/65c028cd298f4669a7f0e40e50ba1131/Mid360/mid-360-asm.stp) |
| Mid-360S | [STEP](https://terra-1-g.djicdn.com/65c028cd298f4669a7f0e40e50ba1131/Mid-360S/Mid-360S%203D%20Model/mid-360S.stp) |
<!-- models:end -->

## Specs

| Spec | Value | Source |
|---|---|---|
| View | 360° round, 7° below to 52° above the horizon | [1] |
| Range | "dark" is a surface that returns 10 % of the light, "bright" one with 80 % | [1] |
| Error | 2 cm at 10 m, 3 cm at 0.2 m (one standard deviation) | [1] |
| Inside | an IMU, model ICM40609 | [1] |
| Supply | up to 14 W while it heats itself below 0 °C | [1] |
| Body | IP67 | [1] |

**The family in 2026.** The Mid-360S is the newer model, with the same view and weight [2]. The Mid-360L, announced in September, gives half
the points for less money [3]. It sees less of the height, 44° in place of 59° [6].

## Using it

- **Ethernet, not USB.** The robot's computer needs a free port and a fixed address in the lidar's network.
- **ROS 2:** `livox_ros_driver2` builds on Humble and Jazzy [4]. From there use its points and IMU together, for example with RKO-LIO or
  [RTAB-Map](../../software/perception/rtab-map.md): [Choose a SLAM system](../../guides/choose-a-slam-system.md).
- **For Nav2,** cut a slice of the points at the robot's height into a flat scan, or feed all of them to a 3D cost map.

## Traps

- **It looks up, not down.** On a base 30 cm high, mounted upright, it first sees the floor 2.4 m away (computed). Mount it upside down on a
  mast, tilt it, or add a camera for the ground in front.
- **Everything above it is in the picture.** A column, arms or a head fill its view with the robot itself. Mask them.
- **27 V is the limit** [1]. A full 24 V LiFePO4 pack has 29.2 V: feed it through a converter.
- **Glass and mirrors stay invisible,** as for every lidar.

## Alternatives

- [SLAMTEC RPLIDAR](slamtec-rplidar.md) and a depth camera: a third of the price for a robot on flat floors.
- Unitree's 4D lidars L1 and L2, at about a quarter and less than half of the price [5]: less range and fewer points, but all round and 3D.
- **RoboSense Airy Lite,** in the table above: also cheaper, with 24 regular lines and a view from the horizon up to 45° [7].
- **Vanjee WLR-722,** in the table above, for less than a Mid-360: 32 regular lines from 12° below the horizon to 50° above, and a supply of 12 to 32 V. So **it runs straight from a 24 V pack,** of six lithium-ion cells (25.2 V when full) or eight LiFePO4 (29.2 V). The Mid-360 ends at 27 V: it bears the first with little room and needs a converter for the second. Sold by Yahboom, whose lessons are for ROS 2 [8].
- **A [flash lidar](flash-lidar.md)** at a third of the price: no moving part, but it sees a third of the circle.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Livox: Mid-360 specifications](https://www.livoxtech.com/mid-360/specs), accessed 2026-12-23
2. [Livox: Mid-360S](https://www.livoxtech.com/mid-360s), accessed 2026-12-24
3. [DroneXL: Livox halves the point rate to cut the cost, 2026-09-21](https://dronexl.co/2026/09/21/livox-mid-360l-lidar-half-point-rate-robots/), accessed 2026-12-23
4. [livox_ros_driver2 README](https://github.com/Livox-SDK/livox_ros_driver2), accessed 2026-12-23
5. [Unitree shop: 4D lidar L1 and L2](https://shop.unitree.com/products/unitree-4d-lidar-l2), accessed 2026-12-23
6. [Livox: Mid-360L](https://www.livoxtech.com/mid-360l), accessed 2026-12-24
7. [AIFITLAB: RoboSense Airy Lite](https://aifitlab.com/products/robosense-airy-lite-lidar), accessed 2026-12-24
8. [Yahboom: Vanjee WLR-722](https://www.yahboom.store/products/wlr-722-32), accessed 2026-12-29
