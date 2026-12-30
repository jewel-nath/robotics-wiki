---
type: guide
name: Choose the brain of a small walking robot
summary: "An ESP32-S3 alone, with a small Linux computer beside it, or Linux alone for a robot dog under about 3 kg: what a learned walk costs on the chip, why the loop of 50 steps a second must not go over Wi-Fi, and what a computer takes from the battery."
tags: [esp32, raspberry-pi, edge-ai, micro-ros, sim-to-real, low-cost]
keywords: [robot-dog, quadruped, brain, esp32-s3, pi-zero-2-w, raspberry-pi-5, arduino-uno-q, walking-policy, onboard-inference, 50-hz, wifi-latency, real-time-thread, watchdog, power-per-kilogram]
question: What should compute the walk of a small robot, and what may stay on a PC?
options: [espressif-esp32-s3, raspberry-pi, micro-ros]
recommendation: "An ESP32-S3 alone for a dog under about 1 kg that shall walk, balance and get up: it runs a learned walk at 50 Hz with room to spare. A Raspberry Pi Zero 2 W when you want Python and Linux on board, a Pi 5 for a camera or twelve STS3215 in PWM mode. Never the balance loop over Wi-Fi."
evidence: researched
last_verified: 2026-12-30
---

# Choose the brain of a small walking robot

For a robot on legs of up to about 3 kg. For robots in general see [Choose a robot computer](choose-a-robot-computer.md) and [Choose an MCU and firmware stack](choose-an-mcu-and-firmware-stack.md); its joints are [a choice of their own](choose-the-joints-of-a-small-walking-robot.md).

## Short answer

| The robot | Take | Shown by |
|---|---|---|
| walks, balances and gets up, with small servos | **an [ESP32-S3](../components/microcontrollers/espressif-esp32-s3.md) alone** | [Mini Pupper 4](../robots/mini-pupper.md), [MiNI-Q](../robots/q8bot.md) |
| the same, and you want to program it in Python | [Raspberry Pi Zero 2 W](../components/computers/raspberry-pi.md), without a microcontroller | [Micro Dog](../robots/micro-dog.md), [Microban](../robots/microban.md), [Open Duck Mini](../robots/open-duck-mini.md) |
| closes the position loop of twelve STS3215 itself, or has a camera | Raspberry Pi 5 | [mcdog](../robots/mcdog.md), [OpenRoboticDog](../robots/openroboticdog.md) |
| walks and also sees, maps or talks | the ESP32-S3 for the legs, and a Linux board beside it, joined by a serial line | Mini Pupper 4P, with a Raspberry Pi 5 |
| walks by a gait that a PC works out | an ESP32-C3 and a radio, as a start only | [Q8bot](../robots/q8bot.md): 200 orders a second, and no answer to a push [1] |

**The rule behind it:** the smallest chip owns servos, motion sensor and safety. Everything that may hang sits above it.

## A learned walk is small

A walking network has 20,000 to 190,000 numbers. A step may take 20 ms.

- **On an ESP32-S3 a network of 128 by 128 takes 0.6 ms,** 3 % of the step, with the chip's vector instructions. Without them it takes about 4 ms, which still fits [2]. [All sizes that were measured](../components/microcontrollers/espressif-esp32-s3.md#a-small-network-on-the-chip).
- **The larger ones fit too.** Mini Pupper 4 gets up with a network of 512, 256 and 128, in a task of its own below that of the servos. While it runs, voice and music are off [3].
- **So the chip does not limit the walk.** The same robot reaches 0.64 to 0.85 of the speed that its simulator promises, by its maker's test [4]. With a Raspberry Pi 5 on the longer body it is 0.69 to 0.91 ([where](../robots/mini-pupper.md)). What is missing is in the servos and in the model.
- **What does not fit:** pictures. A small detector takes half a second on the S3 [5]. For a camera take a board with Linux, or [a camera that thinks](choose-a-camera-that-thinks.md).
- **What nobody has shown:** an S3 that closes the position loop of twelve STS3215 in PWM mode. The three dogs that need this loop have Linux. By the sum it should do so more than 400 times a second, since [no USB lies between](../concepts/how-fast-a-bus-is.md#what-others-measured).

## Not over Wi-Fi

Many a plan says: a cheap chip on the robot, the network on the PC. For the walk itself this fails, and the middle value hides it.

| Measured by others | In the middle | The slowest twentieth takes | At worst |
|---|---|---|---|
| An order from a PC to an ESP32-S3, micro-ROS, a router of its own, 528 times [6] | 3.4 ms | 66 ms | 235 ms |
| A small message there and back, one ESP32, 50 a second [7] | 4.7 ms | 13 ms | 360 ms |
| The same, five ESP32 with 200 a second each [7] | 25 ms | 366 ms | 2,967 ms |

- **One message in about forty needs more than the 20 ms** of a step, even with one robot alone (computed from [7]). A walking robot gets fifty a second.
- **We found nobody who runs a balancing walk over Wi-Fi and gives its delay.** MiNI-Q's authors write that no wireless link is in their control path [2]. Mini Pupper 4 can even switch its radio off for a run [3].
- **What may go over the air:** wishes ("0.1 m/s ahead"), the log, a new network, a map. The robot stops by itself when no wish has come for a moment: Mini Pupper 4 waits 2 s [3].
- **It can work for driving.** The car in the first line drove by a network on the PC at 0.15 m/s, because the fast loop and a watchdog were on board [6]. A car that waits stands still; a dog that waits falls.

## What the computer takes from the battery

One maker sells the same legs with three brains. The power is computed from its battery and its running times, so it holds for its way of walking [8]:

| Brain | Robot | Battery | Runs | Whole robot |
|---|---|---|---|---|
| ESP32-S3 | 0.41 kg | 7.2 Wh | about 45 minutes | 10 W |
| Arduino UNO Q | 0.42 kg | 7.2 Wh | about 30 minutes | 14 W |
| Raspberry Pi 5, longer body, larger pack | 0.63 kg | 38 Wh | about 120 minutes | 19 W |

- **Plan 20 to 30 W for each kilogram** of a small walking robot, [from four dogs](../concepts/battery-run-time-and-peak-current.md#a-walking-robot).
- **In a dog of 0.4 kg the computer is a large part.** In one of 1.5 kg it is a small one, and then the comfort of Linux is cheap.

## Traps

- **Linux is late without a word.** On mcdog's Raspberry Pi 5 one round of the servo loop took 511 ms, until it got a real-time thread; then the slowest took 6 to 13 ms [9].
- **A motion sensor on I2C beside working servos** can fall silent, and one that lost its power can go on giving old values: [the traps](../components/sensors/imu.md#traps).
- **The robot restarts and jumps up.** After a reset it must stay limp, read where its joints are, and rise slowly.
- **A wrong file is a violent file.** Put test inputs with the right answers into the file of the network. The robot computes them first and gives the motors no power when it differs. Mini Pupper 4 does this [3].
- **Two brains, two clocks.** When a Linux board sends joint targets over the serial line, the microcontroller must hold or fold the legs when the line falls silent.

## When the answer changes

- **It weighs more than about 3 kg or has brushless joints:** a Raspberry Pi 5 and [CAN](../components/communication/can.md#twelve-motors-on-one-bus), as [Pupper v3](../robots/pupper-v3.md).
- **It must be a ROS 2 robot:** [micro-ROS](../software/firmware/micro-ros.md) on the ESP32-S3 for wishes and measurements, never for the joint targets of a walk. [HyperDog](../robots/hyperdog.md) shows micro-ROS on a leg, over a wire.
- **The walk needs to see the ground:** then a network with a depth picture runs beside it, and the S3 is too small.

<!-- papers:start -->
## Papers

- **[Around the World](../papers/small-walkers.md#around-the-world),** 2026: Fit stiffness, damping, friction and rotor inertia on one leg in a stand, train with that, and run a network of 128 by 128 on an ESP32-S3: it takes 0.6 ms.
<!-- papers:end -->

## Sources

1. [Q8bot paper, on software and control](https://arxiv.org/abs/2508.01149), accessed 2026-12-30
2. [Around the World paper, section IV-C and table V](https://arxiv.org/abs/2610.02728), accessed 2026-12-30
3. [minipupper-4-mcu: policies on the robot, docs/RL.md](https://github.com/mangdangroboticsclub/minipupper-4-mcu/blob/0a36d62/docs/RL.md), accessed 2026-12-30
4. [mini_pupper_4_rl: what was measured on the short robot](https://github.com/mangdangroboticsclub/mini_pupper_4_rl/blob/main/mp4_rl/skills/getup/docs/ROBOT_SKU1.md), accessed 2026-12-30
5. [Espressif: ESP-NN, measured models](https://github.com/espressif/esp-nn), accessed 2026-12-30
6. [A hardware-partitioned micro-ROS mini-vehicle, table II](https://arxiv.org/abs/2610.15966), accessed 2026-12-30
7. [Macedo: micro-ROS against MQTT on ESP32, every measured time](https://github.com/RicardoMacedo-prj/microros-mqtt-esp32-benchmark/tree/fa525c0), accessed 2026-12-30; the shares are computed from its file
8. [CNX Software: Mini Pupper 4, 4Q and 4P](https://www.cnx-software.com/2026/12/21/mini-pupper-4-a-12-dof-robot-dog-with-esp32-s3-arduino-uno-q-or-raspberry-pi-5/), accessed 2026-12-30
9. [mcdog: sim-to-real, the PWM controller and its timing](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/sim2real.md), accessed 2026-12-30
