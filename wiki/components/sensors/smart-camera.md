---
type: part
name: Smart cameras
summary: "Cameras with a processor of their own that run a neural network and send out a result, not only a picture: HUSKYLENS, Grove Vision AI, reCamera, MaixCAM, OpenMV, Limelight and OAK-1, how many pictures a second each really makes, how a network of your own gets onto it, and how its answer reaches the robot."
tags: [computer-vision, edge-ai, ros2, esp32, arduino]
keywords: [smart-camera, ai-camera, vision-sensor, huskylens, huskylens-2, recamera, recamera-pro, recamera-gimbal, grove-vision-ai-v2, yahboom, aimotion, sensecraft, himax, wiseeye2, hx6538, ethos-u55, openmv, openmv-n6, openmv-ae3, stm32n6, maixcam, maixcam-pro, maixcam2, maixpy, maixhub, sipeed, sg2002, k210, k230, rv1126b, wondermv, wondercam, wondermk, canmv, limelight, oak-1, oak-4, depthai, rvc2, rvc4, imx500, npu, object-detection, apriltag, line-following, face-recognition, custom-model, cvimodel, rknn, kmodel, tflite, poe-camera, modbus]
kind: smart-camera
alternatives: [raspberry-pi-camera, esp32-camera, luxonis-oak-d, usb-camera]
evidence: researched
last_verified: 2026-12-29
---

# Smart cameras

They look, think and say "a cup, here", so that an Arduino or a busy Raspberry Pi need not touch the picture. **Which one, and whether you need one at all:**
[Choose a camera that thinks](../../guides/choose-a-camera-that-thinks.md). This page holds the figures and the traps.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | View (°) | Pixels | Rate (Hz) | Memory (GB) | AI speed (TOPS) | Logic (V) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HUSKYLENS (SEN0305) | DFRobot | — | — | — | — | — | — | 1.15 | 3.3-5 | — | 52 × 44.5 | UART, I2C | [$34.90](https://www.dfrobot.com/product-1922.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-1922.html) | The first one, with the chip K210 and a small screen. Power computed from 230 mA at 5 V while it looks for faces |
| HUSKYLENS 2 (SEN0638) | DFRobot | — | — | up to 60 | 1 | — | — | 1.5-3 | 3.3-5 | 90 | 70 × 58 × 19 | UART, I2C, USB C | [$89.90](https://www.dfrobot.com/product-2995.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0638) | 2 megapixels. Wi-Fi is a module of its own, not in the box. A version that starts from a TF card, SEN0638-TF, costs the same. The shop writes 6 TOPS; the maker of the chip gives no such number |
| HUSKYLENS 2 Plus Kit (KIT0222) | DFRobot | 107.6 × 72.6 | — | up to 60 | 1 | — | — | 1.5-3 | 3.3-5 | 90 | 70 × 58 × 19 | UART, I2C, USB C, Wi-Fi | [$104.90](https://www.dfrobot.com/product-3118.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-3118.html) | Out of stock at the maker's shop on 2026-12-29. The view is that of the wide lens. You open the case and build both modules in yourself |
| WonderMK K230 Vision Module, Standard Kit | Hiwonder | — | 1920 × 1080 | up to 60 | 1 | — | — | 3 | 5 | 55 | 74 × 49 × 19 | UART, I2C, GPIO, USB C, Wi-Fi | [$79.99](https://www.hiwonder.com/products/k230-vision-module), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/k230-vision-module) | A sale price, without a TF card. The maker says 80° of view, and not in which direction. The shop writes 6 TOPS equivalent; the maker of the chip gives no such number |
| WonderMV | Hiwonder | — | — | — | — | — | — | 1.5 | 5 | 43 | 58.9 × 40.7 × 16.2 | UART, I2C, USB C | [$40.99](https://www.hiwonder.com/products/wondermv), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/wondermv) | A sale price, without a TF card. Power computed from about 300 mA at 5 V |
| WonderCam | Hiwonder | — | — | — | — | — | — | 1.5 | 5 | 24 | 52 × 50 | I2C, USB C | [$49.99](https://www.hiwonder.com/products/wondercam-ai-camera), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/wondercam-ai-camera) | A sale price, without its metal case. The text of its page names a serial port too, its table only I2C. Power computed from about 300 mA at 5 V |
| Grove Vision AI Module V2 (101021112) | Seeed Studio | — | — | — | — | — | — | 0.35 | 5 | — | — | I2C, UART, SPI, CSI, USB C | [$15.99](https://www.seeedstudio.com/Grove-Vision-AI-Module-V2-p-5851.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/grove_vision_ai_v2/) | Without a camera. Power measured by an author whom Seeed quotes, with a face detector for 96 x 96 pixels at 30 pictures a second |
| Grove Vision AI V2 Kit with OV5647-62 camera | Seeed Studio | — | — | — | — | — | — | 0.35 | 5 | — | — | I2C, UART, SPI, USB C | [$23.89](https://www.seeedstudio.com/Grove-Vision-AI-V2-Kit-p-5852.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/grove_vision_ai_v2a/) | The price is with the 62° camera and without a XIAO board. Choose None there, for the page puts an ESP32-C3 into the basket by itself. A camera with 160° costs more |
| XIAO Vision AI Camera (104990982) | Seeed Studio | — | — | — | — | — | — | — | 5 | — | 31 × 49 × 32 | USB C, Wi-Fi, bluetooth | [$26.90](https://www.seeedstudio.com/XIAO-Vision-AI-Camera-p-6450.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/XIAO-Vision-AI-Camera-p-6450.html) | An early build with a printed case, says Seeed. The view is 62° |
| RS485 Vision AI Camera (110992084) | Seeed Studio | — | — | — | — | — | — | — | 12 | 439 | 180 × 75 × 70 | RS485, Wi-Fi | [$39](https://www.seeedstudio.com/RS485-Vision-AI-Camera-p-6346.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/getting_started_with_rs485_vision_ai_cam/) | IP66. For a fixed place. It has wires for 5 V and for 12 V, use one and never both. View 62° |
| reCamera 2002, 8 GB (102991894) | Seeed Studio | — | 1920 × 1080 | up to 30 | 0.25 | 1 | — | 1.5 | 5 | 66 | 40 × 40 × 36.5 | USB C, ethernet | [$79.90](https://www.seeedstudio.com/reCamera-2002-8GB-p-6251.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/recamera_2002_series_hardware_and_specs/) | Power is the average with YOLO11n, by Seeed; give it a supply of 5 V, 1 A. View 65°. Also sold with 64 GB |
| reCamera 2002w, 8 GB (102991896) | Seeed Studio | — | 1920 × 1080 | up to 30 | 0.25 | 1 | — | 1.5 | 5 | 66 | 40 × 40 × 36.5 | USB C, ethernet, Wi-Fi, bluetooth | [$89.90](https://www.seeedstudio.com/reCamera-2002w-8GB-p-6250.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/recamera_2002_series_hardware_and_specs/) | Power is the average with YOLO11n, by Seeed; give it a supply of 5 V, 1 A. View 65°. Also sold with 64 GB |
| reCamera Gimbal 2002w, 8 GB (108990119) | Seeed Studio | — | 1920 × 1080 | up to 30 | 0.25 | 1 | — | — | 12 | 230 | 68 × 112 × 71 | USB C, Wi-Fi, bluetooth | [$209.90](https://www.seeedstudio.com/reCamera-Gimbal-2002w-8GB-p-6402.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/recamera_gimbal_hardware_and_specs/) | Turns 360° and tilts 180°. 185 mA at 12 V while it stands still; its motors take 0.64 and 0.79 A at their rated load |
| reCamera 2002 HQ PoE, 8 GB (100029708) | Seeed Studio | 84 × 54 | 1920 × 1080 | 30 | 0.25 | 1 | — | — | 5 | 75 | 40 × 40 × 53.1 | ethernet, PoE, USB C, UART, GPIO | [$109.90](https://www.seeedstudio.com/reCamera-2002-HQ-PoE-8GB-p-6558.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/reCamera_hq_poe_hardware_and_specs/) | 5 V is on USB. PoE is 802.3af, Mode A only. Sharp from 39 to 69.5 cm as it comes. No Wi-Fi, no TF card, no lights. Another sensor than its sisters, GC2053. Size with its lens. Also sold with 64 GB |
| reCamera Pro, 2 GB (100092895) | Seeed Studio | — | 3840 × 2160 | 30 | 2 | 3 | — | — | 12-24 | 324 | 67 × 67 × 89.8 | ethernet, PoE, Wi-Fi, bluetooth, USB C, UART, CAN, GPIO | [$299.90](https://www.seeedstudio.com/reCamera-Pro-2GB.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/recamera_pro_hardware_specifications/) | 12-24 V is from its wiki; the shop's table names only 12 V, 2 A. It can charge a 7.4 V lithium battery. View 123° |
| reCamera Pro, 4 GB (100034201) | Seeed Studio | — | 3840 × 2160 | 30 | 4 | 3 | — | — | 12-24 | 324 | 67 × 67 × 89.8 | ethernet, PoE, Wi-Fi, bluetooth, USB C, UART, CAN, GPIO | [$349.90](https://www.seeedstudio.com/reCamera-Pro-4GB.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/recamera_pro_hardware_specifications/) | As the 2 GB one. Its page still speaks of a pre-order, its product data say in stock. Its mass and size are those of the series |
| MaixCAM-Pro with GC4653 camera, without battery | Sipeed | — | — | — | 0.25 | 1 | — | — | 5 | — | 67 × 51 × 12 | UART, I2C, SPI, PWM, GPIO, USB C, Wi-Fi, bluetooth | [$66.99](https://youyeetoo.com/products/sipeed-maixcam-pro-risc-v-arm-ai-kit), 2026-12-29 | [2026-12-29](https://wiki.sipeed.com/hardware/en/maixcam/maixcam_pro.html) | A sale price. 4 megapixels. Has a motion sensor and charges a lithium cell. Without a TF card. Sipeed's own shop is on AliExpress and shows nothing without a login |
| MaixCAM2 | Sipeed | — | 3840 × 2160 | up to 30 | 4 | 3.2 | — | — | — | — | 66.5 × 50 × 21.2 | UART, I2C, SPI, PWM, GPIO, USB C, Wi-Fi, bluetooth | — | [2026-12-29](https://wiki.sipeed.com/hardware/en/maixcam/maixcam2.html) | Also sold with 1 GB. 3.2 TOPS with int8, 12.8 with int4. The pixels are those of the best camera for it. Sold on AliExpress, which shows no price without a login |
| OpenMV N6 | OpenMV | 68.8 × 46.4 | 1280 × 800 | up to 120 | — | 0.6 | 3.3 | 0.75 | 4.7-5.7 | 21 | 45 × 35 × 30 | UART, I2C, SPI, CAN, USB C, ethernet, Wi-Fi, bluetooth, GPIO | [$215](https://openmv.io/products/openmv-n6), 2026-12-29 | [2026-12-29](https://openmv.io/products/openmv-n6) | Global shutter. Charges a 3.7 V lithium cell. The network cable needs a shield, with or without PoE |
| OpenMV AE3 | OpenMV | 63.8 × 42.3 | 1280 × 800 | up to 120 | — | 0.25 | 3.3 | 0.3 | 5 | 8 | 30 × 30 × 9 | UART, I2C, SPI, CAN, USB C, Wi-Fi, bluetooth, GPIO | [$150](https://openmv.io/products/openmv-ae3), 2026-12-29 | [2026-12-29](https://openmv.io/products/openmv-ae3) | Global shutter, 120 pictures a second at 640 x 400, 30 at the full size. 5 V is on USB; its pins take only 3.3 V, and it charges no battery. Two network chips of 0.2 and 0.05 TOPS, added up. The distance sensor has 8 x 8 zones and reaches 4 m |
| Limelight 3A | Limelight | 54.5 × 42 | 1280 × 960 | up to 90 | — | — | — | up to 4 | 4.1-5.75 | 91 | 72.1 × 48.1 × 16.8 | USB C | [$189](https://limelightvision.io/products/limelight-3a), 2026-12-29 | [2026-12-29](https://docs.limelightvision.io/docs/docs-limelight/getting-started/limelight-3a) | 90 pictures a second at 640 x 480, 60 at the full size. No network chip, so neural networks run on its processor. Mass and size turned from pounds and inches |
| OAK-1 Lite | Luxonis | 69 × 54 | 4208 × 3120 | — | — | 1.4 | — | — | — | 53 | 36 × 54.5 × 27.8 | USB C | [$219](https://shop.luxonis.com/products/oak-1-lite), 2026-12-29 | [2026-12-29](https://docs.luxonis.com/hardware/products/oak-1-lite) | The version with autofocus. Needs a computer on its cable |
| OAK-1 W | Luxonis | 95 × 72 | 4056 × 3040 | — | — | 1.4 | — | — | — | 53 | 36 × 54.5 × 27.8 | USB C | [$319](https://shop.luxonis.com/products/oak-1-w), 2026-12-29 | [2026-12-29](https://docs.luxonis.com/hardware/products/oak-1-w) | With the sensor IMX378. For a surcharge with the OV9782, which has a global shutter and 1 megapixel. Needs a computer on its cable |
| OAK-1 W PoE | Luxonis | 95 × 72 | 4056 × 3040 | — | — | 1.4 | — | — | — | 294 | 81.9 × 81.9 × 31 | ethernet, PoE | [$429](https://shop.luxonis.com/products/oak-1-w-poe), 2026-12-29 | [2026-12-29](https://docs.luxonis.com/hardware/products/oak-1-w-poe) | IP67. PoE is 802.3af, Class 3. With the sensor IMX378. Those made after May 2026 have no storage (eMMC) inside |
| OAK 4 S | Luxonis | 67.3 × 53 | 8000 × 6000 | — | 8 | 48 | — | up to 25 | — | 325 | 58.2 × 58.2 × 71.2 | ethernet, PoE, USB C | [$949](https://shop.luxonis.com/products/oak-4-s-ea), 2026-12-29 | [2026-12-29](https://docs.luxonis.com/hardware/platform/rvc/rvc4) | IP67. The version with autofocus. 48 TOPS with int8; its shop writes 52. Full speed needs PoE+ (802.3at) or 25 W on USB |
| K230 Vision Recognition Module, separate | Yahboom | — | 1920 × 1080 | up to 60 | 1 | — | — | 4 | 5 | 64.9 | 72 × 46 × 18.7 | UART, I2C, GPIO, USB C, Wi-Fi, JST PH | [$89](https://www.yahboom.store/products/yahboom-k230-vision-module), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/yahboom-k230-vision-module) | With a card of 32 GB and a small loudspeaker. 6 TOPS equivalent in the shop, a number that the maker of the chip does not give. The maker names no angle of view. The fan costs extra, with a bracket |
| K210 Vision Recognition Module, without a card | Yahboom | — | — | — | — | — | — | 0.8 | 5 | — | 57.3 × 41.2 × 17.4 | UART, USB | [$49.99](https://www.yahboom.store/products/k210-module), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/k210-module) | A sale price, $56.99 before. Networks need a TF card, and not every card works: with one $59.99. Only a serial port, no I2C. Hiwonder's WonderMV is the same idea for less |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| reCamera 2002, 8 GB (102991894); reCamera 2002w, 8 GB (102991896) | [STEP](https://github.com/Seeed-Studio/OSHW-reCamera-Series/tree/main/hardware/recamera-2002), licence Apache-2.0, in pieces: core board, base and the 40 x 40 mm front with the lens, each in a folder 3D_Printed_Case |
| reCamera Gimbal 2002w, 8 GB (108990119) | [STEP](https://github.com/Seeed-Studio/OSHW-reCamera-Series/tree/main/hardware/recamera-2002/products/gimbal/mechanical), licence Apache-2.0, in ten pieces |
| OAK-1 Lite; OAK-1 W | [STEP](https://oak-files.fra1.cdn.digitaloceanspaces.com/OAK-1/OAK-1_ENCLOSURE.step), its case, the same for every OAK-1 with USB |
| OAK-1 W PoE | [STEP](https://oak-files.fra1.cdn.digitaloceanspaces.com/OAK-1-POE/OAK-1-POE_ENCLOSURE.stp), its case, 81.9 x 117 x 31 mm in the file |
| OAK 4 S | [STEP](https://oak-files.fra1.cdn.digitaloceanspaces.com/OAK4-S/251013_010_OAK4-S_Customer_Assembly.step) |
<!-- models:end -->

The [Raspberry Pi AI Camera](raspberry-pi-camera.md) belongs here too. It stands with the other cameras for a Raspberry Pi.

## How many pictures a second

**Never compare two lines without their middle column.** A network for 192 x 192 pixels does a small part of the work of one for 640 x 640.

| Camera | Network, input | Pictures a second | Who measured, and what counts |
|---|---|---|---|
| OpenMV N6 | YOLOv8n that knows only people, 192 x 192 | **27** | a professor, whole program with camera and drawing [1]. The maker says 30 [2] |
| OpenMV AE3 | the same | **17** | the same person [3]. The maker says 30 [4] |
| Grove Vision AI V2 | a face detector, only 96 x 96 | 30, at 0.35 W | an author whose test Seeed quotes; the network alone [5]. For 480 x 480 on the same chip Seeed promises 10 [32] |
| reCamera 2002, all versions | YOLO11n, 640 x 640 | up to 20: 50 ms from picture to result, 1.5 W | Seeed [6] |
| reCamera Pro | YOLO11n, 640 x 640 | 50 (20 ms) | the test that Seeed's shop links to, without the camera itself. An earlier run drew 5.0 to 5.6 W [7]. Seeed's page of the 4 GB one says 43 |
| HUSKYLENS 2, WonderMK and Yahboom's K230 | YOLOv5s, size not named | at least 38 | the maker of the chip [8]. **We found no measurement of any of the three.** The shops repeat the chip's figures |
| MaixCAM2 | YOLO11n, 640 x 640 | up to 113 | Sipeed, the network alone [9] |
| OAK-1, all versions | YOLO11n, 640 x 640 | 13, with 78 ms until the result is in the computer | Luxonis [10] |
| the same | YOLO11n, 416 x 416 | 28, with 36 ms | Luxonis [10] |
| OAK 4 S | YOLOv5m, 640 x 640 | 48 at 0.9 W, up to 280 at 8.4 W | Luxonis. In most uses the chip slows down against heat, it adds [11] |
| Limelight 3A | AprilTags, no network | 50 at 640 x 480, 20 at 1280 x 960 | Limelight, with the picture halved first [12] |

- **"6 TOPS" on a K230 is a sales figure.** Shops write "6 TOPS equivalent". The brief of Canaan, who makes the chip, gives no TOPS at all, only pictures a second [8]. Do not rank it above a camera with an honest 1 or 3.
- **The reCamera Pro has 3 TOPS in the shop and 2 in the test** that the shop links to [7]. The pictures a second are what counts.

## A network of your own

| Camera | What it takes | How it gets there | Leaves your house? |
|---|---|---|---|
| Grove Vision AI V2 | one small detector or classifier | [SenseCraft AI](https://sensecraft.seeed.cc/) in Chrome or Edge: name the thing or take pictures, and the training takes 1 to 3 minutes [13]. [Edge Impulse](https://docs.edgeimpulse.com/hardware/boards/seeed-grove-vision-ai-module-v2-wise-eye-2) supports the board too | yes, and keeping the network needs an account |
| reCamera 2002 | YOLO as ONNX, becomes `.cvimodel` | on the camera's own web page [14], or with Docker on a PC. Only for finding objects, with a fixed input size and `opset` 17 or lower, and the camera must be on the internet meanwhile | yes, to Seeed's converter; not with Docker |
| reCamera Pro | ONNX or YOLO's `.pt`, becomes `.rknn` for the `rv1126b` | RKNN-Toolkit2 on a Linux PC, or SenseCraft in the browser [15]. One made for an RK3588 does not run | only with SenseCraft |
| HUSKYLENS 2 | YOLOv8n or YOLO11n, not the larger ones, at 224, 320 or 640 | a program for Windows makes a package of it, which you copy over USB [16] | no |
| MaixCAM-Pro, MaixCAM2 | YOLOv5 to YOLO26 | trained on [MaixHub](https://maixhub.com/) with an account, or converted there, or with Docker [17] | yes; not with Docker |
| OpenMV N6, AE3 | small int8 networks as `.tflite` | Roboflow [35] or Edge Impulse [1], then loaded by its editor | yes, with these two |
| OAK | almost any network that converts | Luxonis's converter | depends on the way |

**The licence comes with the network.** Networks trained with Ultralytics' YOLO are AGPL-3.0, on a camera as on a PC: a closed product needs a paid licence ([YOLO](../../robot-learning/models/yolo.md)). Seeed's shop writes that the
reCamera brings none [18]; an older page of its wiki says of the Gimbal "with commercial license" [33]. Go by the shop, and ask. The first HUSKYLENS and the WonderCam take no network of yours; they learn things at the push of a button.

## How the answer reaches the robot

| Camera | Wires and radio | Ready code | ROS 2 |
|---|---|---|---|
| HUSKYLENS 2 | I2C (address 0x50), UART | Arduino, MakeCode, Python [19] | [one person's package](https://github.com/slgrobotics/huskylens2_ros2), Python, by I2C or Wi-Fi, Apache-2.0. It names no ROS version |
| Grove Vision AI V2 | I2C (0x62), UART, USB | [Arduino library](https://github.com/Seeed-Studio/Seeed_Arduino_SSCMA), MIT | [one person's package](https://github.com/chenbenlu/grove-vision-ai-v2-ros2) for Humble, MIT, with a message type of its own |
| reCamera 2002 | USB, network cable, Wi-Fi in the `w` | blocks to click together (Node-RED): MQTT, HTTP, WebSocket. A serial port with pins only on the HQ PoE | [a demo](https://github.com/47982/recamera_ros2_vision) for Humble that publishes `Detection2DArray`, MIT |
| reCamera Pro | the same, UART and two CAN | MQTT, HTTP and UART from its web page [15] | none found |
| Yahboom's K230 and K210 | UART; the K230 has Wi-Fi and seven free pins too | programs for nine kinds of controllers, on Google Drive, without a licence | none for the K230 in its lessons |
| MaixCAM | UART, I2C, USB, Wi-Fi | a protocol of its own over UART, [Modbus](https://wiki.sipeed.com/maixpy/doc/en/comm/modbus.html), MQTT | none by Sipeed |
| OpenMV | UART, I2C, SPI, CAN, Wi-Fi | you write what it sends, in MicroPython | none that is kept up |
| RS485 Vision AI Camera | Modbus RTU | a table of registers | none found |
| OAK | USB or network cable | DepthAI | `depthai-ros`: [OAK-D](luxonis-oak-d.md) |

The ROS 2 packages for the first three are the work of single people, with at most one star on the day we looked. Read them before you build on them.

## Traps

**HUSKYLENS 2**

- **Firmware 1.4.2 first.** With 1.4.1 it lost memory each time a program asked for a result: at ten questions a second it stood still after about four hours. The new Arduino library speaks only with 1.4.2 or newer [19][20]. One user's camera came with 1.2.1 [23].
- **Give it a supply of its own.** It takes up to 3 W. DFRobot wants its small power board between it, the controller and a USB supply [21].
- **Try your own things first.** The author of the ROS 2 package finds that its ready object recognition has trouble with common things even in good conditions. The heat pads tore when the case was opened for the Wi-Fi module [23].
- **The update wipes it** and needs a PC. Save what it has learned first [34].
- **It gets hot.** A reviewer writes so, and that it hung several times while it sent video, with the firmware of 2025 [22].
- **Its own lens sees little:** about 49° across, says the author of the ROS 2 package. For a robot that drives take the wide lens, 107.6° [23].

**The three with a K230**

- **Same chip, different care.** The HUSKYLENS 2 comes with skills to tap on and a library for Arduino. The WonderMK and [Yahboom's](https://www.yahboom.store/products/yahboom-k230-vision-module) are for people who write MicroPython. Yahboom's has a card, a small loudspeaker and the longest course of lessons in the box, for a little more than the WonderMK.
- **4 W and no fan.** Yahboom gives 0.8 A at 5 V for its own [36], and sells the fan with a bracket. Feed it from a supply, not from a microcontroller's pin.

**reCamera**

- **Vibration can loosen it.** Three boards sit on each other by plugs alone. "Camera not found" after a knock means: open the front and press them together, says Seeed [24]. On a robot with legs or hard wheels, mount it soft.
- **Change the password.** It is `recamera` on each one, on the Pro too, and it opens the whole Linux [24].
- **The two free pins of the Pro are not for a microcontroller.** They give 12 to 21 V. Those of UART and CAN can be used in their place, with 3.3 V [25].
- **24 V on the Pro:** its wiki allows 12 to 24 V [26]. Six lithium-ion cells reach 25.2 V when full, so they need a [converter](../power/voltage-converter.md). Four cells (12 to 16.8 V) just fit.
- **The HQ PoE sees sharp only from 39 to 69.5 cm** as it comes, by Seeed's table [27]. For a room or a dock turn the lens and look at the picture, or buy another lens. It has none of the white lights of the others, and no slot for a TF card.
- **PoE on the HQ PoE is Mode A only** [27]. Ask for that before you buy a switch or an injector: one that feeds only the other two pairs of wires (Mode B) leaves it dark.

**MaixCAM and MaixCAM-Pro:** a microcontroller that is switched on first can keep the camera from starting, through the current in its serial wire. Start the camera first, or both together, or put in a diode. Sipeed writes this about the first MaixCAM; the Pro has the same chip [28].

**OpenMV**

- **3.3 V only.** A pin of an Arduino Uno gives 5 V and breaks it. Use a level shifter.
- **CAN on the AE3:** the maker lists it [4], the professor's table does not [3]. Look at the pinout before you count on it.
- **A crash of its distance sensor's picture function** took the whole board down with firmware 5.0. Read the 64 numbers and draw nothing [3].
- **The older ones:** the H7 Plus is no longer made, and the RT1062 has no network chip, and costs about a quarter less than the N6.

**Grove Vision AI V2:** it takes cameras with the OV5647. Others may give a picture that is only green [29]. While it talks to a XIAO, you cannot watch the live picture [31].

**OAK 4 S:** an ordinary PoE switch (802.3af) runs it slowly. It wants PoE+ with 30 W [30].

## Not here, and why

- **JeVois** is [still sold](https://www.jevoisinc.com/), but nobody seems to look after it: the certificate of its documentation had expired on 2026-12-29, and its code was last changed in February 2025.
- **Limelight 4 and 3G,** the dearer ones for the FIRST Robotics Competition: sold out at the maker on that day.
- **CanMV K230 boards:** bare boards with the chip of the HUSKYLENS 2, for people who write everything themselves.
- **An ESP32-S3 or P4 with a camera** has no network chip: [what it recognises alone](esp32-camera.md#what-it-recognises-alone).

## Sources

1. [Derek Molloy: the OpenMV N6, a MicroPython camera with a real NPU](https://derekmolloy.ie/the-openmv-n6-a-micropython-camera-with-a-real-npu/), accessed 2026-12-29
2. [OpenMV: N6](https://openmv.io/products/openmv-n6), accessed 2026-12-29
3. [Derek Molloy: the OpenMV AE3](https://www.derekmolloy.ie/the-openmv-ae3-a-time-of-flight-doorman-for-the-npu/), accessed 2026-12-29
4. [OpenMV: AE3](https://openmv.io/products/openmv-ae3), accessed 2026-12-29
5. [Hackster: vision boards with a microcontroller compared, 2024](https://hackster.io/limengdu0117/2024-mcu-ai-vision-boards-performance-comparison-998505), accessed 2026-12-29
6. [Seeed Studio wiki: YOLO11n on the reCamera](https://wiki.seeedstudio.com/recamera_benchmarking/), accessed 2026-12-29
7. [reCamera Pro, benchmark of its networks](https://github.com/yyling0101-a11y/reCamera-pro-benchmark), accessed 2026-12-29
8. [Canaan: K230 product brief](https://www.kendryte.com/k230/en/dev/K230_brief_datasheet.html), accessed 2026-12-29
9. [Sipeed wiki: MaixCAM2](https://wiki.sipeed.com/hardware/en/maixcam/maixcam2.html), accessed 2026-12-29
10. [Luxonis docs: RVC2, the chip of the OAK-1, with its measurements](https://docs.luxonis.com/hardware/platform/rvc/rvc2), accessed 2026-12-29
11. [Luxonis docs: RVC4, the chip of the OAK 4](https://docs.luxonis.com/hardware/platform/rvc/rvc4), accessed 2026-12-29
12. [Limelight docs: Limelight 3A](https://docs.limelightvision.io/docs/docs-limelight/getting-started/limelight-3a), accessed 2026-12-29
13. [Seeed Studio wiki: train an object detector with SenseCraft AI](https://wiki.seeedstudio.com/sensecraft-ai/tutorials/sensecraft-ai-training-object-detection/), and [a classifier](https://wiki.seeedstudio.com/sensecraft-ai/tutorials/sensecraft-ai-training-classification/), accessed 2026-12-29
14. [Seeed Studio wiki: convert a model on the reCamera's web page](https://wiki.seeedstudio.com/recamera_model_export_online/), accessed 2026-12-29
15. [Seeed Studio wiki: which models the reCamera Pro takes and what it sends out](https://wiki.seeedstudio.com/recamera_pro_model_compatibility/), accessed 2026-12-29
16. [DFRobot wiki: a model of your own on the HUSKYLENS 2](https://wiki.dfrobot.com/sen0638/docs/22604), accessed 2026-12-29
17. [MaixPy docs: the online converter](https://wiki.sipeed.com/maixpy/doc/en/ai_model_converter/online_converter.html), accessed 2026-12-29
18. [Seeed Studio: reCamera 2002w, with a table of the whole series](https://www.seeedstudio.com/reCamera-2002w-8GB-p-6250.html), accessed 2026-12-29
19. [DFRobot: Arduino library for the HUSKYLENS 2](https://github.com/DFRobot/DFRobot_HuskylensV2), accessed 2026-12-29
20. [The same, issue 5: firmware 1.4.1 loses memory](https://github.com/DFRobot/DFRobot_HuskylensV2/issues/5), accessed 2026-12-29
21. [DFRobot wiki: the power board of the HUSKYLENS 2](https://wiki.dfrobot.com/sen0638/docs/22601), accessed 2026-12-29
22. [CNX Software: HUSKYLENS 2, a review with a network that finds elephants](https://www.cnx-software.com/2025/12/31/dfrobot-huskylens-2-ai-camera-review-from-built-in-ai-samples-to-training-a-custom-model-to-detect-elephants/), accessed 2026-12-29
23. [DFRobot: HUSKYLENS 2 Plus Kit](https://www.dfrobot.com/product-3118.html), with [the view of the standard lens](https://github.com/slgrobotics/huskylens2_ros2#camera-fov-specifications-huskylens-2-plus-kit), accessed 2026-12-29
24. [Seeed Studio wiki: questions on the reCamera 2002](https://wiki.seeedstudio.com/recamera_basic_qa/), with [the passwords of the Pro](https://wiki.seeedstudio.com/recamera_pro_device_info/), accessed 2026-12-29
25. [Seeed Studio wiki: the pins of the reCamera Pro](https://wiki.seeedstudio.com/recamera_pro_gpio_guide/), accessed 2026-12-29
26. [Seeed Studio wiki: reCamera Pro, hardware](https://wiki.seeedstudio.com/recamera_pro_hardware_specifications/), accessed 2026-12-29
27. [Seeed Studio wiki: reCamera HQ PoE, hardware](https://wiki.seeedstudio.com/reCamera_hq_poe_hardware_and_specs/), accessed 2026-12-29
28. [Sipeed wiki: MaixCAM, questions](https://wiki.sipeed.com/hardware/en/maixcam/faq.html), accessed 2026-12-29
29. [Seeed Studio wiki: cameras for the Grove Vision AI V2](https://wiki.seeedstudio.com/Grove-vision-ai-v2-camera-supported/), accessed 2026-12-29
30. [Luxonis docs: starting an OAK 4](https://docs.luxonis.com/hardware/platform/deploy/oak4-deployment-guide/oak4-getting-started), accessed 2026-12-29
31. [Seeed Studio wiki: Grove Vision AI Module V2](https://wiki.seeedstudio.com/grove_vision_ai_v2/), accessed 2026-12-29
32. [Seeed Studio wiki: RS485 Vision AI Camera](https://wiki.seeedstudio.com/getting_started_with_rs485_vision_ai_cam/), accessed 2026-12-29
33. [Seeed Studio wiki: reCamera Gimbal, hardware](https://wiki.seeedstudio.com/recamera_gimbal_hardware_and_specs/), accessed 2026-12-29
34. [DFRobot wiki: firmware of the HUSKYLENS 2](https://wiki.dfrobot.com/sen0638/docs/22673), accessed 2026-12-29
35. [OpenMV documentation](https://docs.openmv.io/), accessed 2026-12-29
36. [Yahboom: K230 vision module](https://www.yahboom.store/products/yahboom-k230-vision-module), with [its lessons](https://github.com/YahboomTechnology/K230-Vision-Module), accessed 2026-12-29
