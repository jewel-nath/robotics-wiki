---
type: part
name: USB cameras for robots
summary: "The small USB cameras of low-cost arms and mobile robots, from a bare 32 mm board for the wrist to a webcam: which one for which place, global or rolling shutter, and how to keep two or more of them apart and running at full speed."
tags: [computer-vision, lerobot, so-101, calibration, low-cost]
keywords: [usb-camera, webcam, uvc, wrist-camera, global-shutter, rolling-shutter, fisheye, mjpeg, yuyv, v4l2, udev, innomaker, u20cam, arducam, b0385, b0202, logitech, c920, c920s, c922, c922x, c930e, ov9281, ov9782, ov2710, ov9732, imx291]
kind: camera
alternatives: [raspberry-pi-camera, realsense-d400, orbbec-gemini-330, luxonis-oak-d]
evidence: researched
last_verified: 2026-12-24
---

# USB cameras for robots

A plain camera on a USB cable. It needs no driver, because all of these speak UVC, the common language of webcams. Learned policies want two
or three of them: one on each wrist and one that sees the whole table.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | View (°) | Pixels | Rate (Hz) | Power (W) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| U20CAM-720P | InnoMaker | — | 1280 × 720 | 30 | — | — | 32 × 32 | USB | [$13.99](https://www.inno-maker.com/product/u20cam-720p/), 2026-12-24 | [2026-12-24](https://github.com/INNO-MAKER/U20CAM-720P) | 102° wide, 120° from corner to corner. Focus by hand, rolling shutter. The maker shows it as a sale price |
| U20CAM-1080P | InnoMaker | — | 1920 × 1080 | 30 | — | — | 32 × 32 | USB | [$18.69](https://www.inno-maker.com/product/u20cam-1080p/), 2026-12-24 | [2026-12-24](https://github.com/INNO-MAKER/U20CAM-1080P-S1) | 106° wide, 130° from corner to corner, says its data sheet; the shop repeats the figures of the 720p one. The maker shows it as a sale price |
| U20CAM-9281M | InnoMaker | — | 1280 × 800 | up to 120 | 0.42 | — | 32 × 32 | USB | [$32.99](https://www.inno-maker.com/product/u20cam-9281m/), 2026-12-24 | [2026-12-24](https://www.inno-maker.com/product/u20cam-9281m/) | 148° wide. Without an infrared filter. The maker shows it as a sale price |
| OV9281 1MP USB Camera (A) | Waveshare | — | 1280 × 720 | up to 120 | — | 5 | 25 × 25 | USB | [$26.99](https://www.waveshare.com/ov9281-1mp-usb-camera-a.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/ov9281-1mp-usb-camera-a.htm) | Waveshare gives 120° and not in which direction. Fixed focus, no infrared filter |
| B0385 | Arducam | — | 1280 × 800 | up to 100 | — | 5 | 38 × 38 | USB | — | [2026-12-24](https://core-electronics.com.au/attachments/localcontent/B0385_OV9782_Global_Shutter_UVC_Camera_Datasheet_19190316e78.pdf) | 70° wide. Shops write 120 pictures a second, Arducam's data sheet 100. Its shop could not be opened on 2026-12-24 |
| B0202 | Arducam | — | 1920 × 1080 | 30 | — | 5 | — | USB | — | [2026-12-24](https://core-electronics.com.au/attachments/localcontent/B0202_IMX291_160_UVC_Camera_Datasheet_25782df9e7b.pdf) | Fixed focus, one microphone. Its shop could not be opened on 2026-12-24 |
| C920 | Logitech | 70.42 × 43.3 | 1920 × 1080 | 30 | — | — | — | USB | — | [2026-12-24](https://support.logi.com/hc/en-us/articles/360023307294-C920-Technical-Specifications) | Not found in Logitech's own US shop on 2026-12-24, which sells the C920s |
| C920s | Logitech | — | 1920 × 1080 | 30 | — | — | — | USB | [$54.99](https://www.logitech.com/en-us/shop/p/c920s-pro-hd-webcam), 2026-12-24 | [2026-12-24](https://www.logitech.com/en-us/shop/p/c920s-pro-hd-webcam) | 78° from corner to corner. The maker shows a higher price struck out beside this one |
| C922 Pro Stream | Logitech | — | 1920 × 1080 | up to 60 | — | — | — | USB | [$119.99](https://www.logitech.com/en-us/shop/p/c922-pro-stream-webcam), 2026-12-24 | [2026-12-24](https://www.logitech.com/en-us/shop/p/c922-pro-stream-webcam) | 60 at 720p, 30 at 1080p. 78° from corner to corner. The lists of the ALOHA robots write C922x |
<!-- models:end -->

## Which one

| Place or job | Take | Why |
|---|---|---|
| Wrist of an SO-101 or an arm like it | a 32 x 32 mm board with a wide lens, such as InnoMaker's U20CAM | the printed holders of the SO-101 are made for that size and for four M2 screws [1][2] |
| Over the table, or a first test | a webcam with a clip and autofocus | it stands by itself and needs no printing |
| A base or an arm that moves fast | a global shutter: Arducam B0385 in colour | the whole picture is taken at one moment. [Pixel](../../robots/cmu-pixel.md) has three of them |
| Markers, fast motion, a flash or a trigger | InnoMaker U20CAM-9281M or Waveshare OV9281 | up to 120 pictures a second, black and white only [3][4] |
| A head that must see everything | a lens of 160°, such as Arducam B0202 | [ToddlerBot](../../robots/toddlerbot.md) lists two with that sensor and angle [5] |

- **Rolling shutter** reads the picture line by line, so a quick turn bends straight things. It is good enough for slow arms: the SO-101's own
  camera guides use such boards [1].
- **You need a distance?** Then take a [depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).
- **640 x 480 at 30 pictures a second is enough** for most learned tasks, says LeRobot. Even light and a camera that never moves matter more [6].

## Using it

- **See what the camera can do:** `v4l2-ctl --list-formats-ext`. The commands and a ROS 2 setup are in
  [perception-camera](../../../skills/perception-camera/SKILL.md).
- **Ask for MJPEG.** Without it a USB 2 camera becomes slow: the U20CAM-720P gives 30 pictures a second at 720p in MJPEG and 10 in YUYV [7].
  In [LeRobot](../../robot-learning/frameworks/lerobot.md) the setting is `fourcc: "MJPG"` [8].
- **Spread them over the computer's own sockets.** ALOHA's authors allow two cameras on one hub, and no hub at all for the arms [9].
- **Count on a tenth of a second.** From the thing to the screen a Logitech C930e took 112 ms and a PlayStation Eye 78 ms (middle values, straight over USB with OpenCV at 30 pictures a second, the screen included) [12]. The camera and USB are the
  largest part of it, also when the picture then goes through the internet [13].
- **Calibrate the lens** when a program computes places from pictures: the wrist camera of one SO-101 bent straight lines by up to 50 pixels in the corners, and 21 views of a ChArUco board brought the error to 0.24 pixels on new views [14].
- **Set the focus at the distance of the grasp,** then lock the lens ring and look again: tightening it moves the focus [10].
- **Lock exposure and white balance** where you can, so that recorded pictures stay alike. If you leave them on automatic, leave them so for recording and running: with eleven times less light four policies on an SO-101 then did as well as before
  (20 of 40 tries against 19 of 40, too few to show a small difference) [15].

## Traps

- **Left and right change places after a restart.** Numbers such as `/dev/video0` are given anew. Use the names in `/dev/v4l/by-id/`, or a udev rule.
- **Two equal cameras may have the same serial number,** and then only one gets a name in `by-id`. The two wrist cameras of
  [Haller](../../robots/haller.md) both say `SN0001`, so its maker names them by their USB socket and labels the cables [10]. For the
  U20CAM-9281M InnoMaker gives a Windows program that writes a number of your own [3].
- **A smaller picture can show less.** On a sensor of 1920 x 1080 every 4:3 size was a cut-out: 640 x 480 kept 75 % of the width, measured on
  Haller's OV2710 [10]. Record in the shape of the sensor, and calibrate in the size that you record.
- **Each camera has two video devices.** The first gives pictures, the second only data about them [10].
- **The angle in the advert is often from corner to corner.** 120° there is 102° across the picture for the U20CAM-720P [7].
- **Without an infrared filter** colours and brightness change in the sun and under old lamps. That is so for both black and white cameras here [3][4].
- **False goods.** The makers of [TidyBot++](../../robots/tidybot.md) bought many Logitech C930e on Amazon and now and then got a fake [11].
- **On Windows** the usual OpenCV call cannot set the exposure of the U20CAM-9281M. Open it with `cv2.CAP_DSHOW` [3].

## Alternatives

- [Raspberry Pi cameras](raspberry-pi-camera.md): lighter, and they leave the USB sockets free, but the flat cable is short.
- [GMSL2 cameras](gmsl-camera.md): for a camera metres away from a Jetson, on a locking cable, or for four and more that must see the same moment.
- [RealSense D405](realsense-d400.md): for a wrist, with depth and a global shutter, at many times the price.
- [Smart cameras](smart-camera.md): they run a network themselves, for a robot without a strong computer. With depth: [Luxonis OAK-D](luxonis-oak-d.md).

## Sources

1. [SO-ARM100: wrist camera for a 32 x 32 mm module](https://github.com/TheRobotStudio/SO-ARM100/blob/main/Optional/Wrist_Cam_Mount_32x32_UVC_Module/README.md), accessed 2026-12-24
2. [Haller hardware inventory: what the SO-101's camera holder asks for](https://github.com/oscardvs/haller_ws/blob/main/docs/hardware_inventory.md), accessed 2026-12-24
3. [InnoMaker: U20CAM-9281M, data and tools](https://github.com/INNO-MAKER/U20CAM-9281M), accessed 2026-12-24
4. [Waveshare: OV9281 1MP USB Camera (A)](https://www.waveshare.com/ov9281-1mp-usb-camera-a.htm), accessed 2026-12-24
5. [ToddlerBot BOM (Release) spreadsheet](https://docs.google.com/spreadsheets/d/e/2PACX-1vQmoxJnTnUaQ_-WAAjnchBhaX5HZ4ElUV5pXksEV6GEbeEjiie1E_BdN9XCMt6FtfBaopXoaeSOeMDg/pubhtml), accessed 2026-12-24
6. [LeRobot docs: cameras](https://github.com/huggingface/lerobot/blob/main/docs/source/cameras.mdx), accessed 2026-12-24
7. [InnoMaker: U20CAM-720P, data](https://github.com/INNO-MAKER/U20CAM-720P), accessed 2026-12-24
8. [LeRobot source: settings of an OpenCV camera](https://github.com/huggingface/lerobot/blob/main/src/lerobot/cameras/opencv/configuration_opencv.py), accessed 2026-12-24
9. [ALOHA README: USB ports, hubs and names](https://github.com/tonyzhaozh/aloha), accessed 2026-12-24
10. [Haller docs: gripper cameras, with measurements](https://github.com/oscardvs/haller_ws/blob/main/docs/setup/gripper-cameras.md), accessed 2026-12-24
11. [TidyBot++ bill of materials](https://tidybot2.github.io/docs/bom/), accessed 2026-12-24
12. [LigerBots: Measuring Camera Display Latency, table 1](https://ligerbots.org/docs/whitepapers/LigerBots_Camera_Latency_Whitepaper.pdf), accessed 2026-12-27
13. [Open Robotics Discourse: where does latency in WebRTC video streaming come from](https://discourse.openrobotics.org/t/where-does-latency-in-webrtc-video-streaming-come-from-an-analysis/54566), accessed 2026-12-27
14. [Hu: so101-calib, camera intrinsics S3](https://github.com/hujunhan/so101-calib), accessed 2026-12-27
15. [Cowling: camera equalisation of an 11.5x drop in illuminance](https://arxiv.org/abs/2611.13810), abstract, accessed 2026-12-27
