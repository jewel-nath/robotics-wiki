---
type: part
name: Luxonis OAK-D cameras
summary: Stereo depth cameras with a chip that runs a neural network on board, so a Raspberry Pi gets both the distance and the name of an object; the OAK-D Lite is the cheap one, the wide OAK-D Pro W with projector and night light costs twice as much.
tags: [depth-vision, computer-vision, edge-ai]
keywords: [luxonis, oak-d, oak-d-lite, oak-d-pro-w, oak-4, depthai, depth-camera, stereo, myriad, rvc2, object-detection]
kind: depth-camera
alternatives: [realsense-d400, orbbec-gemini-330, stereolabs-zed, smart-camera]
evidence: researched
last_verified: 2026-12-23
---

# Luxonis OAK-D cameras

A depth camera with its own small AI chip. It finds people, cups or markers and reports where they are, while the robot's computer rests.
[TurtleBot 4](../../robots/turtlebot.md) carries one.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | View (°) | AI speed (TOPS) | Axes | Eyes apart (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| OAK-D Lite | 0.8-12 | 0.2 | 73 × 58 | 1.4 | 6 | 75 | USB | [$269](https://shop.luxonis.com/collections/oak-cameras-1), 2026-12-23 | [2026-12-23](https://docs.luxonis.com/hardware/products/oak-d-lite) | Nearest with special settings, otherwise about 0.4 m. The first ones have no motion sensor |
| OAK-D Pro W | 0.7-12 | 0.2 | 127 × 79.5 | 1.4 | 9 | 75 | USB | [$529](https://shop.luxonis.com/collections/oak-cameras-1), 2026-12-23 | [2026-12-23](https://docs.luxonis.com/hardware/products/oak-d-pro-w) | Nearest with special settings, otherwise about 0.4 m |
| OAK-D | — | — | — | — | — | — | USB | [$329](https://shop.luxonis.com/collections/oak-cameras-1), 2026-12-23 | [2026-12-23](https://shop.luxonis.com/collections/oak-cameras-1) | — |
| OAK 4 D | — | — | — | — | — | — | — | [$1,049](https://shop.luxonis.com/collections/oak-cameras-1), 2026-12-23 | [2026-12-23](https://shop.luxonis.com/collections/oak-cameras-1) | — |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| OAK-D Lite | [STEP](https://oak-files.fra1.cdn.digitaloceanspaces.com/OAK-D-Lite/DM9095_enclosure.stp), its case |
| OAK-D Pro W | [STEP](https://oak-files.fra1.cdn.digitaloceanspaces.com/OAK-D-Pro/DM9098ProW_enclosure.stp), its case |
| OAK-D | [STEP](https://oak-files.fra1.cdn.digitaloceanspaces.com/OAK-D/BW1098OAK_enclosure.stp), its case |
| OAK 4 D | [STEP](https://oak-files.fra1.cdn.digitaloceanspaces.com/OAK4-D/260430_OAK4-D-ALL_CCMS_ENCLOSURE.step) |
<!-- models:end -->

## Specs

| Figure | OAK-D Lite | OAK-D Pro W |
|---|---|---|
| Nearest | about 20 to 40 cm with special settings [1] | the same [2] |
| Projector and infrared light | no | yes [2] |
| Chip | 4 TOPS, of which 1.4 for AI [1] | the same [2] |
| IMU | the first ones, from Kickstarter, have none [1] | BNO086 [2] |

The plain OAK-D stands between the two in price. The new OAK 4 D is a whole small computer and costs about four times as much as the
Lite [3].

## Using it

- **DepthAI** is Luxonis's library for Python and C++. You build a chain of cameras, networks and outputs, and it runs on the camera.
- **ROS 2:** `depthai-ros` publishes pictures, depth and the found objects.
- **Networks** must be converted for the chip first. Small detectors run well; language models do not fit.
- **Power:** use a supply of 5 V, 3 A. A plain USB-A port is too weak for the Pro models [2].

## Traps

- **How fast:** YOLO11n makes 28 pictures a second at 416 x 416 and 13 at 640 x 640, measured by Luxonis on this chip [4].
- **1.4 TOPS is small** beside a Jetson Orin Nano's 67. Take the camera for one detector, not as the robot's brain.
- **Close work is not its strength.** For a wrist, a RealSense D405 sees from 7 cm.
- **The Lite has no projector,** so white walls give holes.

## Alternatives

- [RealSense D400](realsense-d400.md), [Orbbec Gemini 330](orbbec-gemini-330.md): depth only, nearer and better known in robots.
- [Stereolabs ZED](stereolabs-zed.md): when an NVIDIA computer is on board anyway.
- [Smart cameras](smart-camera.md): the OAK-1 is this camera with one eye and no depth, and cheaper ones speak to an Arduino.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Luxonis docs: OAK-D Lite](https://docs.luxonis.com/hardware/products/oak-d-lite), accessed 2026-12-23
2. [Luxonis docs: OAK-D Pro W](https://docs.luxonis.com/hardware/products/oak-d-pro-w), accessed 2026-12-23
3. [Luxonis shop: OAK cameras](https://shop.luxonis.com/collections/oak-cameras-1), accessed 2026-12-23
4. [Luxonis docs: RVC2, with measurements](https://docs.luxonis.com/hardware/platform/rvc/rvc2), accessed 2026-12-29
