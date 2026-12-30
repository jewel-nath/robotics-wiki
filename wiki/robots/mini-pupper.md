---
type: robot
name: Mini Pupper 2 and 4
summary: MangDang's palm-sized 12-joint robot dogs; Mini Pupper 4 has joints that report position, speed, current and temperature and runs walking and get-up policies on an ESP32-S3, but it is crowdfunded and not yet delivered.
tags: [sim-to-real, edge-ai, esp32, raspberry-pi, ros2, mujoco]
keywords: [mini-pupper, mangdang, md-300-150, quadruped, robot-dog, mjlab, bam, arduino-uno-q, kickstarter]
types: [robot-dog]
tier: A
drive: [legs]
openness: partial
maker: MangDang
year: 2022
license: {hardware: , software: Apache-2.0, docs: }
links: {repo: "https://github.com/mangdangroboticsclub/minipupper", docs: "https://minipupperdocs.readthedocs.io/en/latest/", cad: , paper: , site: , shop: }
specs: {dof: 12, payload_kg: 0.25, reach_mm: , mass_kg: 0.405, size_mm: "170 x 110 x 100", speed_mps: , runtime_h: 0.75}
stack: {actuators: [mangdang-md-300-150, "Mini Pupper 4: four MD-300-150 modules of three coreless motors each; Mini Pupper 2: 12 MangDang bus servos"], mcu: [espressif-esp32-s3, "ESP32-S3-WROOM-1-N16R8 (Mini Pupper 4)"], compute: [raspberry-pi, "none on Mini Pupper 4; Raspberry Pi 5 on the 4P; Arduino UNO Q on the 4Q"], sensors: [bosch-sensortec-bmi270, "BMI270 IMU", "BMM150 compass"], ros2: official}
models:
  - {format: [mjcf, urdf], shows: "Mini Pupper 4 (short body, long body, 4Q)", url: "https://github.com/mangdangroboticsclub/mini_pupper_4_sim/tree/main/src/mp4_sim/robot/assets", license: Apache-2.0}
  - {format: [urdf], shows: "Mini Pupper 1 and 2, ROS 2", url: "https://github.com/mangdangroboticsclub/mini_pupper_ros/tree/ros2-dev/mini_pupper_description", license: Apache-2.0}
cost: {type: kit, usd: 398, as_of: 2026-12-30, source: "https://www.cnx-software.com/2026/12/21/mini-pupper-4-a-12-dof-robot-dog-with-esp32-s3-arduino-uno-q-or-raspberry-pi-5/"}
build: {difficulty: 1, hours: , print_hours: }
maturity: {last_commit: 2026-12-21, stars: 1268, active: true}
use_cases: [education, reinforcement-learning, locomotion, research, hobby]
evidence: vendor-claim
last_verified: 2026-12-30
---

# Mini Pupper 2 and 4

Two generations of MangDang's small robot dog, sold as kits. **Mini Pupper 4** is interesting to a builder
for one thing: a walking policy and a get-up policy run at 50 Hz on the robot's own ESP32-S3 [3][5]. Its
figures are the maker's, and it was not yet delivered when this page was written [6].

## Specs

| Item | Mini Pupper 2 | Mini Pupper 4 | Source |
|---|---|---|---|
| Joints | 12, MangDang bus servos | 12, four three-motor modules | [2][7] |
| Controller | ESP32-S3 and Raspberry Pi 4 or CM4 | ESP32-S3 (4Q: Arduino UNO Q; 4P: Pi 5 and ESP32-S3) | [6][8] |
| Mass | 450 g | 405 g (4Q 424 g, 4P 630.5 g) | [8][6] |
| Size | 210 x 110 x 140 mm | 170 x 110 x 100 mm | [8][6] |
| Payload | 200 g | 250 g or more | [8][6] |
| Battery, run time | 1,000 mAh | 650 mAh 3S, about 45 minutes (4P: 3,400 mAh, about 120 minutes) | [8][6] |

## How it works

### Mechanics and actuation

Mini Pupper 2 has linkage legs with ball bearings [9]. Mini Pupper 4 uses four **MD-300-150** modules: three
coreless motors, gears, a potentiometer for each output and a controller in one part of about 65 g, on SPI,
with position, current and PWM modes [7]. See the [motor rows](../components/motors/README.md). The maker
sells the module on its own [6].

### Electronics and firmware

On Mini Pupper 2 an ESP32-S3 drives the servo bus. It sends goals to all twelve every 2 ms but reads one servo
every 2 ms, so a full set of positions is about 24 ms old [10]. Mini Pupper 4's firmware serves the servos
at 200 Hz and runs the policy at 50 Hz [3].

### Software and control

Apache-2.0 firmware, SDK and ROS packages [1][11]. A policy file carries its calibration, its safety limits
and test inputs with the right answers, and the robot gives no motor power when its own result differs [4].
On the ESP32-S3 the walker is a network of 450 inputs and layers 128, 128, 64; the get-up has layers 512,
256, 128. Voice is off while they run [3].

### Simulation

[mini_pupper_4_sim](https://github.com/mangdangroboticsclub/mini_pupper_4_sim) holds MuJoCo and URDF models
with weighed masses, traced joint limits and a fitted model of the servo module [12]. Policies are trained in
mjlab [5]; training and evaluation need an NVIDIA card, the policy checks do not [5].

## What it is used for

Lessons in legged robots, ROS and reinforcement learning [1]. The policy repository publishes tests on the
real robot: walking at 0.69 to 0.91 times the simulated speed for the same command without falls in the
listed runs (long body), and every get-up from placed fall poses succeeding, one run per pose [13][14]. These
are the maker's own tests.

## Cost and BOM

Early bird price on Kickstarter: USD 398 for the ESP32-S3 version and USD 458 for the 4Q, delivery planned by
March 2027 [6]; a super early bird price of USD 369 is also reported [15]. No bill of materials is published.

## Building it

**Difficulty 1** for the Mini Pupper 2 kit: screws and plugs, controllers programmed before shipping [9]. No
building time is stated. No Mini Pupper 4 guide could be read yet, so the number is that of the Mini Pupper 2.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Firmware, SDK | C++, Python | [mini-pupper-4-sdk](https://github.com/mangdangroboticsclub/mini-pupper-4-sdk) [2] | Apache-2.0 |
| Training and models | mjlab, MJCF, URDF | [mini_pupper_4_rl](https://github.com/mangdangroboticsclub/mini_pupper_4_rl), [mini_pupper_4_sim](https://github.com/mangdangroboticsclub/mini_pupper_4_sim) [5][12] | Apache-2.0 |
| CAD | Fusion 360 web links | [minipupper](https://github.com/mangdangroboticsclub/minipupper) [1] | none stated |
| Actuator module | specification only | [MD-300-150](https://github.com/mangdangroboticsclub/minipupper/blob/main/docs/actuator/MD-300-150/README.md) [7] | closed |

## Strengths and limits

- **Strengths:** joint feedback in a robot of about 400 g; learned policies on the microcontroller; open
  training code and measured models [3][5][12].
- **Limits:** the actuator comes from one maker only; CAD has no licence; Mini Pupper 4 is unproven outside
  its maker [1][6].

## What to reuse

- A policy file that carries calibration and a self-test [4].
- A simulator with weighed masses and joint limits traced on the robot [12].

## Related robots

- [Pupper v3](pupper-v3.md): the Stanford line that the first Mini Pupper came from [1].
- [Q8bot and MiNI-Q](q8bot.md): another policy on an ESP32-S3.
- [Micro Dog](micro-dog.md) and [mcdog](mcdog.md): learned walkers that one builds oneself.

<!-- papers:start -->
## Papers

- **[Delay on a cheap dog](../papers/small-walkers.md#delay-on-a-cheap-dog),** 2026: When your servos answer late, train with that delay and a network that remembers; on the robot let a small model of each servo say where the joint is.
<!-- papers:end -->

## Sources

1. [MangDang: minipupper repository README](https://github.com/mangdangroboticsclub/minipupper), accessed 2026-12-30
2. [mini-pupper-4-sdk](https://github.com/mangdangroboticsclub/mini-pupper-4-sdk), accessed 2026-12-30
3. [Mini Pupper 4 firmware: docs/RL.md](https://github.com/mangdangroboticsclub/minipupper-4-mcu/blob/main/docs/RL.md), accessed 2026-12-30
4. [mini_pupper_4_rl: policy contract](https://github.com/mangdangroboticsclub/mini_pupper_4_rl/blob/main/docs/POLICY_CONTRACT.md), accessed 2026-12-30
5. [mini_pupper_4_rl README](https://github.com/mangdangroboticsclub/mini_pupper_4_rl), accessed 2026-12-30
6. [CNX Software: Mini Pupper 4](https://www.cnx-software.com/2026/12/21/mini-pupper-4-a-12-dof-robot-dog-with-esp32-s3-arduino-uno-q-or-raspberry-pi-5/), accessed 2026-12-30
7. [MangDang: MD-300-150 specification](https://github.com/mangdangroboticsclub/minipupper/blob/main/docs/actuator/MD-300-150/README.md), accessed 2026-12-30
8. [CNX Software: Mini Pupper 2 (2022)](https://www.cnx-software.com/2022/10/19/mini-pupper-2-raspberry-pi-4-cm4-robot-dog-esp32-ros2-servo-feedback/), accessed 2026-12-30
9. [MiniPupperDocs: assembly and FAQ](https://github.com/mangdangroboticsclub/MiniPupperDocs), accessed 2026-12-30
10. [mini_pupper_2_bsp: servo code](https://github.com/mangdangroboticsclub/mini_pupper_2_bsp), accessed 2026-12-30
11. [mini_pupper_ros](https://github.com/mangdangroboticsclub/mini_pupper_ros), accessed 2026-12-30
12. [mini_pupper_4_sim](https://github.com/mangdangroboticsclub/mini_pupper_4_sim), accessed 2026-12-30
13. [Walker policy: results on the robot](https://github.com/mangdangroboticsclub/mini_pupper_4_rl/blob/main/mp4_rl/skills/walker/README.md), accessed 2026-12-30
14. [Get-up policy: results on the robot](https://github.com/mangdangroboticsclub/mini_pupper_4_rl/blob/main/mp4_rl/skills/getup/README.md), accessed 2026-12-30
15. [Circuit Digest: Mini Pupper 4](https://circuitdigest.com/news/mini-pupper-4-robot-dog-starts-at-369-with-leg-actuators-built-for-reinforcement-learning), accessed 2026-12-30
