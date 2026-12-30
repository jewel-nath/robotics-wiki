---
type: part
name: Stereolabs ZED cameras
summary: Passive stereo cameras whose depth is worked out by a neural network on an NVIDIA computer; the ZED Mini has eye spacing and sees from 10 cm, the dearer ZED 2i reaches 12 m and stands rain, and both track their own movement.
tags: [depth-vision, sensor-fusion, jetson]
keywords: [stereolabs, zed-mini, zed-2i, zed-r, zed-r-max, zed-link, zed-x, zed-x-mini, zed-x-nano, stereo-camera, depth-camera, visual-odometry, gmsl2, teleoperation, vr, nvidia]
kind: depth-camera
alternatives: [realsense-d400, orbbec-gemini-330, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-29
---

# Stereolabs ZED cameras

Two good colour cameras and no projector. The depth, the camera's own path, people and objects are all worked out by Stereolabs' software on
an NVIDIA graphics chip. That makes them strong outdoors, far away and for remote control in a headset, and useless on a Raspberry Pi.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | View (°) | Pixels | Rate (Hz) | Eyes apart (mm) | Power (W) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZED Mini | 0.1-9 | — | — | — | — | 63 | — | — | USB | [$399](https://www.stereolabs.com/store/products/zed-mini), 2026-12-23 | [2026-12-23](https://docs.stereolabs.com/docs/development/zed-sdk/modules/depth-sensing/depth-settings) | — |
| ZED 2i | 0.3-12 | — | — | — | — | 120 | — | — | USB | [$499](https://www.stereolabs.com/products/zed-2), 2026-12-23 | [2026-12-23](https://docs.stereolabs.com/docs/development/zed-sdk/modules/depth-sensing/depth-settings) | Range with the wide lens |
| ZED X Nano | — | — | — | — | — | 18 | — | — | GMSL2 | [$399](https://www.stereolabs.com/products/zed-x), 2026-12-23 | [2026-12-23](https://www.stereolabs.com/products/zed-x) | — |
| ZED X Mini | — | — | — | — | — | 50 | — | — | GMSL2 | [$549](https://www.stereolabs.com/products/zed-x), 2026-12-23 | [2026-12-23](https://www.stereolabs.com/products/zed-x) | — |
| ZED X | — | — | — | — | — | 120 | — | — | GMSL2 | [$599](https://www.stereolabs.com/products/zed-x), 2026-12-23 | [2026-12-23](https://www.stereolabs.com/products/zed-x) | — |
| ZED R GS, wide lens | — | — | — | 1920 × 1200 | up to 120 | 120 | — | — | GMSL2 | [$699](https://www.stereolabs.com/store/products/zed-r-gs-stereo-camera), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-r-gs-stereo-camera) | Global shutter, IP69K. Depth to 20 m at most, says the maker, and no best range. 60 pictures a second at the full size, 120 at 600 lines. Needs ZED SDK 5.7, not out on 2026-12-29 |
| ZED R HDR, wide lens | 0.7-12 | 0.2 | — | 1920 × 1536 | 30 | 119 | 1.74 | 733 | GMSL2 | [$749](https://www.stereolabs.com/store/products/zed-r-hdr-stereo-camera), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-r-hdr-stereo-camera) | Rolling shutter, HDR of 120 dB, IP69K, -40 to 85 °C. 12 m is the best range, 20 m the limit. Mass with hood and mount. Needs ZED SDK 5.7, not out on 2026-12-29 |
| ZED R Max HDR, wide lens | 1-16 | 0.3 | 107 × 83 | 1920 × 1536 | 30 | 170 | 1.74 | 853 | GMSL2 | [$799](https://www.stereolabs.com/store/products/zed-r-max-hdr-stereo-camera), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-r-max-hdr-stereo-camera) | Rolling shutter, HDR of 120 dB, IP69K, -40 to 85 °C. 16 m is the best range, 28 m the limit. Mass with hood and mount. Needs ZED SDK 5.7, not out on 2026-12-29 |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| ZED Mini | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/8c51055e7ff2fb9e92a16b059c3fa70dbf21d297.step/ZED%20Mini.step) |
| ZED 2i | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/b913901ae1b0d61eb3dc496ea40eb2b65ef30cf6.step/ZED%202i.step) |
| ZED X Nano | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/e991fff0d67eea10454dac95070f1254f5e170da.step/ZED%20X%20Nano.step), with its field of view drawn as a solid |
| ZED X Mini | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/c8753dd6b1aa516ce1c4f2b865a56cd478054515.step/ZED%20X%20Mini%20-%20Wide%20lens.step), with its field of view drawn as a solid |
| ZED X | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/37faa5bd205a3cc1798791c4e4f63f5a7c3a0537.step/ZED%20X%20-%20Wide%20lens.step), with its field of view drawn as a solid |
| ZED R GS, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/ae8489b6a35e481bfab40016ec87f72652c12daa.step/ZED%20R%20GS%20-%20Wide%20lens.step) |
| ZED R HDR, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/11d330eb87b7ec948bdb9179f121f6b9e0d1aa8e.step/ZED%20R%20HDR%20-%20Wide%20lens.step) |
| ZED R Max HDR, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/8a36b2739a5a1dba31b10260e8dfcb56ed6b59b7.step/ZED%20R%20Max%20HDR%20-%20Wide%20lens.step) |
<!-- models:end -->

## Which one

| Model | For | Shutter, plug |
|---|---|---|
| **ZED Mini** | a headset: its eyes are 63 mm apart, as ours are | rolling, USB |
| **ZED 2i** | far away and outdoors; the range is with the wide lens [1] | rolling, USB; IP66 [2] |
| ZED X Nano | hands | global, GMSL2 [3] |
| ZED X Mini | arms | global, GMSL2 [3] |
| ZED X | driving robots | global, GMSL2; IP67 [3] |
| ZED R GS | outdoor machines that shake, washed with a pressure cleaner | global, GMSL2; IP69K [5] |
| ZED R HDR, R Max HDR | the same in hard light; the Max sees farthest | rolling, GMSL2; IP69K [5] |

The X and R models need a capture card or a carrier board with GMSL2, which costs extra, and run up to 15 m of cable without trouble [3]. **Look at the JetPack first:** Stereolabs' driver runs on 6.1 to 6.2.3, on 7.2.1 and 7.2.2, and not on 7.2.0 [6]. The ZED R cameras also need ZED SDK 5.7, which was not out on 2026-12-29 [6].
Boards, boxes and the cameras with one eye (ZED X One, ZED R One) are on the page of [GMSL2 cameras](gmsl-camera.md#what-runs-where).

## Using it

- **Computer:** a PC with an NVIDIA GTX 16 or RTX card, or a Jetson Orin or Thor, with at least 4 GB of memory [4].
- **For teleoperation** take the Mini. Its eyes are as far apart as yours, so a headset shows a natural picture:
  [MABEL's](../../robots/mabel.md) head has a stereo camera for that.
- **Own movement:** the camera reports its path from pictures and IMU. It makes a good reference when you test a base's odometry.
- **ROS 2:** Stereolabs' `zed-ros2-wrapper` publishes depth, points and odometry.

## Traps

- **No NVIDIA chip, no depth.** A Pi 5 or an Intel mini PC sees only two pictures.
- **It shares the graphics chip with your policy.** On an 8 GB Orin Nano a depth network and a learned policy fight for memory. Work out both
  before you buy. With one camera at 30 pictures a second the mode NEURAL takes 88 % of the graphics chip of an Orin Nano 8 GB, 70 % of an Orin NX 8 GB, 59 % of an Orin NX 16 GB and 26 % of an AGX Orin; NEURAL_LIGHT 36, 28, 23 and 11 %. An Orin Nano 4 GB reaches only 12 pictures a second in NEURAL. That is the maker's own table for SDK 5.0.1; 5.6 is quicker [7].
- **White walls and dark rooms.** Without a projector it has nothing to match there. A RealSense or a Gemini does better indoors.
- **USB 2 gives VGA at most** [4].

## Alternatives

- [RealSense D400](realsense-d400.md) and [Orbbec Gemini 330](orbbec-gemini-330.md): depth on the camera, for any computer.
- [Luxonis OAK-D](luxonis-oak-d.md): passive or active stereo with its own chip.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Stereolabs docs: depth range by camera](https://docs.stereolabs.com/docs/development/zed-sdk/modules/depth-sensing/depth-settings), accessed 2026-12-23
2. [Stereolabs: ZED 2i](https://www.stereolabs.com/products/zed-2), accessed 2026-12-23
3. [Stereolabs: ZED X family](https://www.stereolabs.com/products/zed-x), accessed 2026-12-23
4. [Stereolabs docs: recommended computers for the ZED SDK](https://docs.stereolabs.com/docs/development/zed-sdk/specifications), accessed 2026-12-23
5. [Stereolabs: ZED R series](https://www.stereolabs.com/products/zed-r), accessed 2026-12-29
6. [Stereolabs docs: supported platforms](https://docs.stereolabs.com/docs/development/zed-sdk/supported-platforms), accessed 2026-12-29
7. [Stereolabs docs: depth modes, speed on each Jetson](https://docs.stereolabs.com/docs/development/zed-sdk/modules/depth-sensing/depth-modes), accessed 2026-12-29
