---
type: concept
name: Delay from the policy to the motor
summary: How far the hand moves before the robot can answer to what its camera saw, how slowly it must go for that to be harmless, and how many steps a policy must plan ahead; with a calculator.
tags: [action-policy, vla, sim-to-real]
keywords: [latency, delay, reaction-time, inference-time, action-chunk, chunking, control-rate, policy, camera-delay, real-time, teleoperation, calculator]
area: learning
calculator: tools/calc/command_delay.py
prerequisites: []
related: [work-out-a-leg, how-fast-a-bus-is, act, diffusion-policy, sim-to-real, learn-edge-deployment]
evidence: researched
last_verified: 2026-12-30
---

# Delay from the policy to the motor

A robot always acts on the past. The picture is old when it arrives, the network thinks, the bus waits, the motor starts slowly. Meanwhile the hand goes on.

## The idea

Add up the delays in a row, and multiply by the speed of the hand: that is how far it moves **blind**. A cup that somebody pushes in that time is missed by as much.

A policy that gives many steps at once (an **action chunk**) hides the thinking: the arm follows the last plan while the next one is made. It moves smoothly, and is still blind. Smooth is not quick.

## The math

| Symbol | Is | Unit |
|---|---|---|
| p | pictures a second | Hz |
| t₁, t₂, t₃ | delay of the camera, of the thinking, of bus and motor | ms |
| v | speed of the hand | m/s |
| c | commands a second | Hz |
| e | error that you allow | mm |

```text
delay, at worst (ms)      = 1000 / p + t₁ + t₂ + t₃
moved blind (mm)          = v · delay
between commands (mm)     = 1000 · v / c
speed for the error (m/s) = e / delay
steps to cover            = (t₂ + 1000 / p) · c / 1000, rounded up
```

1000 / p is there because something may happen just after a picture and must wait for the next one. The sum is plain distance = speed × time.

## Worked example

A [Diffusion Policy](../robot-learning/policies/diffusion-policy.md) needs about 370 ms for one answer on an RTX 4090 [1]. 30 pictures a second, a hand at 0.2 m/s. For the camera we take 30 ms and for bus and motor 50 ms; both are assumed, not measured:

```bash
python tools/calc/command_delay.py --picture-rate 30 --picture-delay 30 --thinking 370 --motor-delay 50 --hand-speed 0.2 --command-rate 30
```

```text
picture rate      30 Hz
picture delay     30 ms
thinking          370 ms
motor delay       50 ms
hand speed        0.2 m/s
command rate      30 Hz
allowed error     5 mm  (assumed)

delay             483 ms
moved blind       96.7 mm
between commands  6.67 mm
speed for error   0.0103 m/s
steps to cover    13
```

**Ten centimetres blind.** Good for a cup that stands still, useless for one that rolls. With [ACT](../robot-learning/policies/act.md) and its 5 ms [1] it would be 24 mm, and then camera and motor are the larger part.

## What others measured

| Part | Time | Source |
|---|---|---|
| USB camera, from the thing to the screen, 30 pictures a second | 78 and 112 ms, middle values of two cameras | [USB cameras](../components/sensors/usb-camera.md#using-it) |
| Feetech STS3215, from the command to the first motion | 48 to 56 ms with P = 16, 40 to 50 ms with 32; halfway at about 70 ms | [why a servo arm sags](why-a-servo-arm-sags.md) |
| Reading and commanding six of them in one message each | 2 to 5 ms, computed | [how fast a bus is](how-fast-a-bus-is.md) |
| **An order from a PC to an ESP32-S3 over Wi-Fi,** micro-ROS, a router of its own on 2.4 GHz | 3.4 ms in the middle, **66 ms for the slowest twentieth, 235 ms at worst** | a small car, 528 pictures [2] |
| A picture of 320 x 240 from an ESP32 camera to the PC, the same way | 27 ms in the middle, 44 at worst | the same [2] |
| Small robot dog with servos at $8, from the order to the moved joint | 76 ms | Mini Pupper 2 [3] |
| Robot dog with bus servos behind a helper chip, to the first motion | about 46 ms | ROSpug [4] |
| Dog of 3 kg with brushless joints on CAN, from the order to the motor | 15.4 ms, always the same | [Pupper v3](../robots/pupper-v3.md) [5] |
| Metal dog, twelve motors on one CAN bus at 150 rounds a second | 20 to 60 ms | [MEVIUS](../robots/mevius.md) [6] |

So a small arm is blind for about 0.13 to 0.18 s even when the policy takes no time at all. The assumed 30 ms and 50 ms above are kind ones.

**A walking robot feels this most.** The makers of Pupper v3 found that a policy trained without the 15 ms swings to and fro on the robot [5]. Those of MEVIUS write that without the delay in the training the shaking would break the legs [6].

## In practice

- **Measure the whole way at once:** film the hand and a lamp with a phone at 240 pictures a second. Switch the lamp, let the program move at once, count the pictures between.
- **Keep the fast loop on the robot.** Over Wi-Fi the middle value looks harmless and the slowest twentieth is what a walking robot falls over. Send wishes over the air, such as "0.1 m/s ahead", and let the robot stop by itself when none comes. [The figures for micro-ROS](../software/firmware/micro-ros.md#how-late-over-wi-fi).
- **Then each part:** put the time of the picture, of the answer and of the first motion into the log.
- **Shorten the longest part first.** Often that is the camera's buffer, or [servos asked one by one](how-fast-a-bus-is.md), not the network.
- **Slow down near the thing.** Half the speed is half the error, and it costs nothing.
- **Train with the delay** that you measured, and more: [what research found](../papers/sim-to-real.md#delay-randomization).

**What the sum leaves out:** delays that vary, a hand that speeds up or brakes, and the way to a stop. It is **no safety distance**: standards count reaction, stopping and a person's reach differently, and a policy is no safety device. See
[arch-safety](../../skills/arch-safety/SKILL.md).

## Common mistakes

- **Only the network timed.** It is one of five delays.
- **The average quoted.** The slowest of a thousand rounds is the one that spills the cup.
- **30 commands a second taken for 30 reactions.** With a chunk of 50 steps the robot looks at the world far less often.
- **A camera that queues.** Always take the newest picture and throw the old ones away.

<!-- papers:start -->
## Papers

- **[Delay on a cheap dog](../papers/small-walkers.md#delay-on-a-cheap-dog),** 2026: When your servos answer late, train with that delay and a network that remembers; on the robot let a small model of each servo say where the joint is.
<!-- papers:end -->

## Sources

1. [Cadene and others: LeRobot, table 3 on the time that each policy needs](https://arxiv.org/html/2602.22818), accessed 2026-12-25
2. [A hardware-partitioned micro-ROS mini-vehicle, table II](https://arxiv.org/abs/2610.15966), accessed 2026-12-30
3. [Weddington and others: reinforcement learning on cost-constrained quadrupedal hardware](https://arxiv.org/abs/2607.26434), accessed 2026-12-30
4. [Parate and others: actuator latency on a low-cost robot dog](https://arxiv.org/abs/2612.01882), accessed 2026-12-30
5. [pupper-mjlab: the measured delay, latency.py](https://github.com/cs123-stanford/pupper-mjlab/blob/aa475e9/src/mjlab/tasks/pupper/mdp/latency.py), accessed 2026-12-30
6. [Kawaharazuka and others: MEVIUS, section II on the control](https://arxiv.org/abs/2409.14721), accessed 2026-12-30
