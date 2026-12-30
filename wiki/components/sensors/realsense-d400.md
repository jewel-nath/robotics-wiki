---
type: part
name: RealSense D400 depth cameras
summary: USB stereo cameras with an infrared projector that measure depth on their own chip - the D435i for bases and heads (0.3 to 3 m), the D405 for the wrist (7 to 50 cm), the D455 for distance (0.6 to 6 m); the most used depth camera in open robots.
tags: [depth-vision]
keywords: [realsense, intel, d435, d435i, d435if, d405, d455, d456, depth-camera, rgb-d, stereo, imu, librealsense, realsense-ros]
kind: depth-camera
alternatives: [orbbec-gemini-330, stereolabs-zed, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-23
---

# RealSense D400 depth cameras

Two infrared cameras and a dot projector, with the depth worked out inside the camera, so it needs no graphics card. About one in six robots
of this wiki uses one. RealSense used to be a part of Intel and is a company of its own now; old links to Intel's pages lead there.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | View (°) | Pixels | Rate (Hz) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| D435i | 0.3-3 | 0.2 | 87 × 58 | 1280 × 720 | up to 90 | — | USB | [$399](https://www.realsenseai.com/product-family/430-series/), 2026-12-23 | [2026-12-23](https://www.realsenseai.com/product-family/430-series/) | On back order at the maker's shop on 2026-12-24 |
| D435 | 0.3-3 | 0.2 | 87 × 58 | 1280 × 720 | up to 90 | — | USB | [$375](https://www.realsenseai.com/product-family/430-series/), 2026-12-23 | [2026-12-23](https://www.realsenseai.com/product-family/430-series/) | On back order at the maker's shop on 2026-12-24, with 6 to 8 weeks to wait |
| D435if | 0.3-3 | 0.2 | 87 × 58 | 1280 × 720 | up to 90 | — | USB | [$425](https://www.realsenseai.com/product-family/430-series/), 2026-12-23 | [2026-12-23](https://www.realsenseai.com/product-family/430-series/) | — |
| D405 | 0.07-0.5 | 0.07 | 87 × 58 | 1280 × 720 | up to 90 | — | USB | [$325](https://www.realsenseai.com/products/d405-series/), 2026-12-23 | [2026-12-23](https://www.realsenseai.com/products/d405-series/) | — |
| D455 | 0.6-6 | — | 87 × 58 | 1280 × 720 | up to 90 | — | USB | [$499](https://www.realsenseai.com/product-family/450-series/), 2026-12-23 | [2026-12-23](https://www.realsenseai.com/product-family/450-series/) | — |
| D457 | 0.6-6 | 0.52 | 87 × 58 | 1280 × 720 | up to 90 | 124 × 29 × 36 | GMSL2 | [$599](https://store.realsenseai.com/buy-intel-realsense-depth-camera-d457.html), 2026-12-29 | [2026-12-29](https://store.realsenseai.com/buy-intel-realsense-depth-camera-d457.html) | IP65. Its driver is made for a Jetson AGX Orin or Xavier with the maker's own receiver board; another board may need changes in it. View and rate are those of the D455 |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| D435i; D435if | [SolidWorks](https://dev.realsenseai.com/download/41950), in it `D435i_Solid.SLDPRT`, the zip holds a file for each camera, none as STEP |
| D435 | [SolidWorks](https://dev.realsenseai.com/download/41950), in it `D435_Solid.SLDPRT`, the zip holds a file for each camera, none as STEP |
| D405 | [SolidWorks](https://dev.realsenseai.com/download/41950), in it `D405_Solid.SLDPRT`, the zip holds a file for each camera, none as STEP |
| D455 | [SolidWorks](https://dev.realsenseai.com/download/41950), in it `D455_Solid.SLDPRT`, the zip holds a file for each camera, none as STEP |
| D457 | [SolidWorks](https://dev.realsenseai.com/download/41950), in it `D457_Solid.SLDPRT`, the zip holds a file for each camera, none as STEP |
<!-- models:end -->

## Which one

| Model | Colour | IMU |
|---|---|---|
| **D405**, for a wrist | from the depth camera, so it fits exactly [1] | no |
| D435 | rolling shutter [2] | no |
| **D435i**, the usual one | rolling shutter [2] | yes |
| D435if, better under lamps and sun | rolling shutter [2] | yes |
| **D455**, for distance | global shutter, same view as the depth [3] | yes |
| D457, the D455 in an IP65 case, on GMSL2 [5] | as the D455 | yes |

The two depth cameras of the D435 family have a
global shutter [2]. Error: under 2 % at 2 m for the D435 [2], 2 % at 50 cm for the D405 [1],
under 2 % at 4 m for the D455 [3]. [Compute the error](../../concepts/what-a-camera-sees.md) at your distance.

## Using it

- **USB 3, and a good cable.** On USB 2 it falls back to small pictures. Two or three cameras on one hub fill it.
- **ROS 2:** `realsense2_camera` installs from apt on Humble and Jazzy [4] and publishes depth, colour and points. The code moved to
  [realsenseai/librealsense](https://github.com/realsenseai/librealsense).
- **On a Jetson** the IMU often needs the library built from source. Plan an evening.
- **A wrist wants the D405.** The D435i is blind under 20 cm, just where the fingers are.
- **For [Nav2](../../software/navigation/nav2.md)** put it at the front of the base, level or a little down, and add its points to the cost map. Many
  robots mount one and never do.

- **The D457 is for a Jetson AGX Orin or Xavier** with RealSense's own receiver board, and on the AGX Orin an adapter board of Leopard Imaging too. The driver names JetPack 5.0.2 and 5.1.2 for the Xavier and 6.0 to 6.2.1 for the Orin; for 7.2 on the Orin it describes another board, the FG12-16CH [6]. On another Jetson take an [Orbbec Gemini 335Lg](orbbec-gemini-330.md): [what runs where](gmsl-camera.md#what-runs-where).

## Traps

- **Blank walls and dark cloth** give holes. The projector helps to about 3 m. On a Jetson a network can work out fuller depth from the two infrared pictures: [Depth from one or two pictures](../../robot-learning/models/depth-from-pictures.md).
- **Several cameras that look at the same place** do not disturb each other much, unlike older depth cameras, but sunlight drowns the dots.
- **The point cloud is heavy.** Ask for 640 × 480 at 15 pictures a second unless you need more.
- **Measure from the right place.** Depth counts from a plane inside the camera, a few millimetres behind the glass.

## Alternatives

- [Orbbec Gemini 330](orbbec-gemini-330.md): wider, nearer and cheaper; fewer robots have ready code for it.
- [Stereolabs ZED](stereolabs-zed.md): better far away and outdoors, but it needs an NVIDIA computer.
- [Luxonis OAK-D](luxonis-oak-d.md): runs a neural network on the camera.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [RealSense: D405 series](https://www.realsenseai.com/products/d405-series/), accessed 2026-12-23
2. [RealSense: D430 series, with the D435 to D436](https://www.realsenseai.com/product-family/430-series/), accessed 2026-12-23
3. [RealSense: D450 series, with the D455 to D457](https://www.realsenseai.com/product-family/450-series/), accessed 2026-12-23
4. [realsense-ros README](https://github.com/realsenseai/realsense-ros), accessed 2026-12-23
5. [RealSense store: D457](https://store.realsenseai.com/buy-intel-realsense-depth-camera-d457.html), accessed 2026-12-29
6. [RealSense: GMSL driver for the D457](https://github.com/realsenseai/realsense_mipi_platform_driver), accessed 2026-12-29
