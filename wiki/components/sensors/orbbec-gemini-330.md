---
type: part
name: Orbbec Gemini 330 depth cameras
summary: Stereo depth cameras with the depth chip inside, a wide 90 × 65° view and an IMU in every model; the Gemini 335 sees from 10 cm, the 335L and 336L reach 6 m, so they rival a RealSense for less money.
tags: [depth-vision]
keywords: [orbbec, gemini-335, gemini-335l, gemini-336, gemini-336l, gemini-2, astra, depth-camera, rgb-d, stereo, imu, orbbec-sdk]
kind: depth-camera
alternatives: [realsense-d400, stereolabs-zed, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-23
---

# Orbbec Gemini 330 depth cameras

The same idea as a RealSense D435i: two infrared cameras, a projector and a chip that works out the depth. The view is a little wider, the
nearest distance shorter and the price lower. [OpenAMRobot](../../robots/openamrobot.md) has a 336L at the front of its base;
[MOSS](../../robots/moss.md) and [OHHO OmniBot](../../robots/ohho-omnibot.md) use older Orbbec cameras.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | View (°) | Pixels | Rate (Hz) | Power (W) | Mass (g) | Size (mm) | Bus or plug | Price | Read |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 335 | 0.26-3 | 0.1 | 90 × 65 | 1280 × 800 | up to 30 | up to 3 | 97 | 90 × 25 × 30 | USB | [$264](https://store.orbbec.com/products/gemini-335), 2026-12-23 | [2026-12-23](https://www.orbbec.com/products/stereo-vision-camera/gemini-335/) |
| Gemini 336L | 0.25-6 | 0.17 | 90 × 65 | 1280 × 800 | up to 30 | up to 3 | 135 | 124 × 29 × 27.7 | USB | [$379](https://store.orbbec.com/products/gemini-336l), 2026-12-23 | [2026-12-23](https://www.orbbec.com/products/stereo-vision-camera/gemini-336l/) |
<!-- models:end -->

## Specs

| Figure | Gemini 335 | Gemini 336L |
|---|---|---|
| Colour view | 86 × 55° [1] | 94 × 68° [2] |
| Error | under 1.5 % at 2 m [1] | see its sheet |
| IMU, trigger input | yes [1] | yes [2] |
| Plug | USB 3 type C [1] | the same [2] |
| Body | dust-proof (IP5X) [1] | IP65 [2] |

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

- [RealSense D435i](realsense-d400.md): costs about half more than a Gemini 335; the most used one, with code for every robot.
- [Stereolabs ZED](stereolabs-zed.md), [Luxonis OAK-D](luxonis-oak-d.md).
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Orbbec: Gemini 335](https://www.orbbec.com/products/stereo-vision-camera/gemini-335/), accessed 2026-12-23
2. [Orbbec: Gemini 336L](https://www.orbbec.com/products/stereo-vision-camera/gemini-336l/), accessed 2026-12-23
