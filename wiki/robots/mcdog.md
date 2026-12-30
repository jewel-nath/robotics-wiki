---
type: robot
name: mcdog
summary: Open 1.55 kg quadruped on 12 Feetech STS3215 servos and a Raspberry Pi 5 that walks and gets up with policies trained in Isaac Lab; it drives the servos in PWM mode, which its measurements show to be far faster than position mode.
tags: [sim-to-real, isaac-sim, mujoco, raspberry-pi, ros2, 3d-printed]
keywords: [mcdog, quadruped, robot-dog, sts3215, st3215, pwm-mode, bno055, cern-ohl-p]
types: [robot-dog]
tier: A
drive: [legs]
openness: full
maker: chriremm (one builder)
year: 2026
license: {hardware: CERN-OHL-P-2.0, software: Apache-2.0, docs: }
links: {repo: "https://github.com/chriremm/mcdog", docs: "https://github.com/chriremm/mcdog/tree/main/docs", cad: "https://github.com/chriremm/mcdog/tree/main/model", paper: , site: , shop: }
specs: {dof: 12, payload_kg: , reach_mm: , mass_kg: 1.55, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: [feetech-sts3215-12v, "12 x STS3215 C018 (12 V) on one serial bus at 1 Mbit/s"], mcu: , compute: [raspberry-pi, "Raspberry Pi 5 with a Waveshare Bus Servo Driver HAT"], sensors: [imu, "BNO055 IMU"], ros2: official}
models:
  - {format: [urdf], shows: robot, url: "https://github.com/chriremm/mcdog/tree/main/ros2/mcdog_description/urdf", license: Apache-2.0}
  - {format: [mjcf], shows: "robot, generated from the CAD", url: "https://github.com/chriremm/mcdog/tree/main/sim/mujoco", license: Apache-2.0}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-12-07, stars: 0, active: true}
use_cases: [reinforcement-learning, locomotion, research, hobby]
evidence: researched
last_verified: 2026-12-30
---

# mcdog

A printed quadruped on twelve serial-bus servos, built by one person, that walks without a cable and stands
up from its side with learned policies [1]. It is the clearest public record we know of what it takes to
make the STS3215 walk, and both its licences allow use in a product [1].

## Specs

| Item | Value | Source |
|---|---|---|
| Joints | 12, three a leg: hip ±45°, thigh ±90°, knee ±135° | [1] |
| Servos | STS3215 C018, 12 V, all on one bus | [1][3] |
| Mass, footprint | 1.55 kg with all parts weighed; about 270 x 250 mm; body about 0.16 m high standing | [1] |
| Computer, IMU | Raspberry Pi 5; BNO055 | [1][3] |
| Battery | 3S LiPo, 2,200 mAh, 15 A fuse | [3] |
| Printed | about 0.6 kg of PLA, TPU 95A feet | [3] |
| Speed, run time | Speed of the real robot not stated; run time not stated | [1][2] |

## How it works

### Mechanics and actuation

Every load-bearing part is printed in PLA and every joint is held on both sides, at the servo's horn and at
its idler disc [1]. Each hip has one small ball bearing [3].

### Electronics and firmware

A HAT feeds the Pi and the servo bus; the battery goes through a fuse to a soldered star point with two
capacitors [3]. The servos keep their own firmware.

### Software and control

ROS 2 Jazzy, a servo tool for setting numbers and calibrating, and an ONNX policy at 50 Hz [1][2].

**The finding to take from it** is about the servo's mode [2]. In position mode the servo's firmware ramps
every move at about 8.5 rad/s². In PWM mode the Pi sends the motor's duty and closes the position loop
itself:

| Measured on the robot [2] | Position mode | PWM mode, loop on the Pi |
|---|---|---|
| 20° step, 90 % of the way | 366 ms | 116 ms |
| 40° step | 494 ms | 185 ms |
| Delay before motion | about 60 ms | about 10 ms |

Twelve servos on one bus are read and written 221 to 250 times a second; reading the current too drops that
to 161, and one servo then sent bad packets [2]. The author saw no change from setting the hidden register 85
to 254, and does not say whether the servo was restarted [2]. Others did see one after a restart: see
[the STS3215](../components/motors/feetech-sts3215.md). The Linux loop needs a real-time thread: its worst
cycle fell from 511 ms to 6 to 13 ms [2].

### Simulation

Isaac Lab tasks for training, and a MuJoCo model made from the CAD export [1]. Friction has to be in the
simulator: in Isaac Sim 5 `actuator.friction` sets only the friction at rest, and the friction of a moving
joint stayed zero until set [2].

## What it is used for

A test of learned walking on a cheap servo. Its policy history describes each policy that was trained and
what it did wrong, which is rare and useful: mirroring left and right in training cured a dragging hind leg
[4]. A better-tracking joint than the simulated one also failed: the robot shook, because the policy had
learned on a slower joint [2].

## Cost and BOM

The parts list names every part with the price paid in Swiss francs and euros; no total is given in one
currency [3]. The twelve servos and the Raspberry Pi kit are the largest items [3].

## Building it

**Difficulty 3:** printing, a soldered power star point, twelve servos to number and calibrate before
assembly, and a Pi to set up [1][3]. There is no photo-by-photo guide yet and no building time is stated [1].
Lift it for the first run of a new policy.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD | SolidWorks sources, 3MF plates | `model/` [1] | CERN-OHL-P-2.0; the servo's own model is not included |
| Software, training | Python, ROS 2, Isaac Lab | `python/`, `ros2/`, `sim/` [1] | Apache-2.0 |
| Parts list, wiring | Markdown, CSV | `hardware/` [3] | with the repository |

## Strengths and limits

- **Strengths:** free licences for hardware and software; measured servo data; an honest log of failures [1][2].
- **Limits:** one robot, one builder; only flat floors; front feet slip at touchdown and it drifts walking
  backwards [4]; a Pi 5 and soldering are needed [3].

## What to reuse

- The PWM controller on the host, for any robot on STS3215 [2].
- One configuration file for servo numbers, signs, limits and motor model, read by simulator, tools and robot [1].
- Friction of a moving joint set explicitly in the simulator [2].

## Related robots

- [OpenRoboticDog](openroboticdog.md): the same servo, a second team's measurements.
- [SmallDog](smalldog.md): a heavier dog on the same servo.
- [Micro Dog](micro-dog.md): a smaller learned walker on Dynamixel servos.

## Sources

1. [chriremm/mcdog, README and licence files](https://github.com/chriremm/mcdog), accessed 2026-12-30
2. [mcdog: sim2real notes](https://github.com/chriremm/mcdog/blob/main/docs/sim2real.md), accessed 2026-12-30
3. [mcdog: bill of materials](https://github.com/chriremm/mcdog/blob/main/hardware/BOM.md), accessed 2026-12-30
4. [mcdog: policy history](https://github.com/chriremm/mcdog/blob/main/docs/policy-history.md), accessed 2026-12-30
