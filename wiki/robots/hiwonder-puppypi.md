---
type: robot
name: Hiwonder PuppyPi
summary: Hiwonder's 720 g robot dog with eight servos, legs moved by linkages and a Raspberry Pi with a camera; walking code for ROS 1 and ROS 2 under the MIT licence, from about $590 with the computer.
tags: [ros2, raspberry-pi, kinematics, computer-vision, slam]
keywords: [hiwonder, puppypi, robot-dog, quadruped, coreless-servo, hps-0618sg, linkage, gait, lidar, kit, ros1, humble, openclaw]
types: [robot-dog]
tier: B
drive: [legs]
openness: software-only
maker: Hiwonder
year:
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/Hiwonder/PuppyPi-ROS", docs: "https://docs.hiwonder.com/projects/PuppyPi/en/latest/", cad: , paper: , site: "https://www.hiwonder.com/products/puppypi", shop: "https://www.hiwonder.com/products/puppypi"}
specs: {arms: , dof: 8, payload_kg: , reach_mm: , mass_kg: 0.72, size_mm: "226 x 149 x 190", speed_mps: , runtime_h: }
stack: {actuators: "8 x Hiwonder HPS-0618SG coreless servos", mcu: "Hiwonder's expansion board on the Raspberry Pi", compute: [raspberry-pi-4-4gb, "Raspberry Pi 4B (4 GB), or Pi 5 (2 to 16 GB)"], sensors: ["wide-angle camera", "lidar as an extra"], ros2: official}
models: []
cost: {type: kit, usd: 589.99, as_of: 2026-12-25, source: "https://www.hiwonder.com/products/puppypi"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-12-14, stars: 25, active: true}
use_cases: [education, locomotion, hobby]
evidence: vendor-claim
last_verified: 2026-12-30
---

# Hiwonder PuppyPi

A robot dog for the desk, with a metal body, a camera in its head and a Raspberry Pi in its back [1]. Its walk is computed on the Pi in Python that you can
read and change under the MIT licence [2]. It is a way into walking robots for people who want to look at gaits and not at printing and wiring.

## Specs

All figures are the maker's claims [1].

| Item | Value |
|---|---|
| Size, mass | 226 x 149 x 190 mm, 720 g |
| Joints | 8, two for each leg |
| Servos | HPS-0618SG, coreless |
| Battery | 7.4 V, 2200 mAh LiPo |
| Camera | 480p |
| ROS | Raspberry Pi 5: ROS 1 and ROS 2 Humble. **Raspberry Pi 4B: ROS 1 only** |
| Running time, speed | Not stated |

## How it works

Each leg has two servos, and a linkage carries the motion of one of them down to the knee [1]. The code turns a gait, which says when each foot is up
and how far it steps, into foot positions, and these into servo angles [2]. A leg with two joints cannot step sideways: it turns by making longer steps on
one side. A lidar and a small arm can be added; the arm lifts about 30 g, says the maker to a customer [1].

## What it is used for

Lessons on gaits, computer vision and, with the lidar, mapping [1][2].

## Cost and BOM

| Kit | Raspberry Pi 4B, 4 GB | Raspberry Pi 5, 4 GB | Date | Source |
|---|---|---|---|---|
| Standard | $589.99 | $659.99 | 2026-12-25 | [1] |
| Advanced | $629.99 | $699.99 | 2026-12-25 | [1] |
| Pro | $829.99 | $899.99 | 2026-12-25 | [1] |

For ROS 2 take a kit with the Pi 5.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| ROS code: control, gaits, mapping, examples | ROS 1 and ROS 2 | [PuppyPi-ROS](https://github.com/Hiwonder/PuppyPi-ROS) [2] | MIT |
| Lessons | Web | docs.hiwonder.com [2] | None stated |
| Body and board | Closed | | |

## Strengths and limits

- **Strengths:** readable walking code with a free licence [2]; light; a metal body.
- **Limits:** no sideways step; no learned walk was found for it, and its walk is hand-written [2]; dear for eight
  servos. Position servos alone do not rule out learned walking: a small dog whose servos report no angle has
  walked by a learned policy [3].
- **Safety:** fingers fit into the linkages, and the servos do not notice them. Hold it by the back when you start it.

## Related robots

- [Petoi Nybble and Bittle](petoi-nybble-bittle.md): the same kind of legs, smaller and cheaper, with open firmware.
- [Pupper v3](pupper-v3.md) and [Mini Cheetah](mini-cheetah.md): three joints a leg and motors that feel force, for learned walking.
- [Sesame](sesame.md): printed at home, for very little money.
- [Hiwonder MentorPi](hiwonder-mentorpi.md): the same maker's car.

## Sources

1. [Hiwonder: PuppyPi, product page with specifications, options and answers](https://www.hiwonder.com/products/puppypi), accessed 2026-12-25
2. [PuppyPi-ROS repository: LICENSE, README and last push](https://github.com/Hiwonder/PuppyPi-ROS), accessed 2026-12-25
3. [Jabbour and others, a learned walk on the Petoi Bittle (2022)](https://sim2real.github.io/assets/papers/2022/jabbour.pdf), accessed 2026-12-30
