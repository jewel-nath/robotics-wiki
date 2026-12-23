---
type: part
name: RealSense D400 depth cameras
summary: USB stereo cameras with an infrared projector that measure depth on their own chip - the D435i for bases and heads (0.3 to 3 m), the D405 for the wrist (7 to 50 cm), the D455 for distance (0.6 to 6 m) - at $325 to $499; the most used depth camera in open robots.
tags: [depth-vision]
keywords: [realsense, intel, d435, d435i, d435if, d405, d455, d456, depth-camera, rgb-d, stereo, imu, librealsense, realsense-ros]
kind: depth-camera
maker: realsense
model: D400 series
specs: {range_m: "0.07-0.5 (D405), 0.3-3 (D435i), 0.6-6 (D455)", fov_deg: "87 x 58", depth_px: "1280 x 720", fps: 90, shutter: global, interface: "USB 3"}
interfaces: [usb]
cost: {usd: 399, qty: 1, as_of: 2026-12-23, source: "https://www.realsenseai.com/product-family/430-series/"}
where_to_buy:
  - {seller: RealSense, url: "https://www.realsenseai.com/product-family/430-series/", as_of: 2026-12-23}
datasheet: "https://www.realsenseai.com/product-family/430-series/"
alternatives: [orbbec-gemini-330, stereolabs-zed, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-23
---

# RealSense D400 depth cameras

Two infrared cameras and a dot projector, with the depth worked out inside the camera, so it needs no graphics card. About one in six robots
of this wiki uses one. RealSense used to be a part of Intel and is a company of its own now; old links to Intel's pages lead there.

## Which one

| Model | Best range | Nearest | Depth view | Colour | IMU | Price |
|---|---|---|---|---|---|---|
| **D405**, for a wrist | 7 to 50 cm | 7 cm | 87 × 58° | from the depth camera, so it fits exactly | no | $325 [1] |
| D435 | 0.3 to 3 m | 20 cm | 87 × 58° | rolling shutter | no | $375 [2] |
| **D435i**, the usual one | 0.3 to 3 m | 20 cm | 87 × 58° | rolling shutter | yes | $399 [2] |
| D435if | the same, better under lamps and sun | 20 cm | 87 × 58° | rolling shutter | yes | $425 [2] |
| **D455**, for distance | 0.6 to 6 m | not given | 87 × 58° | global shutter, same view as the depth | yes | $499 [3] |

All give up to 1280 × 720 depth pixels and up to 90 pictures a second. Error: under 2 % at 2 m for the D435 [2], 2 % at 50 cm for the D405 [1],
under 2 % at 4 m for the D455 [3].

## Using it

- **USB 3, and a good cable.** On USB 2 it falls back to small pictures. Two or three cameras on one hub fill it.
- **ROS 2:** `realsense2_camera` installs from apt on Humble and Jazzy [4] and publishes depth, colour and points. The code moved to
  [realsenseai/librealsense](https://github.com/realsenseai/librealsense).
- **On a Jetson** the IMU often needs the library built from source. Plan an evening.
- **A wrist wants the D405.** The D435i is blind under 20 cm, just where the fingers are.
- **For [Nav2](../../software/navigation/nav2.md)** put it at the front of the base, level or a little down, and add its points to the cost map. Many
  robots mount one and never do.

## Traps

- **Blank walls and dark cloth** give holes. The projector helps to about 3 m.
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
