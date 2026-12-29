---
type: part
name: Orbbec Gemini 330 depth cameras
summary: Stereo depth cameras with the depth chip inside, a wide 90 × 65° view and an IMU in every model; the Gemini 335 sees from 10 cm, the 335L and 336L reach 6 m, so they rival a RealSense for less money.
tags: [depth-vision]
keywords: [orbbec, gemini-335, gemini-335l, gemini-335lg, gemini-338lg, gemini-305, gemini-305g, gemini-345lg, gmsl2, fakra, gemini-336, gemini-336l, gemini-2, astra, depth-camera, rgb-d, stereo, imu, orbbec-sdk]
kind: depth-camera
alternatives: [realsense-d400, stereolabs-zed, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-29
---

# Orbbec Gemini 330 depth cameras

The same idea as a RealSense D435i: two infrared cameras, a projector and a chip that works out the depth. The view is a little wider, the
nearest distance shorter and the price lower. [OpenAMRobot](../../robots/openamrobot.md) has a 336L at the front of its base;
[MOSS](../../robots/moss.md) and [OHHO OmniBot](../../robots/ohho-omnibot.md) use older Orbbec cameras.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | View (°) | Pixels | Rate (Hz) | Axes | Eyes apart (mm) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 335 | 0.26-3 | 0.1 | 90 × 65 | 1280 × 800 | up to 30 | — | — | up to 3 | — | 97 | 90 × 25 × 30 | USB | [$264](https://store.orbbec.com/products/gemini-335), 2026-12-23 | [2026-12-23](https://www.orbbec.com/products/stereo-vision-camera/gemini-335/) | — |
| Gemini 336L | 0.25-6 | 0.17 | 90 × 65 | 1280 × 800 | up to 30 | — | — | up to 3 | — | 135 | 124 × 29 × 27.7 | USB | [$379](https://store.orbbec.com/products/gemini-336l), 2026-12-23 | [2026-12-23](https://www.orbbec.com/products/stereo-vision-camera/gemini-336l/) | — |
| Gemini 335Lg | 0.25-6 | 0.17 | 90 × 65 | 1280 × 800 | up to 60 | — | 95 | 3.8 | — | 164 | 124 × 29 × 36 | GMSL2, USB | [$429](https://store.orbbec.com/products/gemini-335lg), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/orbbec_gemini_335lg/), a seller's figures | 60 pictures a second at 848 x 480, 30 at the full size. IP65 with a cable that is IP65 too. Power on GMSL2, at most 7.5 W. A switch under its metal lid chooses GMSL2 or USB. With a cable |
| Gemini 305g | 0.07-0.5 | 0.04 | 88 × 65 | 1280 × 800 | up to 60 | — | 18 | 2.6 | 12 | 116 | 42 × 42 × 40 | GMSL2, USB C | [$279](https://store.orbbec.com/products/gemini-305g), 2026-12-29 | [2026-12-29](https://www.orbbec.com/products/stereo-vision-camera/gemini-305g/) | Depth 60 times a second at 848 x 480, 30 at the full size. IP65 only with the GMSL2 plug connected. With a cable. GMSL2 needs driver 1.2.12 or newer. The Gemini 305 for USB weighs 68 g and costs less |
| Gemini 345Lg | 0.3-6 | 0.19 | 104 × 87 | 1280 × 960 | 30 | 6 | 88 | 3.6 | 12 | — | — | GMSL2, USB C | [$519](https://store.orbbec.com/products/gemini-345lg), 2026-12-29 | [2026-12-29](https://store.orbbec.com/products/gemini-345lg) | IP67, -20 to 65 °C. Its GMSL2 plug has code C, that of the 335Lg code Z. GMSL2 needs driver 1.2.10 or newer. View and nearest distance are those of the wide setting; it works to 10 m. With a cable of 1 m |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Gemini 335 | [STEP](https://orbbec-debian-repos-aws.s3.amazonaws.com/product/Gemini2%26Gemini335_CAD_Files_V2.0.zip), for the Gemini 2 too, with its field of view drawn as a solid |
| Gemini 336L | [STEP](https://orbbec-debian-repos-aws.s3.amazonaws.com/product/Gemini_336L_CAD_Files.zip), with its field of view drawn as a solid |
| Gemini 335Lg | [STEP](https://orbbec-debian-repos-aws.s3.amazonaws.com/product/Gemini_335Lg_CAD_files.zip), with its field of view drawn as a solid |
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

**On GMSL2,** the long cable that locks, for a Jetson with the right board. The three have a USB plug too, so you can try them on a PC first:

| Model | For | Protection |
|---|---|---|
| 335Lg | a driving robot; the 335L with another plug | IP65 [3] |
| 305g | a wrist; the Gemini 305 with another plug, but 116 instead of 68 g | IP65 [4] |
| 345Lg | outdoors in rain, with the widest view | IP67 [5] |

Orbbec tells you to look at its [list of computers](gmsl-camera.md#what-runs-where) before you buy. The 335Lg leaves the GMSL2 board alone until a small switch under its metal lid stands on M [3].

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
3. [Seeed wiki: Orbbec Gemini 335Lg, with its data](https://wiki.seeedstudio.com/orbbec_gemini_335lg/), accessed 2026-12-29
4. [Orbbec: Gemini 305 and 305g](https://www.orbbec.com/products/stereo-vision-camera/gemini-305g/), accessed 2026-12-29
5. [Orbbec store: Gemini 345Lg](https://store.orbbec.com/products/gemini-345lg), accessed 2026-12-29
