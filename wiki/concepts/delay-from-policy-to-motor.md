---
type: concept
name: Delay from the policy to the motor
summary: How far the hand moves before the robot can answer to what its camera saw, how slowly it must go for that to be harmless, and how many steps a policy must plan ahead; with a calculator.
tags: [action-policy, vla, sim-to-real]
keywords: [latency, delay, reaction-time, inference-time, action-chunk, chunking, control-rate, policy, camera-delay, real-time, teleoperation, calculator]
area: learning
calculator: tools/calc/command_delay.py
prerequisites: []
related: [how-fast-a-bus-is, act, diffusion-policy, sim-to-real, learn-edge-deployment]
evidence: researched
last_verified: 2026-12-25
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

So a small arm is blind for about 0.13 to 0.18 s even when the policy takes no time at all. The assumed 30 ms and 50 ms above are kind ones.

## In practice

- **Measure the whole way at once:** film the hand and a lamp with a phone at 240 pictures a second. Switch the lamp, let the program move at once, count the pictures between.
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

## Sources

1. [Cadene and others: LeRobot, table 3 on the time that each policy needs](https://arxiv.org/html/2602.22818), accessed 2026-12-25
