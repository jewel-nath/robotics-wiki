---
type: robot
name: Q8bot and MiNI-Q
summary: Two 8-joint walkers of about a quarter kilogram on Dynamixel XL330 from UCLA; Q8bot has no wires, open files and published build-time and drop tests, MiNI-Q runs a learned policy on an ESP32-S3.
tags: [sim-to-real, esp32, edge-ai, 3d-printed, isaac-sim, low-cost]
keywords: [q8bot, miniq, mini-q, romela, ucla, quadruped, robot-dog, xl330, dynamixel]
types: [robot-dog]
tier: A
drive: [legs]
openness: full
maker: RoMeLa, UCLA (Eric Yufeng Wu and others)
year: 2024
license: {hardware: MIT, software: MIT, docs: }
links: {repo: "https://github.com/EricYufengWu/q8bot", docs: "https://github.com/EricYufengWu/q8bot/tree/main/docs/instructions", cad: "https://github.com/EricYufengWu/q8bot/releases", paper: "https://arxiv.org/abs/2508.01149", site: , shop: }
specs: {dof: 8, payload_kg: , reach_mm: , mass_kg: 0.22, size_mm: , speed_mps: 0.43, runtime_h: }
stack: {actuators: [robotis-xl330-m077, "8 x XL330-M077-T"], mcu: [espressif-esp32-c3, "XIAO ESP32-C3 (Q8bot); ESP32-S3 and ESP32-C3 (MiNI-Q)"], compute: , sensors: ["no IMU on Q8bot; BNO055 on MiNI-Q"], ros2: none}
models: []
cost: {type: bom, usd: 300, as_of: 2026-12-30, source: "https://arxiv.org/abs/2508.01149"}
build: {difficulty: 2, hours: 1, print_hours: }
maturity: {last_commit: 2026-10-10, stars: 423, active: true}
use_cases: [research, education, locomotion, reinforcement-learning]
evidence: researched
last_verified: 2026-12-30
---

# Q8bot and MiNI-Q

Two phone-sized robot dogs from the same lab, each on eight small serial-bus servos. **Q8bot** shows how to
build a walker with no wires in about an hour, with all files open [1][2]. **MiNI-Q** shows a learned policy
on a microcontroller and how to fit a servo model first; its design files are not out yet [3][4].

## Specs

| Item | Q8bot | MiNI-Q | Source |
|---|---|---|---|
| Joints | 8, parallel linkage | 8, belt and gear, no end stops | [1][3] |
| Mass | 220 g | 270 g | [1][3] |
| Servos | XL330-M077-T | XL330-M077-T | [1][3] |
| Brain | XIAO ESP32-C3 | ESP32-S3 runs the policy, ESP32-C3 the servo bus and IMU | [1][3] |
| IMU | none fitted | BNO055 | [1][3] |
| Battery | cylindrical cells, 2,000 mAh together | 2S | [1][3] |
| Speed | 0.43 m/s highest stable trot; 0.18 m/s in the endurance run | tests at a command of 0.15 m/s | [1][3] |

## How it works

### Mechanics and actuation

Q8bot's circuit board is its spine. It stands upright in the middle, two identical printed frames screw to
it, and the servos' plugs push straight into headers on the board: no cables [1]. Most printed parts are the
same left and right, and the newest design needs only the screws that come with the servos and twelve small
bearings [1]. MiNI-Q drives its legs through belts, so they turn all the way round; the belt adds backlash
that can be measured [3].

### Electronics and firmware

One solder step: four joints for the battery clips; the board can be ordered assembled [1][2].

### Software and control

Q8bot walks with hand-written open-loop gaits, so it does not answer pushes or terrain [1]. MiNI-Q runs a
[128, 128] network at 50 Hz. It takes 594 µs on the ESP32-S3 with its vector instructions and about 4,000 µs
without them [3].

### Simulation

MiNI-Q's policy was trained in Isaac Gym, about eight hours on an RTX 4090, and checked in MuJoCo and Isaac
Lab [3]. No model files are published, so none are listed here.

## What it is used for

- Teaching and gait research; Q8bot's paper reports 650 m in an hour on 60 % of the battery [1].
- Sim-to-real on a tiny robot. Before training, one MiNI-Q leg was recorded on a rig and stiffness, damping,
  rotor inertia and friction were fitted: the joint error of simulation against the real leg fell from about
  0.49 rad to 0.029 rad at the hip and 0.025 rad at the knee [3].
- One MiNI-Q policy walks upright and upside down, and resumed walking in 24 of 30 releases from 20 to 30 cm.
  The failures were the servo's over-current shut-off, a battery contact coming loose and a slipped belt [3].

## Cost and BOM

The paper gives a bill of materials of about USD 300 [1]; the README says USD 300 to 400 by option [2].
A commercial Q8botOne was being crowdfunded [2].

## Building it

**Difficulty 2:** printed parts, servos that plug into the board and four solder joints [1].

- **Time:** 11 people of mixed backgrounds built it from a PDF in 55.3 minutes on average, the soldering
  counted as a fixed 5 minutes [1].
- **Durability:** servo gearboxes failed in drops from 75 cm with torque on and 100 cm with torque off; the
  chassis held [1]. A broken gear is the usual repair, so buy spares.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Q8bot CAD, boards, parts list | STEP, STL, Gerbers, schematics | [repository and releases](https://github.com/EricYufengWu/q8bot) [2] | MIT |
| Q8bot code | in the repository | same [2] | MIT |
| MiNI-Q | README and pictures only, release announced | [miniq-public](https://github.com/RoMeLaUCLA/miniq-public) [4] | MIT |

## Strengths and limits

- **Strengths:** no wiring; a measured build time and drop test; an actuator fit described well enough to
  repeat [1][3].
- **Limits:** eight joints, so no sideways hip; MiNI-Q's authors report that without it the robot cannot
  start a turn from rest without a large first swing, and drifts [3]. The XL330's gears are small [1].

## What to reuse

- A circuit board as the structure, with the servos plugged straight into it [1].
- A one-leg rig to fit the servo model before training [3].
- A broken gear as a two-minute swap [1].

## Related robots

- [Micro Dog](micro-dog.md): 12 XL330 and a learned walk on a Raspberry Pi.
- [Mini Pupper 4](mini-pupper.md): a product with a policy on an ESP32-S3.
- [RealAnt and The Open Ant](realant.md): small crawlers for learning on the robot.

<!-- papers:start -->
## Papers

- **[Around the World](../papers/small-walkers.md#around-the-world),** 2026: Fit stiffness, damping, friction and rotor inertia on one leg in a stand, train with that, and run a network of 128 by 128 on an ESP32-S3: it takes 0.6 ms.
- **[Q8bot](../papers/small-walkers.md#q8bot),** 2025: Plug the servos straight into one circuit board that is also the spine: no cable can break, and people built the robot from a PDF in under an hour.
<!-- papers:end -->

## Sources

1. [Design of Q8bot (IROS 2025)](https://arxiv.org/abs/2508.01149), accessed 2026-12-30
2. [EricYufengWu/q8bot, README and licence](https://github.com/EricYufengWu/q8bot), accessed 2026-12-30
3. [Around the World: locomotion on a 270 g quadruped (MiNI-Q)](https://arxiv.org/abs/2610.02728), accessed 2026-12-30
4. [RoMeLaUCLA/miniq-public](https://github.com/RoMeLaUCLA/miniq-public), accessed 2026-12-30
