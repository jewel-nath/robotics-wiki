---
type: guide
name: Choose a camera that thinks
summary: "Whether a robot needs a camera that runs a neural network itself, or a plain one and a computer; then one pick each for an Arduino or ESP32, a class, a detector of your own on a small robot, a product and a camera on one network cable, with what each costs, how fast it really is, and what none of them can do."
tags: [computer-vision, edge-ai, esp32, arduino, raspberry-pi, beginner-friendly]
keywords: [smart-camera, ai-camera, vision-sensor, huskylens, huskylens-2, recamera, grove-vision-ai-v2, openmv, openmv-n6, openmv-ae3, maixcam, maixcam-pro, wondermv, yahboom, k210, k230, limelight, oak-1, ai-camera-imx500, object-detection, custom-model, line-follower, sorting-robot, classroom, face-recognition, poe, ultralytics, agpl, npu, tops, person-following]
question: Does my robot need a camera with its own processor, and which one?
options: [smart-camera, raspberry-pi-camera, luxonis-oak-d, esp32-camera, "a plain camera and the robot's computer"]
recommendation: "None on a robot with a Jetson: a plain camera there is faster and cheaper. For an Arduino or ESP32 the first HUSKYLENS for lines and colours, the Grove Vision AI V2 kit for a thing of your own. For a class the HUSKYLENS 2. For a detector of your own beside a Raspberry Pi or PC the reCamera 2002w. For a product the OpenMV N6. On one network cable the reCamera 2002 HQ PoE. None of them measures distance well enough to drive by."
evidence: researched
last_verified: 2026-12-29
---

# Choose a camera that thinks

Such a camera runs a network in its own chip and sends a line such as "cup, here, 87 %". That is a gift for a small robot, and money for nothing on a large one.

## Do you need one at all?

| Your robot has | Then | Why |
|---|---|---|
| a Jetson | **no.** A [USB camera](../components/sensors/usb-camera.md) or one on the flat cable | an Orin Nano Super runs YOLO26n at 640 x 640 in 4.6 ms [1]. Of the cameras here only the OAK 4 for $949 plays in that class |
| a Raspberry Pi 5 that has time left | **no,** at first | it runs the same network on its processor in 65 ms, 15 pictures a second for the network alone [2]. Arm reports 37 ms with a runtime of its own [2] |
| a Raspberry Pi 5 that is busy with ROS 2 and a map | **yes, perhaps** | the [AI Camera](../components/sensors/raspberry-pi-camera.md) needs 59 ms for YOLO11n [3]. That is no faster, but the processor stays free. $74.95. One user measured 29.5 ms with YOLOv8n [3]. The [AI HAT+](../components/computers/ai-accelerator.md) with 13 TOPS costs $76.95 and works with any camera |
| only an Arduino or an ESP32 | **yes** | an ESP32-S3 alone finds [people in 125 ms, and 80 kinds of things in one second or more](../components/sensors/esp32-camera.md#what-it-recognises-alone) |
| a thing to find that may carry a sticker | **no.** An [AprilTag](../software/perception/apriltag.md) and a plain camera | a tag gives place, distance and angle, and needs no training |
| a dark line on a light floor to follow | **no.** Six [eyes for reflected light](../components/sensors/distance-sensor.md) at $8.01 | cheaper, quicker, and nothing to train |

**One more reason for yes:** the picture need not leave the camera. "One person, left" is a smaller matter than a film of your living room: [what a robot may record in a home](what-a-robot-may-record-in-a-home.md).

## Short answer

| The job | Take | Price | Why, and what to know |
|---|---|---|---|
| Sort by colour, know a face and follow a line too, with an Arduino or ESP32 | **HUSKYLENS,** the first one | $34.90 | press a button and it has learned. No computer, no account. Its chip is old and takes no network of yours |
| The same, but find **your own thing** | **Grove Vision AI V2 kit** and a [XIAO](../components/microcontrollers/seeed-xiao.md) | $23.89, with a XIAO ESP32-C3 $28.30 | trained in the browser in minutes. One small network, no screen. 30 pictures a second at 0.35 W, but that was with only 96 x 96 pixels [4] |
| A class | **HUSKYLENS 2** | $89.90 | over 20 skills on a touch screen, so everybody sees what it sees. No radio in the box, so no picture leaves it. Update it first |
| A detector of your own on a small robot with a Raspberry Pi or a PC | **reCamera 2002w** | $89.90 | YOLO11n at 640 x 640 in 50 ms from picture to result, at 1.5 W, by Seeed's test [5]. A demo for ROS 2 exists |
| The same with a microcontroller only | MaixCAM-Pro | $66.99 | the same chip with a serial port on pins, a screen, and Python |
| A product | **OpenMV N6** | $215 | starts without Linux, sees fast motion without bending it, has CAN and a charger. 27 pictures a second in a test by a professor [6] |
| A camera on one network cable | **reCamera 2002 HQ PoE** | $109.90 | the lens can be changed. As it comes it is sharp from about 40 to 70 cm only [16]. Outdoors or in dust: OAK-1 W PoE with IP67, $429 |

Prices on 2026-12-29 at the makers' shops, the MaixCAM-Pro at a distributor and the AI Camera on 2026-12-24, without shipping. Every model with its figures, speed and traps: [smart cameras](../components/sensors/smart-camera.md).
What to take is this wiki's own judgement, from the makers' pages and other people's tests. Nobody here has had these cameras on the bench.

## What decides it

1. **What is on the other end of the wire?** An Arduino wants I2C or a serial port and a ready library. A Raspberry Pi takes USB or the network. This rules out half of them: the reCamera 2002w has no serial pins, and an OAK-1 on USB needs a computer on its cable.
2. **Ready skill or your own thing?** Faces, hands, lines and tags are ready in the HUSKYLENS 2. For "a ripe tomato" you need about 40 pictures of each kind at least [7], and a day.
3. **How large is the thing in the picture?** See the next part. This decides more than the pictures a second.
4. **Must the pictures stay in the house?** The easy ways to train send them to Seeed, Sipeed or Roboflow. The HUSKYLENS 2 takes a network that you trained on your own PC, and nothing leaves it [8].
5. **Will you sell it?** Then look at the licence of the network before the camera. See below.

## Small networks see only near things

The smallest cameras reach their speed with 192 x 192 pixels, or even 96 x 96. With the lens of the OpenMV N6 a person 5 m away, 0.5 m wide, is then **14 pixels** wide; with 640 pixels across it would be 47 (both computed, [with this calculator](../concepts/what-a-camera-sees.md)). So:

- **At arm's length,** such as sorting on a table, 192 or 320 pixels are enough for most things.
- **Across a room** take one that runs 640 x 640: reCamera, AI Camera, OAK-1, MaixCAM2.
- **"TOPS" do not tell you this.** A HUSKYLENS 2 has 6 on paper and a reCamera 1. The maker of the HUSKYLENS chip gives no such number, and we found no measured speed of that camera ([more](../components/sensors/smart-camera.md#how-many-pictures-a-second)).

## One pick at a time

**With an Arduino or ESP32.** The first HUSKYLENS tells by I2C or a serial wire where the line or the red block is. It runs on 3.3 to 5 V. At 3.3 V it draws 320 mA [18], much for the small regulator of an ESP32 board, so feed it from the 5 V pin. It is the cheapest way to a robot that sees, and it is still sold. Hiwonder's WonderCam does much the same for more money. Take it if your kit is by Hiwonder.
**Yahboom's K210 and K230 modules** ($49.99 and $89) are the same idea for people who want to write MicroPython themselves: cameras with a touch screen and a long course, and only a serial wire to the Arduino. With the K230 you pay the price of a HUSKYLENS 2 and get Wi-Fi, but no library for Arduino.
The Grove board learns one thing of yours, and Seeed has a library for the XIAO boards and Arduino. Its camera is a loose board on a flat cable, so print a holder.

**For a class.** The HUSKYLENS 2 has room to grow: from a tag to hands and poses, and later a network that the pupils train on a PC. Three things before the first lesson: firmware 1.4.2, a USB supply for each one, and a rule about faces.
Recognising *who* somebody is needs a yes from each of them. "There is a face" does not. A smaller purse takes the first HUSKYLENS, in the same lessons.

**A detector of your own.** Train YOLO11n on a PC, load the ONNX file into the reCamera's web page, and Seeed's server turns it into what the chip wants. Export with `opset=17` and a fixed size, and give the camera internet for that time [17]. On the robot it hangs on USB, and its answer comes by MQTT or WebSocket. Its three boards hold each other only by plugs, so protect it from hard knocks.
Battery small, robot light? The OpenMV AE3 ($150) weighs 8 g, takes 0.3 W and made 17 pictures a second in the same professor's test [9].

**A product.** The N6 has no Linux that needs updates and starts without an SD card, answers 1.5 s after power-on by its maker's word, and has papers for FCC, CE and RoHS [10]. OpenMV still builds the camera before it for large orders [11]. The CE paper is for the camera, not for your robot:
[what a robot must meet](what-a-robot-must-meet-before-it-is-sold.md). Small networks are its limit. For large ones, or 4K, an OAK 4 S ($949) replaces the computer too.

**On one network cable.** The HQ PoE wants 48 V [14], and a robot on batteries seldom has that. So this is for a camera **beside** the robot: over the table, at the dock, on the cell. On the robot itself take USB. A fixed camera that must talk to a PLC over Modbus is the RS485 Vision AI Camera, $39. It wants 12 V or 5 V, not the 24 V of a control cabinet.

**Teams of the FIRST Tech Challenge** take a Limelight 3A, $189: it knows the field and its tags, and speaks to the team's software. For other robots it is dear, because it has no chip for networks.

## What never to expect

- **Depth.** One eye does not measure distance. It can guess it from the size of a thing that it knows, or read it from a tag. The AE3 has a distance sensor beside its lens: 8 x 8 zones, up to 4 m. For real depth: [Choose a lidar and a depth camera](choose-a-lidar-and-a-depth-camera.md).
- **To follow one person outdoors.** People cross, turn round, walk into the sun. The camera says "a person" again, and not that it is another one. We found no test in which one of these did it. Indoors, near and with one person, it is a fine project.
- **Safety.** A network that misses one picture of twenty is good at its job, and no brake. What stops the robot is a [bumper](../components/sensors/touch-sensor.md) and [the rest of its safety](keep-a-small-driving-robot-safe.md).
- **Your lamp is their lamp.** In the dark and against a window most of them fail. Try the network in the room where the robot will work, with pictures from that room.
- **A conversation.** Boxes that promise language models run very small ones. For a robot that talks: [Give a robot a voice](give-a-robot-a-voice.md).

## The licence of the network

Most of these cameras show YOLO first; the person detector that OpenMV ships is one too [15]. Ultralytics' YOLO is AGPL-3.0, and so are the networks that you train with it: whoever sells a closed product needs a paid licence, on a camera as on a PC. Seeed writes that the reCamera has none [12].
Ways out: a paid licence, an open product, or another family of networks that converts for the chip. [YOLO and its free relatives](../robot-learning/models/yolo.md).

## When the answer changes

- **It must know the distance to each thing:** an [OAK-D](../components/sensors/luxonis-oak-d.md), the same idea with three eyes.
- **It should turn after what it sees:** the reCamera Gimbal, $209.90, has the motors already.
- **It should run fast and also hear:** the reCamera Pro, $299.90, with 50 pictures a second in the test its shop links to [13]. At that price look at a [Jetson](choose-a-robot-computer.md) too: its kit costs $100 more, without a camera, and does everything else as well.
- **You like Sipeed's software:** the MaixCAM2 is the fastest small one by its maker's word, 113 pictures a second for the network alone. We found it only on AliExpress, and no price without a login.
- **You want to learn how it works inside:** OpenMV, or an ESP32 with a camera. A finished sensor teaches you its menu.

## Sources

1. [Ultralytics docs: YOLO on NVIDIA Jetson, with measurements](https://docs.ultralytics.com/guides/nvidia-jetson/), accessed 2026-12-29
2. [Ultralytics docs: YOLO on a Raspberry Pi, with measurements](https://docs.ultralytics.com/guides/raspberry-pi/), accessed 2026-12-29
3. [Ultralytics docs: YOLO on the IMX500 of the AI Camera, with measurements](https://docs.ultralytics.com/integrations/sony-imx500/), accessed 2026-12-29
4. [Hackster: vision boards with a microcontroller compared, 2024](https://hackster.io/limengdu0117/2024-mcu-ai-vision-boards-performance-comparison-998505), accessed 2026-12-29
5. [Seeed Studio wiki: YOLO11n on the reCamera](https://wiki.seeedstudio.com/recamera_benchmarking/), accessed 2026-12-29
6. [Derek Molloy: the OpenMV N6, a MicroPython camera with a real NPU](https://derekmolloy.ie/the-openmv-n6-a-micropython-camera-with-a-real-npu/), accessed 2026-12-29
7. [Seeed Studio wiki: train a classifier with SenseCraft AI](https://wiki.seeedstudio.com/sensecraft-ai/tutorials/sensecraft-ai-training-classification/), accessed 2026-12-29
8. [DFRobot wiki: a model of your own on the HUSKYLENS 2](https://wiki.dfrobot.com/sen0638/docs/22604), accessed 2026-12-29
9. [Derek Molloy: the OpenMV AE3](https://www.derekmolloy.ie/the-openmv-ae3-a-time-of-flight-doorman-for-the-npu/), accessed 2026-12-29
10. [OpenMV: N6](https://openmv.io/products/openmv-n6), accessed 2026-12-29
11. [OpenMV: H7 Plus, no longer made](https://openmv.io/products/openmv-cam-h7-plus), accessed 2026-12-29
12. [Seeed Studio: reCamera 2002w](https://www.seeedstudio.com/reCamera-2002w-8GB-p-6250.html), accessed 2026-12-29
13. [reCamera Pro, benchmark of its networks](https://github.com/yyling0101-a11y/reCamera-pro-benchmark), accessed 2026-12-29
14. [Seeed Studio wiki: questions on the reCamera 2002](https://wiki.seeedstudio.com/recamera_basic_qa/), accessed 2026-12-29
15. [OpenMV documentation](https://docs.openmv.io/), accessed 2026-12-29
16. [Seeed Studio wiki: reCamera HQ PoE, hardware](https://wiki.seeedstudio.com/reCamera_hq_poe_hardware_and_specs/), accessed 2026-12-29
17. [Seeed Studio wiki: convert a model on the reCamera's web page](https://wiki.seeedstudio.com/recamera_model_export_online/), accessed 2026-12-29
18. [DFRobot: HUSKYLENS](https://www.dfrobot.com/product-1922.html), accessed 2026-12-29
