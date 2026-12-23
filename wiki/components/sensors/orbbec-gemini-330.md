---
type: part
name: Orbbec Gemini 330 depth cameras
summary: Stereo depth cameras with the depth chip inside, a wide 90 × 65° view and an IMU in every model; the Gemini 335 costs $264 and sees from 10 cm, the 335L and 336L reach 6 m, so they rival a RealSense for less money.
tags: [depth-vision]
keywords: [orbbec, gemini-335, gemini-335l, gemini-336, gemini-336l, gemini-2, astra, depth-camera, rgb-d, stereo, imu, orbbec-sdk]
kind: depth-camera
maker: orbbec
model: Gemini 330 series
specs: {range_m: "0.26-3 (335), 0.25-6 (335L, 336L)", min_range_m: "0.10 (335), 0.17 (L models)", fov_deg: "90 x 65", depth_px: "1280 x 800", fps: 30, power_w: 3, mass_g: "97 to 135"}
interfaces: [usb]
cost: {usd: 264, qty: 1, as_of: 2026-12-23, source: "https://store.orbbec.com/products/gemini-335"}
where_to_buy:
  - {seller: Orbbec, url: "https://store.orbbec.com/products/gemini-335", as_of: 2026-12-23}
datasheet: "https://www.orbbec.com/products/stereo-vision-camera/gemini-335/"
alternatives: [realsense-d400, stereolabs-zed, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-23
---

# Orbbec Gemini 330 depth cameras

The same idea as a RealSense D435i: two infrared cameras, a projector and a chip that works out the depth. The view is a little wider, the
nearest distance shorter and the price lower. [OpenAMRobot](../../robots/openamrobot.md) has a 336L at the front of its base;
[MOSS](../../robots/moss.md) and [OHHO OmniBot](../../robots/ohho-omnibot.md) use older Orbbec cameras.

## Specs

| Figure | Gemini 335 | Gemini 336L |
|---|---|---|
| Best range | 0.26 to 3 m [1] | 0.25 to 6 m [2] |
| Nearest | 10 cm [1] | 17 cm [2] |
| Depth view | 90 × 65° [1] | 90 × 65° [2] |
| Depth pixels | up to 1280 × 800, 30 a second [1] | the same [2] |
| Colour view | 86 × 55° [1] | 94 × 68° [2] |
| Error | under 1.5 % at 2 m [1] | see its sheet |
| IMU, trigger input | yes [1] | yes [2] |
| Power, plug | under 3 W, USB 3 type C [1] | the same [2] |
| Body | 90 × 25 × 30 mm, 97 g, dust-proof (IP5X) [1] | 124 × 29 × 27.7 mm, 135 g, IP65 [2] |
| Price | $264 [3] | $379 [4] |

The letters: **L** has its two cameras farther apart, so it measures farther; **6** at the end has a filter that lets only infrared through,
which helps under lamps and in the sun.

## Using it

- **Software:** the Orbbec SDK on Windows, Linux and ARM boards, and the ROS 2 package
  [OrbbecSDK_ROS2](https://github.com/orbbec/OrbbecSDK_ROS2).
- **As a base's front camera** 20 cm above the floor, level, it sees the floor from about 0.3 m away (computed from its view).
- **Lock the USB plug.** A type C plug works loose on a driving robot.

## Traps

- **Ready-made code mostly expects a RealSense.** Topic names, settings and calibration files differ, so budget a day for the change.
- **"0.10 to 20 m" on the page is what it can report,** not what it measures well. Use the best range.
- **Many old Orbbec cameras are still sold.** Astra and Gemini 2 have other drivers and less light tolerance.

## Alternatives

- [RealSense D435i](realsense-d400.md): $399, the most used one, with code for every robot.
- [Stereolabs ZED](stereolabs-zed.md), [Luxonis OAK-D](luxonis-oak-d.md).
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Orbbec: Gemini 335](https://www.orbbec.com/products/stereo-vision-camera/gemini-335/), accessed 2026-12-23
2. [Orbbec: Gemini 336L](https://www.orbbec.com/products/stereo-vision-camera/gemini-336l/), accessed 2026-12-23
3. [Orbbec store: Gemini 335](https://store.orbbec.com/products/gemini-335), accessed 2026-12-23
4. [Orbbec store: Gemini 336L](https://store.orbbec.com/products/gemini-336l), accessed 2026-12-23
