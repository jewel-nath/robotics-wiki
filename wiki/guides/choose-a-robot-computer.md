---
type: guide
name: Choose a robot computer
summary: What should think on the robot and what on a PC beside it - a microcontroller alone, a Raspberry Pi 5, a board with a Rockchip or Qualcomm chip, a Jetson, a mini PC - decided by the software that must run on board, memory, power and the prices of late 2026.
tags: [nav2, ros2, edge-ai, jetson, esp32, raspberry-pi]
keywords: [walking-robot, robot-dog, robot-computer, orin-nano, orin-nx, agx-thor, t3000, t2000, orin-nano-2, dgx-spark, mini-pc, lattepanda, rockchip, qualcomm, ventuno-q, nanopi-m5, rdk-s100, without-nvidia, ai-hat, hailo, deepx, on-board, off-board, policy-inference, memory, power]
question: Which computer should my robot carry?
options: [raspberry-pi, nvidia-jetson-orin, seeed-recomputer, seeed-recomputer-without-nvidia, rockchip-boards, qualcomm-boards, d-robotics-rdk, ai-accelerator, jetson-carrier-board, mini-pc, lattepanda, espressif-esp32-s3]
recommendation: "No computer on board for a small teaching robot: an ESP32-S3 and a PC over WiFi. A Raspberry Pi 5 with 8 GB for ROS 2, a lidar and Nav2, or 4 GB as the link between arms, cameras and a PC. A LattePanda IOTA for the same with more speed, straight from a 12 V battery. A NanoPi M5, or a box with a Rockchip or Hailo chip, when only a ready-made detector must run on board. With motors on CAN too, the same computer and a USB-CAN adapter. A Jetson for every other network: an Orin Nano Super for one, an Orin NX 16 GB for several at once."
evidence: researched
last_verified: 2026-12-30
---

# Choose a robot computer

Prices moved a lot in 2026: memory became scarce, so Raspberry Pi and NVIDIA both raised them. Read a parts list from before July 2026 with
care.

## Short answer

| What runs on the robot | Take | Price | Draws |
|---|---|---|---|
| Motors, sensors, a link to a PC | [ESP32-S3](../components/microcontrollers/espressif-esp32-s3.md) with [micro-ROS](../software/firmware/micro-ros.md), no computer | $20 | under 1 W |
| A small walking robot with a learned walk | the same ESP32-S3 alone, or a [Raspberry Pi Zero 2 W](../components/computers/raspberry-pi.md) when you want Linux: [how to choose](choose-the-brain-of-a-small-walking-robot.md) | $20 for the board | the board under 1 W |
| Servo arms and cameras for LeRobot; the policy runs on a PC | [Raspberry Pi 5](../components/computers/raspberry-pi.md), 4 GB | $110 | 4 W alone, up to 25 W with its USB devices [3] |
| ROS 2 with a 2D lidar, SLAM and Nav2 | Raspberry Pi 5, 8 GB | $175 | the same |
| The same with more speed, straight from a 12 V battery | [LattePanda IOTA](../components/computers/lattepanda.md), 8 or 16 GB, an Intel N150 with a microcontroller on the board | $339, $459 [21], without cooler and Wi-Fi | 5 to 20 W [22] |
| The same with a depth camera, MoveIt and logging | a [mini PC](../components/computers/mini-pc.md) with an Intel or AMD chip; without room for its box and its 19 V a LattePanda Sigma | from $429 [4], without memory and SSD; $709 [21] with 16 GB, without SSD | 15 to 60 W; the Sigma 80 to 90 W for a moment |
| The same as with the lidar, and a ready-made detector | a [NanoPi M5](../components/computers/rockchip-boards.md) with 8 GB, a Rockchip RK3576 with ROS 2 Jazzy; with a case and a fan the [reComputer RK3576](../components/computers/seeed-recomputer-without-nvidia.md), where Jazzy runs only in a container. The way with the most guides and spare parts: a [Raspberry Pi 5](../components/computers/raspberry-pi.md) with 8 GB and an [AI HAT+](../components/computers/ai-accelerator.md) of 13 TOPS | $139 [23]; $179 in a sale, else $199 [20]; the Pi with the HAT $252 (175 + 77) | not published |
| The same, and motors on CAN | that Raspberry Pi 5 with its HAT and a [USB-CAN adapter](../components/communication/can.md) that Linux knows. All on one board: an [RDK X5](../components/computers/d-robotics-rdk.md) with 8 GB, but only ROS 2 Humble; or an [Arduino VENTUNO Q](../components/computers/qualcomm-boards.md) with 16 GB and a real-time microcontroller, whose software is young and some of whose boards are faulty | $291 with the adapter for $39 (computed); the X5 $190 [28]; the VENTUNO Q $399 [24] | the Pi and the X5 want 5 V at 5 A; the VENTUNO Q draws 7 to 10 W, peaks to 33 W [25] |
| One network on board that wants CUDA: a ZED camera, ACT, one of your own | [Jetson Orin Nano Super](../components/computers/nvidia-jetson-orin.md) | $399 [1] | 7 to 25 W |
| Several at once: visual SLAM, Nav2, a depth network, a small policy | Jetson Orin NX 16 GB, in a [ready box](../components/computers/seeed-recomputer.md): a reComputer Super J4012 for 4 cells, a Robotics J4012 for 7 to 12 cells and motors on CAN | $1,449, $1,599 [2] | 10 to 40 W |
| A vision-language policy on board | Jetson AGX Orin 64 GB or Thor | $3,499, $5,499 [1] | 15 to 130 W |

**Which box for your battery and your cameras:** [Seeed reComputer](../components/computers/seeed-recomputer.md). The common 24 V pack of 6 lithium-ion cells fits none of its small boxes with a Jetson, but several of those
[without NVIDIA](../components/computers/seeed-recomputer-without-nvidia.md): enough for motors, Nav2 and a detector, and perhaps weeks of work for a network with unusual layers.

**Only one thing to recognise?** A camera with a processor of its own does that beside an ESP32 or a small Raspberry Pi: [Choose a camera that thinks](choose-a-camera-that-thinks.md).

## Without NVIDIA: when it is better, when it costs weeks

Our own judgement, from the pages named. **The question is not how many TOPS, but whether your network exists ready made for that chip.**

| Your robot | Take | Why |
|---|---|---|
| has no network on board | **no Jetson** | its graphics chip would sleep. A Pi 5, or for MoveIt and large maps a [Radxa Dragon Q8B](../components/computers/qualcomm-boards.md) for $209 [26], 3.2 times as fast (computed from one tester's Geekbench 6). An SSD and a heat sink with a fan come on top, and its ROS 2 is Lyrical |
| finds people, things or poses with a YOLO | **a board without NVIDIA** | the networks and examples are there for Rockchip, Qualcomm, D-Robotics and Hailo. YOLOv8s makes about 40 pictures a second on one core of a Rockchip chip, [measured by Rockchip](../components/computers/seeed-recomputer-without-nvidia.md#which-networks-run) |
| the same, and drives motors on CAN | **the same board and a USB-CAN adapter** | the usual way: it works beside every detector, and the adapter goes with you to the next computer. With CAN on the board: an RDK X5, which Linux drives itself, but Humble; or a VENTUNO Q, straight from 4 or 5 cells and with a real-time chip. We found nobody who shows motors on the VENTUNO's bus yet, so try your motor first |
| runs ACT or SmolVLA on one or two small arms | **a Jetson.** Without NVIDIA an [RDK S100](../components/computers/d-robotics-rdk.md) for ACT, or a [VENTUNO Q](../components/computers/qualcomm-boards.md#robot-policies) | the S100 has its maker's guide for ACT, but costs $499 [27], and ROS 2 is Humble, which ends in May 2027. On the VENTUNO Q one builder runs SmolVLA on an SO-101 arm [29], about 0.9 s a pass [30], and Qualcomm gives 14 ms for ACT [31] |
| runs a network of your own, or one from a new paper | **a Jetson: here the others cost weeks** | each network is translated on a PC, layer by layer, and made to count with small numbers. One unknown layer stops you |
| uses a ZED camera, Isaac ROS, GR00T, cuRobo, anything with CUDA | **only a Jetson** | it does not start elsewhere |

**You have the computer already?** A chip on a HAT, in the M.2 slot or on USB adds a detector: [which one for a Raspberry Pi 5, a Rockchip board or a PC, and when none](../components/computers/ai-accelerator.md#which-one-or-none). It never adds CUDA. A Raspberry Pi 5 with 8 GB and the AI HAT+ 2 cost $375 together (175 + 200),
$24 less than an Orin Nano Super.

**Before you buy one, read three things on its page:** which Ubuntu its maker has *today*, because that decides which ROS 2 installs; whether the chip for networks works with that very system; and which CSI camera it knows, often only one or two.
Small makers sell out: on 2026-12-30 Radxa's partner shop had most of its boards no more, and others asked two to three times the old price. An AMD Kria KR260 is for people who design logic for an FPGA, not a faster computer.

## Wait for the new Jetsons?

NVIDIA has announced three modules. On 2026-12-29 none can be bought, and none has a price. Whether to wait is our own judgement.

| Module | Memory | When | Wait for it? |
|---|---|---|---|
| **T3000** | 32 GB | first quarter of 2027 [15] | Yes, if a large policy must run on a robot that you finish in the second half of 2027 or later. About half the power of a T5000, but in NVIDIA's own test 1.7 times as slow (computed from [19]). Until then develop on a Thor kit: it can act as a T3000 [15] |
| **T2000** | 16 GB | first quarter of 2027 [15] | No. Its power and its size are not published. Whoever needs 16 GB now takes an Orin NX |
| **Orin Nano 2** | 8 GB | first half of 2027 [16] | Only if an Orin Nano is too slow for you. NVIDIA promises twice the speed, but the memory stays at 8 GB |

**The dates are when a module comes, not a robot computer.** It also needs a [carrier board](../components/computers/jetson-carrier-board.md). For the T3000 and T2000 NVIDIA offers no kit so far: it points to the Thor kit [15].
Every Jetson, new and old, with what replaces it: [the table](../components/computers/nvidia-jetson-orin.md#every-module-in-one-look).

## On the robot or beside it?

**Keep on board what must work when the network does not:** motor control, watchdogs, the emergency stop, obstacle avoidance. **Everything
slow may live on a PC:** training, large policies, map building, the user interface.

- **A PC with a graphics card beats every Jetson for the money.** Over a good 5 GHz WiFi a policy that sends a short plan of movements at a time
  works well from outside the robot. A cable is better.
- **A DGX Spark is no faster PC.** NVIDIA's box for the desk costs $6,950 [17] and has 128 GB for very large models. For GR00T with TensorRT it needs 117 ms, a server's graphics card (L40) 35 ms and a Thor kit 77 ms, measured by NVIDIA [18].
  Buy it for a large language model beside the robot, not to run or train a small policy ([more](../components/computers/nvidia-jetson-orin.md#dgx-spark-the-box-beside-the-robot)).
- **Test the bad case.** Switch the WiFi off while the robot drives. It must stop within half a second.
- **The stop belongs into the smallest chip.** Of eight robots with wheels and an arm whose code we read, only two stop their wheels in the motor controller's own program when the computer is dead: Hello Robot's Stretch 1 to 3 after 1 s, and
  [MOSS](../robots/moss.md) after 0.3 s. The others count on a program on the computer, which hangs with it.
- **Pictures over WiFi:** 640 x 480 at 30 a second is 221 Mbit/s raw and about 26 Mbit/s as JPEG of quality 90 (computed, the second from six photos; a [LeKiwi](../robots/lekiwi.md) sent three cameras in 32 [12]). Two or three cameras fit into a good 5 GHz link, not into
  2.4 GHz with an ESP32. A Raspberry Pi 5 and an Orin Nano have no chip for H.264: their processor does it.
- **Delay, from lens to screen,** is 110 to 230 ms in published teleoperation, half of it or more in the camera and its USB [13][14]. People drive worse from about 200 ms on.
- **A room full of robots shares the air.** Ten robots that send pictures at once need cables or an access point of their own.

## What decides it

- **Memory first.** On a Jetson the processor and the graphics chip share it. A stereo camera's network, a map and a policy together do not fit
  into 8 GB; MABEL's makers tell owners of an Orin Nano to leave its depth camera out ([MABEL](../robots/mabel.md)).
- **How the network was compiled counts as much as the board:** SmolVLA takes 0.12 s or 0.77 s on the same Orin Nano. [The table](#how-fast-a-learned-policy-runs) has the measured figures.
- **The battery.** Each board takes its own range of volts, and few take a 24 V pack both full and empty: [the table](../components/computers/seeed-recomputer.md#which-battery), and [that of the LattePandas](../components/computers/lattepanda.md#which-battery).
- **Power.** A robot that runs three hours on 300 Wh loses more than half an hour to a computer that draws 25 W more (computed).
- **Plugs.** Count what must go in at once: two wrist cameras, a depth camera, a lidar, two arm adapters. Then look how many USB
  controllers the board has, not how many sockets.
- **Ubuntu.** ROS 2 Jazzy wants Ubuntu 24.04. A Pi 5, a mini PC, a NanoPi M5, a VENTUNO Q and any Orin or Thor with JetPack 7.2 have it. An old Xavier, TX2 or Nano never gets it:
  [which JetPack runs where](../components/computers/nvidia-jetson-orin.md#which-jetpack-which-ros-2).

## How fast a learned policy runs

One pass makes a **chunk** of 30 to 100 movements, enough for 1 to 3 seconds of motion. So a pass may take some tenths of a second if the next one is started in time. Milliseconds for one pass, measured by those named:

| Policy | Raspberry Pi 5, its processor [5] | Orin Nano Super, compiled with TensorRT; plain PyTorch [6] | Its memory there | AGX Orin, plain; TensorRT [7] | Laptop, RTX 4060, plain [8] |
|---|---|---|---|---|---|
| [ACT](../robot-learning/policies/act.md) | **920** | 25; 48 | 0.4 to 1.4 GB | | |
| [Diffusion Policy](../robot-learning/policies/diffusion-policy.md), 10 steps | 5,080 | | | | 212 |
| [SmolVLA](../robot-learning/models/smolvla.md) | 8,190 | **120; 765** | 1.1 to 3.1 GB | 986; 114 | 685 |
| [GR00T](../robot-learning/models/gr00t.md) N1.7 | | 215; does not fit | 5.3 GB | | |
| [pi0.5](../robot-learning/models/pi0.md) | | 450; does not fit | 5.5 GB | | |

- **ACT runs even on a Raspberry Pi 5,** with a special program and a chunk of 100 movements, about one pass a second. With small numbers (int8) 0.4 s after the board has warmed up (computed from [5]). Everything larger needs a graphics chip.
- **An Orin Nano runs ACT and SmolVLA beside ROS 2.** GR00T and pi0.5 fit only alone: they leave less than 3 GB for system, cameras and navigation. We found nobody who has measured both together.
- **Two arms, three cameras, ACT, 8 GB:** 114 ms plain, 18 ms at half precision, 13 ms with int8, and 18 to 19 successes of 20 with each [9]. So the slowest was good enough for that task.
- **On an added AI chip** next to nothing: one builder runs half of an ACT on a Hailo-10H and the rest on the Raspberry Pi's processor, and Axera shows SmolVLA on a board with its own chip. Neither gives a speed ([more](../components/computers/ai-accelerator.md#what-runs-on-them)).
- **On Qualcomm's chips** they do run: SmolVLA in about 0.9 s on a VENTUNO Q, measured by the makers of the free program vla.cpp [30], ACT in 14 ms on the same chip, measured by Qualcomm [31]. pi0.5 took 1.1 s for 50 movements on Qualcomm's own IQ-9075 kit [32].
- **On D-Robotics' chips** ACT runs, by the maker's own measurement: 46 ms for two arms on an [RDK S100](../components/computers/d-robotics-rdk.md), or on the faster S100P, for its page is not clear; 6 ms for one arm with one camera on an S600, which also runs pi0.
- The Orin Nano was at its highest power with fixed clocks [6]. In a closed body on a battery it is slower.

**Navigation on a Raspberry Pi 5:** [Nav2](../software/navigation/nav2.md)'s DWB controller at 20 Hz took 44 % of one core and still missed 5 to 7 % of its turns, with mapping beside it (measured by one team, robot simulated [10]). Plan 10 Hz, and a small batch for MPPI.

**Cameras on USB:** say `MJPG`. A camera of 640 x 480 at 30 pictures a second sends 147 Mbit/s without it and 9 with it; three of them on a [LeKiwi](../robots/lekiwi.md) fell to 16 to 19 pictures and then held 30 (measured by its builder [11]). LeRobot does not set it for you.

**Talking:** a Raspberry Pi 5 with 8 GB answers in about 3 s, and the language model keeps the processor busy for that time. With a PC, or on the largest Jetson, it is about a second: [Give a robot a voice](give-a-robot-a-voice.md).

## Traps

- **Price lists from early 2026.** A Raspberry Pi 5 with 16 GB cost $120 in January 2025 and costs $385 now; an Orin Nano kit went from $249
  to $399 on 22 July 2026. Sources are on the parts' pages.
- **Buying the computer first.** Run your software on a PC, look at the memory and the load it uses, then choose.
- **The robot reboots when it lifts something.** The computer shares a supply with the motors. Give it its own
  [converter](../components/power/voltage-converter.md):
  [Size the power and the emergency stop](size-the-power-and-the-emergency-stop.md).
- **WiFi through a metal body.** Put the antenna outside.

## When the answer changes

- **A classroom:** ESP32 robots and the pupils' laptops. [ROSMO](../robots/rosmo.md) and [Makerspet](../robots/makerspet.md) do it that way.
- **Outdoors or without any network:** everything on board, so one class higher.
- **You sell it:** NVIDIA's kits are not for products. Plan with a module and a [carrier board](../components/computers/jetson-carrier-board.md), or with an [industrial box](../components/computers/seeed-recomputer.md).
- **Microcontroller or not?** [Choose an MCU and firmware stack](choose-an-mcu-and-firmware-stack.md) answers that.

<!-- papers:start -->
## Papers

- **[vla.simd](../papers/policies.md#vlasimd),** 2026: Run a small policy such as ACT on the robot's own processor: with a program made for it, a Raspberry Pi 5 plans 100 movements in 0.9 s, or 0.4 s with int8.
<!-- papers:end -->

## Sources

1. [NVIDIA: Jetson FAQ, list prices](https://developer.nvidia.com/embedded/faq), accessed 2026-12-29
2. [Seeed: reComputer Super J4012](https://www.seeedstudio.com/reComputer-Super-J4012-p-6443.html) and [Robotics J4012](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), accessed 2026-12-29
3. [Raspberry Pi documentation: power supply](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#power-supply), accessed 2026-12-23
4. [ASUS: NUC 15 Pro, technical data and price](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-15-pro/techspec/), accessed 2026-12-24
5. [vla.simd: policies on processors, table II](https://arxiv.org/abs/2609.24274), accessed 2026-12-28
6. [PyTorch: robot policies with ExecuTorch and TensorRT on an Orin Nano (2026-11-24)](https://pytorch.org/blog/executorch-tensorrt-pytorch-robot-policies-at-nvidia-tensorrt-speed/), accessed 2026-12-28
7. [LiteVA paper](https://arxiv.org/abs/2612.07734), accessed 2026-12-28
8. [Policies on a laptop with an RTX 4060](https://arxiv.org/abs/2612.05650), accessed 2026-12-28
9. [Bimanual manipulation within an 8 GB budget, table III and the table of delays](https://arxiv.org/abs/2608.03938), accessed 2026-12-28
10. [rob_box: load of Nav2's controller on a Raspberry Pi 5, issue 5971](https://github.com/krikz/rob_box_project/issues/5971), accessed 2026-12-28
11. [X. Zuo: mobile manipulation with a LeKiwi](https://huggingface.co/blog/zuoxingdong/mobile-manipulation-lekiwi-pincopen), accessed 2026-12-28
12. [LeRobot issue 4087: LeKiwi's pictures over ZMQ, bandwidth and delay](https://github.com/huggingface/lerobot/issues/4087), accessed 2026-12-28
13. [robot_stream: MJPEG against WebRTC on an Orin Nano](https://discourse.openrobotics.org/t/60233), accessed 2026-12-28
14. [Transitive Robotics: where the delay of robot video comes from](https://discourse.openrobotics.org/t/54566), accessed 2026-12-28
15. [NVIDIA: T3000 and T2000 announced, 2026-07-15](https://blogs.nvidia.com/blog/jetson-thor-robotics-edge-ai-agent/), accessed 2026-12-29
16. [NVIDIA: Jetson Orin Nano 2 announced, 2026-08-25](https://nvidianews.nvidia.com/news/nvidia-announces-jetson-orin-nano-2-robotics-computer-to-redefine-entry-level-edge-ai), accessed 2026-12-29
17. [NVIDIA Marketplace: DGX Spark](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/dgx-spark/), accessed 2026-12-29
18. [NVIDIA Isaac GR00T: deployment guide, benchmark results](https://github.com/NVIDIA/Isaac-GR00T/blob/main/scripts/deployment/README.md), accessed 2026-12-29
19. [NVIDIA: Cosmos 3 Edge policy, speed on each Jetson](https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID), accessed 2026-12-29
20. [Seeed: reComputer RK3576-30](https://www.seeedstudio.com/reComputer-RK3576-30-p-6815.html), accessed 2026-12-29
21. [DFRobot: LattePanda IOTA, 8 GB](https://www.dfrobot.com/product-2989.html), [16 GB](https://www.dfrobot.com/product-2991.html) and [LattePanda Sigma, 16 GB](https://www.dfrobot.com/product-2671.html), accessed 2026-12-29
22. [Boiling Steam: LattePanda IOTA on Linux](https://boilingsteam.com/lattepanda-iota-sbc-review/), accessed 2026-12-29
23. [FriendlyElec: NanoPi M5, bare board with 8 GB](https://www.friendlyelec.com/index.php?route=product/product&path=69&product_id=309), accessed 2026-12-30
24. [Arduino: VENTUNO Q](https://store-usa.arduino.cc/products/ventuno-q), accessed 2026-12-30
25. [Arduino: VENTUNO Q data sheet, measured power at 12 V](https://github.com/arduino/docs-content/blob/main/content/hardware/ventuno/boards/ventuno-q/datasheet/en-datasheet.md), accessed 2026-12-30
26. [Arace: Radxa Dragon Q8B, 8 GB](https://arace.tech/products/radxa-dragon-q8b), accessed 2026-12-30
27. [DFRobot: RDK S100](https://www.dfrobot.com/product-3167.html), accessed 2026-12-30
28. [DFRobot: RDK X5, 8 GB](https://www.dfrobot.com/product-2944.html), accessed 2026-12-30
29. [D. Maslov: SmolVLA on a VENTUNO Q with an SO-101 arm (2026-11-22)](https://www.hackster.io/dmitrywat/run-vla-on-ventuno-q-bef924), accessed 2026-12-30
30. [vla.cpp: SmolVLA measured on the VENTUNO Q (2026-11-21)](https://github.com/VinRobotics/vla.cpp/pull/87), accessed 2026-12-30
31. [Qualcomm: ACT measured on its chips](https://huggingface.co/qualcomm/ACT), accessed 2026-12-30
32. [Qualcomm: pi0.5 on the IQ-9075 kit (2026-07-29)](https://dragonwingdocs.qualcomm.com/tutorials/pi05-vla-on-dragonwing-npu), accessed 2026-12-30
