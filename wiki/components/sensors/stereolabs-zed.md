---
type: part
name: Stereolabs ZED cameras
summary: Passive stereo cameras whose depth is worked out by a neural network on an NVIDIA computer; the $399 ZED Mini has eye spacing and sees from 10 cm, the $499 ZED 2i reaches 12 m and stands rain, and both track their own movement.
tags: [depth-vision, sensor-fusion, jetson]
keywords: [stereolabs, zed-mini, zed-2i, zed-x, zed-x-mini, zed-x-nano, stereo-camera, depth-camera, visual-odometry, gmsl2, teleoperation, vr, nvidia]
kind: depth-camera
maker: stereolabs
model: ZED Mini, ZED 2i, ZED X
specs: {range_m: "0.1-9 (Mini), 0.3-12 (2i)", baseline_mm: "63 (Mini), 120 (2i, X), 50 (X Mini), 18 (X Nano)", needs: "an NVIDIA GPU or Jetson"}
interfaces: [usb, gmsl2]
cost: {usd: 399, qty: 1, as_of: 2026-12-23, source: "https://www.stereolabs.com/store/products/zed-mini"}
where_to_buy:
  - {seller: Stereolabs, url: "https://www.stereolabs.com/store/products/zed-mini", as_of: 2026-12-23}
datasheet: "https://docs.stereolabs.com/docs/development/zed-sdk/modules/depth-sensing/depth-settings"
alternatives: [realsense-d400, orbbec-gemini-330, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-23
---

# Stereolabs ZED cameras

Two good colour cameras and no projector. The depth, the camera's own path, people and objects are all worked out by Stereolabs' software on
an NVIDIA graphics chip. That makes them strong outdoors, far away and for remote control in a headset, and useless on a Raspberry Pi.

## Which one

| Model | Cameras apart | Best range | Shutter, plug | Price |
|---|---|---|---|---|
| **ZED Mini** | 63 mm, like human eyes | 0.1 to 9 m [1] | rolling, USB | $399 [2] |
| **ZED 2i** | 120 mm | 0.3 to 12 m, wide lens [1] | rolling, USB; IP66 | $499 [3] |
| ZED X Nano | 18 mm | for hands | global, GMSL2 | $399 [4] |
| ZED X Mini | 50 mm | for arms | global, GMSL2 | $549 [4] |
| ZED X | 120 mm | | global, GMSL2; IP67 | $599 [4] |

The X models need a capture card or a carrier board with GMSL2, which costs extra, and run up to 15 m of cable without trouble [4].

## Using it

- **Computer:** a PC with an NVIDIA GTX 16 or RTX card, or a Jetson Orin or Thor, with at least 4 GB of memory [5].
- **For teleoperation** take the Mini. Its eyes are as far apart as yours, so a headset shows a natural picture:
  [MABEL's](../../robots/mabel.md) head has a stereo camera for that.
- **Own movement:** the camera reports its path from pictures and IMU. It makes a good reference when you test a base's odometry.
- **ROS 2:** Stereolabs' `zed-ros2-wrapper` publishes depth, points and odometry.

## Traps

- **No NVIDIA chip, no depth.** A Pi 5 or an Intel mini PC sees only two pictures.
- **It shares the graphics chip with your policy.** On an 8 GB Orin Nano a depth network and a learned policy fight for memory. Work out both
  before you buy.
- **White walls and dark rooms.** Without a projector it has nothing to match there. A RealSense or a Gemini does better indoors.
- **USB 2 gives VGA at most** [5].

## Alternatives

- [RealSense D400](realsense-d400.md) and [Orbbec Gemini 330](orbbec-gemini-330.md): depth on the camera, for any computer.
- [Luxonis OAK-D](luxonis-oak-d.md): passive or active stereo with its own chip.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Stereolabs docs: depth range by camera](https://docs.stereolabs.com/docs/development/zed-sdk/modules/depth-sensing/depth-settings), accessed 2026-12-23
2. [Stereolabs store: ZED Mini](https://www.stereolabs.com/store/products/zed-mini), accessed 2026-12-23
3. [Stereolabs: ZED 2i](https://www.stereolabs.com/products/zed-2), accessed 2026-12-23
4. [Stereolabs: ZED X family](https://www.stereolabs.com/products/zed-x), accessed 2026-12-23
5. [Stereolabs docs: recommended computers for the ZED SDK](https://docs.stereolabs.com/docs/development/zed-sdk/specifications), accessed 2026-12-23
