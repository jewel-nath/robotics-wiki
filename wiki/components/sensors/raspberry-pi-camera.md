---
type: part
name: Raspberry Pi cameras
summary: "The cameras for a Raspberry Pi's flat camera cable: the Camera Module 3 and its wide version for most robots, the Global Shutter Camera for fast motion, the High Quality Camera for lenses of your own and the AI Camera, with the cable, the software and the sensor change of November 2026."
tags: [computer-vision, raspberry-pi, ros2, jetson, edge-ai]
keywords: [raspberry-pi-camera, pi-camera, picamera2, libcamera, rpicam, camera-module-3, camera-module-2, camera-module-v2, global-shutter-camera, hq-camera, ai-camera, imx708, imx219, imx355, imx477, imx296, imx500, imx219-160, csi, mipi, camera_ros, ov9281, sen0634, dfrobot]
kind: [camera, smart-camera]
alternatives: [usb-camera, smart-camera, luxonis-oak-d, realsense-d400]
evidence: researched
last_verified: 2026-12-24
---

# Raspberry Pi cameras

Light boards of 25 x 24 mm or a little more, on a flat cable straight into the computer. They suit a robot whose camera sits near its
[Raspberry Pi](../computers/raspberry-pi.md), and leave the USB sockets to arms and lidar.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Camera**

| Model | Maker | View (°) | Pixels | Rate (Hz) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| Camera Module 3 | Raspberry Pi | 66 × 41 | 4608 × 2592 | up to 120 | 4 | 25 × 24 × 11.5 | CSI | [$29.25](https://www.pishop.us/product/raspberry-pi-camera-module-3/), 2026-12-24 | [2026-12-24](https://www.raspberrypi.com/documentation/accessories/camera.html) | 120 pictures a second at 1536 x 864, 56 at 2304 x 1296. Rolling shutter |
| Camera Module 3 Wide | Raspberry Pi | 102 × 67 | 4608 × 2592 | up to 120 | 4 | 25 × 24 × 12.4 | CSI | [$38.50](https://www.pishop.us/product/raspberry-pi-camera-module-3-wide/), 2026-12-24 | [2026-12-24](https://www.raspberrypi.com/documentation/accessories/camera.html) | 120 pictures a second at 1536 x 864, 56 at 2304 x 1296. Rolling shutter |
| Camera Module 2 | Raspberry Pi | 62.2 × 48.8 | 3280 × 2464 | up to 206 | 3 | 25 × 24 × 9 | CSI | [$16.50](https://www.pishop.us/product/raspberry-pi-camera-module-v2/), 2026-12-24 | [2026-12-24](https://www.raspberrypi.com/documentation/accessories/camera.html) | 206 pictures a second at 640 x 480, 47 at 1080p. Another sensor inside since November 2026. Out of stock at this shop on 2026-12-24 |
| Global Shutter Camera | Raspberry Pi | — | 1456 × 1088 | 60 | 34 | 38 × 38 × 19.8 | CSI | [$55](https://www.pishop.us/product/raspberry-pi-global-shutter-camera/), 2026-12-24 | [2026-12-24](https://www.raspberrypi.com/documentation/accessories/camera.html) | Takes C and CS lenses. Mass and size without a lens. Out of stock at this shop on 2026-12-24 |
| High Quality Camera, CS mount | Raspberry Pi | — | 4056 × 3040 | up to 120 | 30.4 | 38 × 38 × 18.4 | CSI | [$55](https://www.pishop.us/product/raspberry-pi-hq-camera-cs/), 2026-12-24 | [2026-12-24](https://www.raspberrypi.com/documentation/accessories/camera.html) | 120 pictures a second at 1332 x 990, 50 at 2028 x 1080. Without a lens; sold with an M12 mount too. Out of stock at this shop on 2026-12-24 |
| IMX219-160 Camera | Waveshare | — | 3280 × 2464 | — | — | 25 × 24 | CSI | [$13.99](https://www.waveshare.com/imx219-160-camera.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/imx219-160-camera.htm) | 160° from corner to corner. The price is the lowest of its versions. A Raspberry Pi 5 and a Jetson Orin Nano need another cable |
| OV9281 global shutter camera (SEN0634) | DFRobot | 79 | 1280 × 800 | — | — | 38 × 38 | CSI | [$25.90](https://www.dfrobot.com/product-2892.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2892.html) | For the Pi 4B and 5, both cables are in the bag. Fixed focus. It has a filter against infrared light, so an infrared lamp does not help it. The maker names no rate |

**Smart camera**

| Model | Maker | View (°) | Pixels | Rate (Hz) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| AI Camera | Raspberry Pi | 66.3 × 52.3 | 4056 × 3040 | up to 30 | 6 | 25 × 24 × 11.9 | CSI | [$74.95](https://www.pishop.us/product/raspberry-pi-ai-camera/), 2026-12-24 | [2026-12-24](https://datasheets.raspberrypi.com/camera/ai-camera-product-brief.pdf) | 30 pictures a second at 2028 x 1520, 10 at the full size. The focus is set by hand. Needs a Raspberry Pi, which loads the network into it |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| Camera Module 3 | [STEP](https://datasheets.raspberrypi.com/camera/camera-module-3-step.zip), in it `Camera_module_3_std_model_simple.stp` | 23.86 × 25 × 0.67 | 4 × Ø2.2, 12.5 × 21 apart, the first at (9.36, 2) | 6.96 above, 2.63 below | Leave more room: from lens to plug the file has 10.3 mm, the maker's drawing 11.3 mm. The file draws the board 0.67 mm thick, the drawing says 1.12 mm |
| Camera Module 3 Wide | [STEP](https://datasheets.raspberrypi.com/camera/camera-module-3-step.zip), in it `Camera_module_3_wide_model_simple.stp` | 23.86 × 25 × 0.67 | 4 × Ø2.2, 12.5 × 21 apart, the first at (9.36, 2) | 8.11 above, 2.63 below | Leave more room: from lens to plug the file has 11.4 mm, the maker's drawing 12 mm. The file draws the board 0.67 mm thick, the drawing says 1.12 mm |
| Camera Module 2 | [Drawing](https://datasheets.raspberrypi.com/camera/camera-module-2-mechanical-drawing.pdf) | 23.86 × 25 | 4 × Ø2.2, 12.5 × 21 apart, the first at (2, 2) | — | From the maker's drawing. The plug for the ribbon cable lies along the right edge |
| Global Shutter Camera | [Drawing](https://datasheets.raspberrypi.com/gs-camera/gs-camera-mechanical-drawing.pdf) | 38 × 38 × 1.4 | 4 × Ø2.5, 30 × 30 apart, the first at (4, 4) | 17.35 above, 6.49 below | From the maker's drawing. Without a lens. Below is its back cover, 39.5 mm square, with two holes of 2.5 mm. The block for the tripod stands about 11 mm out at the lower edge, the clamp of the lens ring about 2.5 mm at the upper one |
| High Quality Camera, CS mount | [Drawing](https://datasheets.raspberrypi.com/hq-camera/hq-camera-cs-mechanical-drawing.pdf) | 38 × 38 × 1.4 | 4 × Ø2.5, 30 × 30 apart, the first at (4, 4) | 17.35 above, 2.75 below | From the maker's drawing. The CS version without a lens. The block for the tripod stands about 11 mm out at the lower edge, the clamp of the lens ring about 2.5 mm at the upper one |
<!-- models:end -->

## Which one

| You want | Take | Why |
|---|---|---|
| A camera for most robots | **Camera Module 3 Wide** | 102° across, autofocus from 5 cm [1][2]. It is the eye of [Reachy Mini](../../robots/reachy-mini.md) |
| Things farther away, less bent edges | Camera Module 3 | 66° across, autofocus from 10 cm [1][2] |
| Fast motion, markers from a moving base | Global Shutter Camera with a lens | the whole picture at one moment, 60 a second [1] |
| Markers and mapping from a moving base, where grey is enough | OV9281, SEN0634 | the whole picture at one moment too, with its lens, for half the price. 1280 x 800, black and white [11] |
| A lens of your own: zoom, long distance, macro | High Quality Camera | large sensor, C, CS or M12 mount [1] |
| Finding objects without loading the computer | AI Camera | the network runs in the sensor. It has 8 MB for program, network and work [3] |
| The camera that old instructions name | Camera Module 2 | but look at its sensor first, see below |

All but the Global Shutter Camera and the OV9281 have a rolling shutter. The wide Module 3 also comes without an infrared filter, for the dark [2].

## Using it

- **The plug.** Boards up to the Raspberry Pi 4 have a 15-pin socket. The Raspberry Pi 5, the Zero boards and the carriers of the Compute
  Modules have a smaller one with 22 pins [1]. Buy the cable that goes from one to the other. A Jetson Orin Nano needs one too [4].
- **Shut the computer down and unplug it** before you touch the cable [2].
- **On Raspberry Pi OS** it works at once: `rpicam-hello --list-cameras` names what is connected [5], and Picamera2 is the library for Python.
- **ROS 2:** [camera_ros](../../../skills/perception-camera/references/drivers.md) publishes the pictures. On Ubuntu the packaged libcamera does
  not know every module: the Module 3 needs Raspberry Pi's own version, built from source [6].
- **LeRobot** finds cameras through OpenCV, that is USB ones, RealSense and cameras over the network [7]. For it a
  [USB camera](usb-camera.md) is less work.
- **The AI Camera** needs the package `imx500-all`, and loads its network at the start [8]. YOLO11n at 640 x 640 takes it 59 ms, about 17 pictures a second. For a network of your own the exporter
  of Ultralytics takes only YOLO11 and YOLOv8 in the nano size, and for classifying also in the small one [10]. Not sure that you need it? [Choose a camera that thinks](../../guides/choose-a-camera-that-thinks.md).

## Traps

- **The Camera Module 2 changed inside.** Those made since November 2026 have a Sony IMX355 in place of the IMX219, with the same number of
  pixels. The name is printed on the board. If it is not found, update the system fully [5]. A Jetson or an old image that has a driver only
  for the IMX219 will not know it (our conclusion, nobody tested it here).
- **640 x 480 on the Module 2 looks like a zoom of 2.5 times,** because the driver picks a cut-out of the sensor. Choose a sensor mode that
  shows the full picture [6].
- **"120°" is from corner to corner.** Across the picture the wide Module 3 sees 102° [2].
- **The flat cable** comes 200 mm long, 150 mm with the Global Shutter Camera [2][9]. The maker warns not to fold or strain
  it [2], so a camera on a moving wrist is better on USB.

## Alternatives

- [USB cameras](usb-camera.md): longer cable, any computer, and what LeRobot expects.
- [GMSL2 cameras](gmsl-camera.md): metres of cable on a Raspberry Pi 5 too, with a board of Waveshare.
- [Luxonis OAK-D](luxonis-oak-d.md): depth, and a network in the camera.
- [Smart cameras](smart-camera.md): they need no Raspberry Pi, and send their answer to an Arduino too.
- [AI HAT+](../computers/raspberry-pi.md): a chip on the Raspberry Pi 5 that runs networks for any camera.

## Sources

1. [Raspberry Pi documentation: camera hardware](https://www.raspberrypi.com/documentation/accessories/camera.html), accessed 2026-12-24
2. [Raspberry Pi Camera Module 3 product brief](https://datasheets.raspberrypi.com/camera/camera-module-3-product-brief.pdf), accessed 2026-12-24
3. [Raspberry Pi AI Camera product brief](https://datasheets.raspberrypi.com/camera/ai-camera-product-brief.pdf), accessed 2026-12-24
4. [Waveshare: IMX219 cameras and the cables they need](https://www.waveshare.com/imx219-160-camera.htm), accessed 2026-12-24
5. [Raspberry Pi documentation: Camera Module 2, sensor change](https://www.raspberrypi.com/documentation/accessories/camera-module-2.html), accessed 2026-12-24
6. [camera_ros README](https://github.com/christianrauch/camera_ros), accessed 2026-12-24
7. [LeRobot docs: cameras](https://github.com/huggingface/lerobot/blob/main/docs/source/cameras.mdx), accessed 2026-12-24
8. [Raspberry Pi documentation: AI Camera](https://www.raspberrypi.com/documentation/accessories/ai-camera.html), accessed 2026-12-24
9. [Raspberry Pi Global Shutter Camera product brief](https://datasheets.raspberrypi.com/gs-camera/gs-camera-product-brief.pdf), accessed 2026-12-24
10. [Ultralytics docs: YOLO on the IMX500 of the AI Camera, with measurements](https://docs.ultralytics.com/integrations/sony-imx500/), accessed 2026-12-29
11. [DFRobot: OV9281 global shutter camera](https://www.dfrobot.com/product-2892.html), accessed 2026-12-29
