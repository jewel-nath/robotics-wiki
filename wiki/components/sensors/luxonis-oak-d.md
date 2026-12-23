---
type: part
name: Luxonis OAK-D cameras
summary: Stereo depth cameras with a chip that runs a neural network on board, so a Raspberry Pi gets both the distance and the name of an object; the OAK-D Lite is $269, the wide OAK-D Pro W with projector and night light $529.
tags: [depth-vision, computer-vision, edge-ai]
keywords: [luxonis, oak-d, oak-d-lite, oak-d-pro-w, oak-4, depthai, depth-camera, stereo, myriad, rvc2, object-detection]
kind: depth-camera
maker: luxonis
model: OAK-D series
specs: {range_m: "0.8-12 (Lite), 0.7-12 (Pro W)", baseline_mm: 75, fov_deg: "73 x 58 (Lite), 127 x 79.5 (Pro W)", ai_tops: 1.4}
interfaces: [usb]
cost: {usd: 269, qty: 1, as_of: 2026-12-23, source: "https://shop.luxonis.com/collections/oak-cameras-1"}
where_to_buy:
  - {seller: Luxonis, url: "https://shop.luxonis.com/collections/oak-cameras-1", as_of: 2026-12-23}
datasheet: "https://docs.luxonis.com/hardware/products/oak-d-lite"
alternatives: [realsense-d400, orbbec-gemini-330, stereolabs-zed]
evidence: researched
last_verified: 2026-12-23
---

# Luxonis OAK-D cameras

A depth camera with its own small AI chip. It finds people, cups or markers and reports where they are, while the robot's computer rests.
[TurtleBot 4](../../robots/turtlebot.md) carries one.

## Specs

| Figure | OAK-D Lite | OAK-D Pro W |
|---|---|---|
| Best range | about 0.8 to 12 m [1] | about 0.7 to 12 m [2] |
| Nearest | about 20 to 40 cm with special settings [1] | the same [2] |
| Depth cameras' view | 73 × 58° [1] | 127 × 79.5° [2] |
| Projector and infrared light | no | yes [2] |
| Chip | 4 TOPS, of which 1.4 for AI [1] | the same [2] |
| IMU | 6 axes; the first ones, from Kickstarter, have none [1] | 9 axes, BNO086 [2] |
| Price | $269 [3] | $529 [3] |

The plain OAK-D is $329. The new OAK 4 D is a whole small computer, at $1,049 [3].

## Using it

- **DepthAI** is Luxonis's library for Python and C++. You build a chain of cameras, networks and outputs, and it runs on the camera.
- **ROS 2:** `depthai-ros` publishes pictures, depth and the found objects.
- **Networks** must be converted for the chip first. Small detectors run well; language models do not fit.
- **Power:** use a supply of 5 V, 3 A. A plain USB-A port is too weak for the Pro models [2].

## Traps

- **1.4 TOPS is small** beside a Jetson Orin Nano's 67. Take the camera for one detector, not as the robot's brain.
- **Close work is not its strength.** For a wrist, a RealSense D405 sees from 7 cm.
- **The Lite has no projector,** so white walls give holes.

## Alternatives

- [RealSense D400](realsense-d400.md), [Orbbec Gemini 330](orbbec-gemini-330.md): depth only, nearer and better known in robots.
- [Stereolabs ZED](stereolabs-zed.md): when an NVIDIA computer is on board anyway.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Luxonis docs: OAK-D Lite](https://docs.luxonis.com/hardware/products/oak-d-lite), accessed 2026-12-23
2. [Luxonis docs: OAK-D Pro W](https://docs.luxonis.com/hardware/products/oak-d-pro-w), accessed 2026-12-23
3. [Luxonis shop: OAK cameras](https://shop.luxonis.com/collections/oak-cameras-1), accessed 2026-12-23
