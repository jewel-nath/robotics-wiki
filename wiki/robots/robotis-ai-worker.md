---
type: robot
name: ROBOTIS AI Worker (FFW SG2 and BG2)
summary: Commercial semi-humanoid from ROBOTIS with two 7-DoF arms, a head and a 500 mm lift on a swerve base (SG2) or a fixed stand (BG2), listed at about $60,000; its ROS 2 packages, robot models, motion controller and training tools are Apache-2.0, its hardware is closed.
tags: [humanoid, semi-humanoid, bimanual, mobile-manipulator, swerve, lift, dynamixel, dynamixel-y, robotis, ffw, ros2, jazzy, zenoh, isaac-gr00t, imitation-learning, mujoco, commercial]
category: humanoid
tier: B
openness: software-only
maker: ROBOTIS
year: 2025
license: {hardware: , software: Apache-2.0, docs: }
links: {repo: "https://github.com/ROBOTIS-GIT/ai_worker", docs: "https://docs.robotis.com/docs/systems/aiworker/introduction", cad: , paper: , site: "https://robotis.us/ai-worker-ffw-sg2-us/"}
specs: {dof: 25, payload_kg: 3, reach_mm: 640, mass_kg: 90, size_mm: "604 x 602 x 1623", speed_mps: 1.5, runtime_h: }
stack: {actuators: "ROBOTIS DYNAMIXEL-Y: YM080-230 (arm joints 1 to 3, lift) and YM070-210 (arm joints 4 to 6, steering); PH42-020-S300-R (arm joint 7); XH540-V150-R and XH430-V210-R (head); RH-P12-RN grippers; three wheel motors that the docs do not name", mcu: , compute: "NVIDIA Jetson AGX Orin 32 GB", sensors: ["ZED Mini stereo head camera", "RealSense D405 on each wrist", "2 x LakiBeam 1 2D LiDAR (SG2)", "IMU (SG2)"], sim_models: ["URDF and Gazebo launch files (ai_worker)", "MJCF of BG2, SG2 and SH5 (ai_worker, ffw_description/mujoco)", "USD for Isaac Sim and Isaac Lab (cyclo_lab)"], ros2: official}
cost: {type: retail, usd: 60000, as_of: 2026-10-22, source: "https://humanoid.guide/?p=4056"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-12-21, stars: 211, active: true}
use_cases: [industry, research, teleop, imitation-learning, data-collection, manipulation, navigation]
evidence: researched
last_verified: 2026-11-05
sources:
  - {url: "https://docs.robotis.com/docs/systems/aiworker/introduction", title: "ROBOTIS docs: AI Worker", accessed: 2026-11-05}
  - {url: "https://github.com/ROBOTIS-GIT/ai_worker/tree/8c4f8c7", title: "ai_worker repository, release 2.3.0, commit 8c4f8c7", accessed: 2026-10-22}
  - {url: "https://github.com/ROBOTIS-GIT/ai_worker/blob/8c4f8c7/ffw_bringup/config/ffw_sg2_rev1_follower/ffw_sg2_follower_ai_hardware_controller.yaml", title: "ai_worker: SG2 controller settings", accessed: 2026-10-22}
  - {url: "https://github.com/ROBOTIS-GIT/cyclo_intelligence", title: Cyclo Intelligence repository, accessed: 2026-11-05}
  - {url: "https://github.com/ROBOTIS-GIT/cyclo_control", title: Cyclo Control repository, accessed: 2026-11-05}
  - {url: "https://robotis.us/ai-worker-ffw-sg2-us/", title: "ROBOTIS US: AI Worker FFW-SG2", accessed: 2026-10-22}
  - {url: "https://www.generationrobots.com/en/404427-robot-semi-humanoide-robotis-ai-worker.html", title: "Generation Robots: ROBOTIS AI Worker", accessed: 2026-10-22}
  - {url: "https://humanoid.guide/?p=4056", title: "humanoid.guide: ROBOTIS AI Worker", accessed: 2026-10-22}
  - {url: "https://www.generationrobots.com/en/404235-dynamixel-ym070-210-r099-rh-servo-.html", title: "Generation Robots: DYNAMIXEL YM070-210-R099-RH", accessed: 2026-10-22}
  - {url: "https://www.robotshop.com/products/robotis-dynamixel-ph42-020-s300-r-smart-servo-actuator", title: "RobotShop: DYNAMIXEL PH42-020-S300-R", accessed: 2026-10-22}
  - {url: "https://www.robotshop.com/products/robotis-hand-rh-p12-rn-robotic-hand", title: "RobotShop: ROBOTIS HAND RH-P12-RN", accessed: 2026-10-22}
---

# ROBOTIS AI Worker (FFW SG2 and BG2)

A commercial semi-humanoid from ROBOTIS, sold as FFW ("Freedom From Work"): a head and two 7-DoF
arms on a lift, over a swerve base (SG2) or a fixed stand (BG2) [1]. The hardware is closed; the ROS
2 packages, robot models, motion controller and training tools are Apache-2.0 [2][4][5], so a
builder can study or simulate a whole two-armed stack without the robot. The repository's F1 and F2
are not covered here [2].

## Specs

ROBOTIS's own figures, except the URDF masses, which are added up from the model.

| Item | Value | Source |
|---|---|---|
| Variants | SG2: drives, 25 V 80 Ah battery. BG2: stands, 24 V mains supply, sold in Korea only | [1] |
| Degrees of freedom | SG2 25: 14 in the arms, 2 grippers, 2 head, 1 lift, 6 in the wheels; BG2 19, without the wheels | [1][2] |
| Size, W x D x H | SG2 604 x 602 x 1,623 mm; BG2 604 x 564 x 1,607 mm | [1] |
| Mass | SG2 90 kg, BG2 85 kg; their URDFs add up to 94.4 and 81.0 kg | [1][2] |
| Arms | About 640 mm from shoulder to wrist; 3.0 kg nominal and 5.0 kg peak payload each | [1] |
| Grippers, lift | Two fingers opening 0 to 107.6 mm (RH-P12-RN); lift 0 to 500 mm | [1] |
| Base (SG2) | Three-module swerve, 1.5 m/s | [1] |
| Sensors | ZED Mini in the head, RealSense D405 on each wrist; the SG2 adds two 2D LiDARs (270°, 25 m) and an IMU | [1] |
| Computer | Jetson AGX Orin 32 GB | [1] |

## How it works

Each arm uses three ROBOTIS actuators: YM080-230 on joints 1 to 3, YM070-210 on 4 to 6 and
PH42-020-S300-R on 7. The MuJoCo model limits them to 61.4, 31.7 and 5.1 N·m. One more YM080-230
drives the lift [1][2].

The SG2 has three steered and driven wheels, two in front and one at the rear. The docs do not name
the drive motors; a ROBOTIS control unit presents them to the software as servos [1][2]. The
controller reverses a wheel rather than turn it more than 90°, and stops the base after 1.0 s
without a command [2][3].

The software is ROS 2 Jazzy in Docker on JetPack 6.2, with ros2_control at 100 Hz [1][3]. Since
release 2.0.0 it uses Zenoh in place of DDS, with a router on the robot for other PCs [1][2]. Cyclo
Intelligence is a web tool to record demonstrations, train and run policies [4]. Cyclo Control is a
QP controller for the arms with two two-handed modes; ROBOTIS warns that its self-collision
avoidance is not guaranteed in every situation [5]. Operators teleoperate with a leader rig of two
7-DoF arms; the lightest, the A2, weighs 1 kg on XL330 servos [1].

Models: URDF and Gazebo files, MJCF of the BG2, SG2 and hand-equipped SH5 since release 2.2.8 [2],
and USD for Isaac Sim in cyclo_lab [1].

## What it is used for

- **Sorting bottles (2025):** GR00T N1.5, tuned on 800 episodes (10 h) with eight B200 GPUs for
  about 20 h, sorted four bottle types into two bins with about 85% success in 100 trials: ROBOTIS's
  own count, as summarised from its docs. It wants 90 to 95% for production [1].
- **Touch in ACT:** fingertip pressure fed to the policy; no success rate given [1].

## Cost and BOM

ROBOTIS sells it by quote [6]. On 2026-10-22 the directory humanoid.guide listed $60,000 [8] and a
European reseller from €64,800 with VAT [7]. Copying it saves little: at the arm versions' retail
prices, the SG2 needs seven of the larger YM080-230 (no live price found), nine YM070-210 ($2,390
each [9]), two PH42-020-S300-R ($1,897 [10]) and two grippers ($3,186 [11]) before any computer,
sensor, battery, drive motor or frame.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Drivers, models, navigation, MoveIt | ROS 2 packages, URDF, MJCF | [ai_worker](https://github.com/ROBOTIS-GIT/ai_worker) [2] | Apache-2.0 |
| Recording, training and inference | Web tool | [cyclo_intelligence](https://github.com/ROBOTIS-GIT/cyclo_intelligence) [4] | Apache-2.0 |
| Arm motion control | ROS 2 packages | [cyclo_control](https://github.com/ROBOTIS-GIT/cyclo_control) [5] | Apache-2.0 |
| Isaac Sim and Isaac Lab models | USD | [cyclo_lab](https://github.com/ROBOTIS-GIT/cyclo_lab) [1] | Apache-2.0 |
| Datasets and policies | Hugging Face | [ROBOTIS](https://huggingface.co/ROBOTIS) [1] | Set per model |
| Drawings of the BG2 and SG2 | PDF, DWG, STEP | The docs [1] | Each file's own terms; the PDFs are "for reference only" |
| BOM, drive motors, base control unit | — | Not published | Closed |

## Strengths and limits

- **Strengths:** one open stack from servo driver to policy training [2][4][5]; URDF, MJCF and USD
  models; an e-stop remote in the kit [1]; busy upstream: release 2.3.0, read here, was followed by 2.5.2
  on 2026-12-18 [2].
- **The base's speed limits are switched off as shipped.** The SG2's settings list 1.5 m/s, 0.5 m/s²
  and 1.0 m/s³, but under `enabled_speed_limits: false`. What stays on is 50 rad/s a wheel, about
  4.3 m/s (computed from [3]: 50 x 0.0865 m), and a motor limit in raw units [2]. Limit the speed in
  whatever sends `cmd_vel`.
- **Default navigation ignores the swerve.** `navigation.yaml` follows paths at 0.5 m/s with no
  sideways speed; to move sideways, select `navigation_mppi.yaml` [2].
- **Docs and files disagree.** The docs let the head pitch from -50° to 30°, 80° in all [1]; the
  URDF allows 53° [2]. The URDF gives every arm joint the same placeholder torque limit, so take
  torques from the MJCF; joint 7's angle limits were wrong before release 2.2.5 [2].
- **One servo's fault does not stop the others** on a stock SG2; the head LEDs turn red [2][3].
- **It can tip at full reach.** With both arms level and 5 kg in each hand, the centre of mass is
  about 25 mm behind the front wheels' line: a tip angle of 2° to 3° (computed from [2]).

## What to reuse

- A command timeout in the base controller, and a test that every written limit is really on [3].
- One Zenoh router on the robot, so an outside PC joins without DDS discovery [1].

## Related robots

- [Reachy 2](reachy.md): a research humanoid torso with 7-DoF arms and an optional wheeled base.
- [Pixel](cmu-pixel.md): two 7-DoF arms on a lift and a swerve base, for research.
- [AlohaMini](alohamini.md): two arms, a lift and wheels at hobby cost.
- [ROBOTIS OP3](robotis-op3.md), [TurtleBot3](turtlebot3.md): ROBOTIS's smaller, more open robots.

## Sources

1. [ROBOTIS docs: AI Worker](https://docs.robotis.com/docs/systems/aiworker/introduction), accessed 2026-11-05
2. [ai_worker repository, release 2.3.0, commit 8c4f8c7](https://github.com/ROBOTIS-GIT/ai_worker/tree/8c4f8c7), accessed 2026-10-22
3. [ai_worker: SG2 controller settings](https://github.com/ROBOTIS-GIT/ai_worker/blob/8c4f8c7/ffw_bringup/config/ffw_sg2_rev1_follower/ffw_sg2_follower_ai_hardware_controller.yaml), accessed 2026-10-22
4. [Cyclo Intelligence repository](https://github.com/ROBOTIS-GIT/cyclo_intelligence), accessed 2026-11-05
5. [Cyclo Control repository](https://github.com/ROBOTIS-GIT/cyclo_control), accessed 2026-11-05
6. [ROBOTIS US: AI Worker FFW-SG2](https://robotis.us/ai-worker-ffw-sg2-us/), accessed 2026-10-22
7. [Generation Robots: ROBOTIS AI Worker](https://www.generationrobots.com/en/404427-robot-semi-humanoide-robotis-ai-worker.html), accessed 2026-10-22
8. [humanoid.guide: ROBOTIS AI Worker](https://humanoid.guide/?p=4056), accessed 2026-10-22
9. [Generation Robots: DYNAMIXEL YM070-210-R099-RH](https://www.generationrobots.com/en/404235-dynamixel-ym070-210-r099-rh-servo-.html), accessed 2026-10-22
10. [RobotShop: DYNAMIXEL PH42-020-S300-R](https://www.robotshop.com/products/robotis-dynamixel-ph42-020-s300-r-smart-servo-actuator), accessed 2026-10-22
11. [RobotShop: ROBOTIS HAND RH-P12-RN](https://www.robotshop.com/products/robotis-hand-rh-p12-rn-robotic-hand), accessed 2026-10-22
