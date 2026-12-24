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
last_verified: 2026-12-23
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
- **A room full of robots shares the air.** Ten robots that send pictures at once need cables or an access point of their own.

## What decides it

- **Memory first.** On a Jetson the processor and the graphics chip share it. A stereo camera's network, a map and a policy together do not fit
  into 8 GB; MABEL's makers tell owners of an Orin Nano to leave its depth camera out ([MABEL](../robots/mabel.md)).
- **Measured, not promised:** on an Orin Nano at full power the makers of [XLeRobot-Pro](../robots/xlerobot-pro.md) timed one pass of ACT at
  0.10 s, Diffusion Policy at 0.54 s and SmolVLA at 1.0 s.
- **Power.** A robot that runs three hours on 300 Wh loses more than half an hour to a computer that draws 25 W more (computed).
- **Plugs.** Count what must go in at once: two wrist cameras, a depth camera, a lidar, two arm adapters. Then look how many USB
  controllers the board has, not how many sockets.
- **Ubuntu.** ROS 2 Jazzy wants Ubuntu 24.04. A Pi 5, a mini PC and any Orin or Thor with JetPack 7.2 have it.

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

## Sources

1. [NVIDIA: Jetson FAQ, list prices](https://developer.nvidia.com/embedded/faq), accessed 2026-12-23
2. [Seeed: reComputer Robotics J4012](https://www.seeedstudio.com/reComputer-Robotics-J4012-p-6505.html), accessed 2026-12-23
3. [Raspberry Pi documentation: power supply](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#power-supply), accessed 2026-12-23
4. [ASUS: NUC 15 Pro, technical data and price](https://www.asus.com/us/displays-desktops/nucs/nuc-kits/asus-nuc-15-pro/techspec/), accessed 2026-12-24
