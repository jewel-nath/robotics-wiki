---
type: guide
name: Choose a robot computer
summary: What should think on the robot and what on a PC beside it - a microcontroller alone, a Raspberry Pi 5, a Jetson, a mini PC - decided by the software that must run on board, memory, power and the prices of late 2026.
tags: [nav2, ros2, edge-ai, jetson, esp32, raspberry-pi]
keywords: [robot-computer, orin-nano, orin-nx, agx-thor, mini-pc, on-board, off-board, policy-inference, memory, power]
question: Which computer should my robot carry?
options: [raspberry-pi, nvidia-jetson-orin, mini-pc, espressif-esp32-s3]
recommendation: "No computer on board for a small teaching robot: an ESP32-S3 and a PC over WiFi. A Raspberry Pi 5 with 8 GB for ROS 2, a lidar and Nav2, or 4 GB as the link between arms, cameras and a PC. A Jetson only when a network must run on board: an Orin Nano Super for one, an Orin NX 16 GB for several at once."
evidence: researched
last_verified: 2026-12-28
---

# Choose a robot computer

Prices moved a lot in 2026: memory became scarce, so Raspberry Pi and NVIDIA both raised them. Read a parts list from before July 2026 with
care.

## Short answer

| What runs on the robot | Take | Price | Draws |
|---|---|---|---|
| Motors, sensors, a link to a PC | [ESP32-S3](../components/microcontrollers/espressif-esp32-s3.md) with [micro-ROS](../software/firmware/micro-ros.md), no computer | $20 | under 1 W |
| Servo arms and cameras for LeRobot; the policy runs on a PC | [Raspberry Pi 5](../components/computers/raspberry-pi.md), 4 GB | $110 | 4 W alone, up to 25 W with its USB devices [3] |
| ROS 2 with a 2D lidar, SLAM and Nav2 | Raspberry Pi 5, 8 GB | $175 | the same |
| The same with a depth camera, MoveIt and logging | a [mini PC](../components/computers/mini-pc.md) with an Intel or AMD chip | from $429 [4], without memory and SSD | 15 to 60 W |
| One network on board: a ZED camera, a detector, ACT | [Jetson Orin Nano Super](../components/computers/nvidia-jetson-orin.md) | $399 [1] | 7 to 25 W |
| Several at once: visual SLAM, Nav2, a depth network, a small policy | Jetson Orin NX 16 GB, in a ready box | $1,449 to $1,599 [2] | 10 to 40 W |
| A vision-language policy on board | Jetson AGX Orin 64 GB or Thor | $3,499, $5,499 [1] | 15 to 130 W |

## On the robot or beside it?

**Keep on board what must work when the network does not:** motor control, watchdogs, the emergency stop, obstacle avoidance. **Everything
slow may live on a PC:** training, large policies, map building, the user interface.

- **A PC with a graphics card beats every Jetson for the money.** Over a good 5 GHz WiFi a policy that sends a short plan of movements at a time
  works well from outside the robot. A cable is better.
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
- **Power.** A robot that runs three hours on 300 Wh loses more than half an hour to a computer that draws 25 W more (computed).
- **Plugs.** Count what must go in at once: two wrist cameras, a depth camera, a lidar, two arm adapters. Then look how many USB
  controllers the board has, not how many sockets.
- **Ubuntu.** ROS 2 Jazzy wants Ubuntu 24.04. A Pi 5, a mini PC and any Orin or Thor with JetPack 7.2 have it.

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
- **On a Hailo chip** we found no robot policy at all. It is made for finding things in pictures.
- The Orin Nano was at its highest power with fixed clocks [6]. In a closed body on a battery it is slower.

**Navigation on a Raspberry Pi 5:** [Nav2](../software/navigation/nav2.md)'s DWB controller at 20 Hz took 44 % of one core and still missed 5 to 7 % of its turns, with mapping beside it (measured by one team, robot simulated [10]). Plan 10 Hz, and a small batch for MPPI.

**Cameras on USB:** say `MJPG`. A camera of 640 x 480 at 30 pictures a second sends 147 Mbit/s without it and 9 with it; three of them on a [LeKiwi](../robots/lekiwi.md) fell to 16 to 19 pictures and then held 30 (measured by its builder [11]). LeRobot does not set it for you.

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
- **You sell it:** NVIDIA's kits are not for products. Plan with a module and a carrier board, or with an industrial box.
- **Microcontroller or not?** [Choose an MCU and firmware stack](choose-an-mcu-and-firmware-stack.md) answers that.

<!-- papers:start -->
## Papers

- **[vla.simd](../papers/policies.md#vlasimd),** 2026: Run a small policy such as ACT on the robot's own processor: with a program made for it, a Raspberry Pi 5 plans 100 movements in 0.9 s, or 0.4 s with int8.
<!-- papers:end -->

## Sources

1. [NVIDIA: Jetson FAQ, list prices](https://developer.nvidia.com/embedded/faq), accessed 2026-12-23
2. [Seeed: reComputer Robotics J4012](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), accessed 2026-12-23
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
