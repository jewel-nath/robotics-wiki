---
type: part
name: Cameras on an ESP32
summary: "What a small camera on an ESP32-S3 gives: pictures a second, delay to the PC, which sensors compress by themselves, what the chip can recognise alone, and the traps that cost a day - its clock against the motors' PWM, broken pictures, heat and a crowded Wi-Fi."
tags: [esp32, computer-vision, edge-ai, iot, low-cost]
keywords: [camera, esp32-cam, esp32-s3, dfrobot, dfr1154, yahboom, ros-wifi, hiwonder, esp32-p4, p4c5-cam, s3-cam, micro-ros, gc2145, night-vision, infrared, xiao, xiao-esp32s3-sense, ov2640, ov3660, ov5640, gc0308, hm0360, jpeg, dvp, video-streaming, fpv, latency, psram, face-detection, yolo11n, espdet-pico, apriltag, esp-dl]
kind: camera
alternatives: [usb-camera, raspberry-pi-camera, smart-camera]
evidence: researched
last_verified: 2026-12-29
---

# Cameras on an ESP32

An ESP32-S3 takes a small camera on a flat cable and sends its pictures over Wi-Fi. That gives a robot of a few grams an eye. For seeing with a neural network of any size take a computer and a [USB](usb-camera.md) or
[Raspberry Pi camera](raspberry-pi-camera.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Camera**

| Model | Maker | Pixels | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| OV5640 camera for the XIAO ESP32-S3 Sense, with heat sinks | Seeed Studio | 2592 × 1944 | — | — | — | — | dvp | [$11.99](https://www.seeedstudio.com/OV5640-Camera-for-XIAO-ESP32S3-Sense-With-Heat-Sink-p-5739.html), 2026-12-28 | [2026-12-28](https://www.seeedstudio.com/OV5640-Camera-for-XIAO-ESP32S3-Sense-With-Heat-Sink-p-5739.html) | Two heat sinks are in the pack: the sensor gets hot |
| ROS-WiFi camera module | Yahboom | — | 1.25 | 5 | 18.6 | 48 × 37.5 × 14 | Wi-Fi, UART | [$26](https://www.yahboom.store/products/ros-wifi), 2026-12-29 | [2026-12-29](https://github.com/YahboomTechnology/ROS-WiFi-CAM-Module) | 2 megapixels; the maker names neither the size nor the rate of the picture that arrives. Up to 20 m. The power is computed from 250 mA. A USB adapter to tell it your Wi-Fi is in the bag. On two small servos $39 |
| ESP32 S3-Cam AI vision module | Hiwonder | — | 1 | 5 | 14 | 27 × 42 × 19 | Wi-Fi, UART, I2C, USB C | [$12.99](https://www.hiwonder.com/products/esp32-cam-ai-vision-module), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/esp32-cam-ai-vision-module) | Sensor GC2145, 2 megapixels, no JPEG of its own. PSRAM 8 MB, flash 8 MB. 4.75 to 5.25 V. An outer antenna is in the bag. Its sister ESP32-S3 AI Vision Module, in a case with a metal front, $19.99 |
| ESP32 P4C5-Cam vision module | Hiwonder | — | 1 | 5 | 14 | 27 × 42 × 19 | Wi-Fi, UART, I2C, USB C | [$25.99](https://www.hiwonder.com/products/esp32-p4c5-cam), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/esp32-p4c5-cam) | Sensor GC2145, 2 megapixels. PSRAM 32 MB, flash 16 MB. The maker says 123° of view, and not in which direction. 4.75 to 5.25 V. An outer antenna is in the bag |

**Microcontroller board**

| Model | Maker | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ESP32-S3 AI Camera Module (DFR1154) | DFRobot | 2 | 240 | 512 | 16,384 | 8 | 3.3 | 3.7-15 | 42 × 42 | UART, Gravity, USB C, Wi-Fi, bluetooth | [$18.90](https://www.dfrobot.com/product-2899.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1154) | Out of stock on 2026-12-29. Camera GC2145, 160° wide, sees the light of its own infrared LEDs. A small speaker is in the box. Two free pins. No charger. The plus of its sensor plug is an input on version 1.0 and an output on 1.1: feed it by USB-C or VIN only |
<!-- models:end -->

The usual board with such a camera is the **XIAO ESP32-S3 Sense**. Its figures and price, and what else to know, are on the page of the [XIAO boards](../microcontrollers/seeed-xiao.md). [DFRobot's boards](../microcontrollers/dfrobot-boards.md#the-camera-boards) carry another sensor, the GC2145, which makes no JPEG.

Lines without a source number are the wiki's own advice.

**A picture as a ROS 2 topic without a program of yours:** Yahboom's ROS-WiFi module. You tell it your Wi-Fi and the address of the computer over a serial line, and start the [micro-ROS](../../software/firmware/micro-ros.md) agent for Humble in Docker [12]. It wants a Wi-Fi of 2.4 GHz with a router, and a new setting whenever the computer gets another address. Its program is closed, so a program of your own that sends JPEG by UDP stays the better way for a robot that steers by the picture.

**An eye that tells your board what it sees, without a program of yours:** Hiwonder's S3-Cam and P4C5-Cam come with a firmware that finds colours, faces and QR codes and gives the place over I2C or a serial line [13]. The P4C5-Cam also finds hands, people and the things of YOLO11n. Networks of your own are not planned on either, says the maker's table [13].

- **Which of the two?** For the same tasks on the same two chips and sensor, in its [WonderLLM](../microcontrollers/seeed-watcher-reterminal.md), Hiwonder names: colours and lines at 320 x 240 **37 and 36 times a second on the P4, 3.9 on the S3**; video by Wi-Fi 800 x 600 at 30 a second against 320 x 240 at 12 [14]. For a line-following robot the S3 is too slow.
- **Not fast everywhere:** the P4 takes 0.34 s for an AprilTag and 0.61 s for YOLO11n [14]. The maker's figures; we found no test by anybody else.
- **For a little more** the [Grove Vision AI V2](smart-camera.md) takes a network that you trained, and it has a chip for it.

## Which sensor

- **Take one that makes JPEG itself:** OV2640, OV3660 or OV5640. The chip then only passes the bytes on.
- **One that does not** (GC0308, GC2145, HM0360) leaves the work to the ESP32-S3: 45 pictures a second at 320 x 240, 13 at 640 x 480, with one core fully busy (Espressif's figures [1]).
- **It takes 14 pins:** eight for data, three for timing, a clock and two for control. On a board of your own count them first.
- **Sensors change faster than boards.** Seeed calls the OV2640 discontinued; new XIAO Sense boards carry the OV5640 with a fixed focus, some still an OV3660 [2]. Only the long OV5640 that is sold apart focuses by itself [2]. Read the sensor's number in the program: the picture may be turned or mirrored.
- **An ESP32-P4** has a faster camera port and a video encoder: [the family compared](../../guides/choose-an-mcu-and-firmware-stack.md#which-esp32).

## How fast, how late

| What | Figure | Measured |
|---|---|---|
| ESP32-S3 with OV3660, 640 x 480, JPEG over UDP | 41 pictures a second; 27 ms from the sensor's first line to the whole picture on the PC. Exposure and screen are not in it | in flight on a small drone [3] |
| ESP32 or S3, raw Wi-Fi packets to a Raspberry Pi and a TV | its author states 90 to 110 ms from glass to glass; the five photos of a stopwatch show 100 to 160 | by its author [4] |
| ESP32-CAM, classic ESP32, over HTTP | 44 a second at 320 x 240, 14 at 640 x 480, 8 at 800 x 600; the chip at about 72 °C | a paper [5] |

## What it recognises alone

The time of the network alone, by Espressif. S31 and P4 are its newer chips.

| Task | S3 | S31 | P4 |
|---|---|---|---|
| Faces, two small networks | 37 to 40 ms | | |
| People, 224 x 224 | 125 ms | 82 ms | 50 ms |
| One kind of thing of your own, ESPDet-Pico, 224 x 224 | 126 ms | | 51 ms |
| 80 kinds, YOLO11n, 320 x 320 | 1.0 s [6] or 7.7 s [7] | 0.54 s | 0.32 s |

- **Its two figures for YOLO11n on the S3 disagree:** one is from the component's page, the other from a workshop. Either way it is too slow to steer by.
- **AprilTag markers:** 150 ms at 640 x 480 on a classic ESP32, measured by the port's author [8]. We found no figure for the S3.
- **On board or on a PC?** To follow a person with a nano-drone, a larger network on a PC with 169 ms of delay erred less (0.65 m) than a small one on board with 30 ms (0.80 m) [9].

## Traps

- **The camera's clock comes from the same unit as the motors' PWM** (LEDC). Give it a timer of its own, or it changes the motors' frequency.
- **Raw pictures in PSRAM with Wi-Fi on lose data,** warns Espressif's driver [10]. Use JPEG.
- **Video over TCP holds up the commands.** Send it by UDP, with fewer pictures, and drop what is late.
- **OpenCV shows a cut or mixed JPEG without an error.** On one drone 15 % of the pictures of a flight were broken, and it steered by them [3]. Treat the warnings of libjpeg as a failure.
- **Do not share the home's Wi-Fi.** There 42 % of the pictures were broken, on an access point of its own none [3].
- **Send with less power when another radio sits beside it.** With 8 instead of 20 dBm the neighbour's telemetry came 50 instead of 31 times a second, and the video stayed the same [3].
- **It gets hot:** 91 °C in the chip while it sent in still air [3]. Let the camera sleep when nobody looks.
- **The XIAO Sense** draws 155 mA on average and 366 mA at the peak from a cell of 3.8 V [2]. Pressure between its two boards shorted the camera's control lines until tape was put between them [3].
- **People in the picture** have rights: [what a robot may record in a home](../../guides/what-a-robot-may-record-in-a-home.md).

## Alternatives

- [A smart camera](smart-camera.md) beside the ESP32: the Grove Vision AI V2 found faces 30 times a second where a XIAO ESP32-S3 Sense made 5.6, in one author's test with the same network [11].
- [A USB camera](usb-camera.md) on a small computer: every program works with it.
- **An analog camera with its own sender** has the least delay, and no digital picture.

## Sources

1. [Espressif: esp_new_jpeg, speed tables](https://components.espressif.com/components/espressif/esp_new_jpeg), accessed 2026-12-28
2. [Seeed Studio: XIAO ESP32-S3, getting started](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/), accessed 2026-12-28
3. [yuiseki: a StampFly with a camera, README and notes](https://github.com/yuiseki/m5-stampfly-fpv-autonomy), accessed 2026-12-28
4. [hx-esp32-cam-fpv: delay, with photos](https://github.com/RomanLut/hx-esp32-cam-fpv/blob/master/doc/latency.md), accessed 2026-12-28
5. [Nowroz: video streaming on an ESP32-CAM](https://arxiv.org/abs/2505.24081), accessed 2026-12-28
6. [Espressif: coco_detect component](https://components.espressif.com/components/espressif/coco_detect), with [pedestrian_detect](https://components.espressif.com/components/espressif/pedestrian_detect) and [esp-detection](https://github.com/espressif/esp-detection), accessed 2026-12-28
7. [Espressif: edge AI workshop, assignment 2](https://developer.espressif.com/workshops/edge-ai-with-esp32-s3/assignment-2/), accessed 2026-12-28
8. [raspiduino: apriltag-esp32](https://github.com/raspiduino/apriltag-esp32), accessed 2026-12-28
9. [NanoCockpit: a nano-drone that follows a person](https://arxiv.org/abs/2601.07476), accessed 2026-12-28
10. [Espressif: esp32-camera, README](https://github.com/espressif/esp32-camera), accessed 2026-12-28
11. [Hackster: vision boards with a microcontroller compared, 2024](https://hackster.io/limengdu0117/2024-mcu-ai-vision-boards-performance-comparison-998505), accessed 2026-12-29
12. [Yahboom: lessons for the ROS-WiFi camera](https://github.com/YahboomTechnology/ROS-WiFi-CAM-Module), accessed 2026-12-29
13. Hiwonder: [ESP32 S3-Cam](https://www.hiwonder.com/products/esp32-cam-ai-vision-module) and [ESP32 P4C5-Cam](https://www.hiwonder.com/products/esp32-p4c5-cam), figures in the pictures of the second, accessed 2026-12-29
14. [Hiwonder: WonderLLM with ESP32-P4 and ESP32-C5](https://www.hiwonder.com/products/wonderllm-esp32), table in a picture, accessed 2026-12-29
