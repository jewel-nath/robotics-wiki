---
type: robot
name: OpenAMRobot 2.0
summary: Open two-armed mobile manipulator in development at Botshare, a sheet-steel base with a bought 350 mm lifting column and two OpenArm 2.0 arms; in November 2026 the lift and arms worked only in simulation, no 2.0 hardware was accepted, and only the older base had driven.
tags: [mobile-manipulator, bimanual, lifting-column, hexalift, openarm, hub-motor, zltech, zlac8015d, differential-drive, sheet-metal, ros2, jazzy, nav2, moveit, micro-ros, in-development]
category: mobile-manipulator
tier: B
openness: partial
maker: Botshare Ltd (Cyprus and Berlin)
year:
license: {hardware: CERN-OHL-P-2.0, software: MIT, docs: CC-BY-4.0}
links: {repo: "https://github.com/openAMRobot/openamr-upperbody-sw", docs: "https://docs.openamrobot.ai", cad: "https://github.com/openAMRobot/openamr-platform-hw", paper: , site: "https://botshare.ai/openamrobot"}
specs: {dof: 17, payload_kg: , reach_mm: , mass_kg: , size_mm: "781 x 582 x 1700", speed_mps: , runtime_h: }
stack: {actuators: "planned: 2 ZLTECH ZLLG80ASM250-L-B hub motors with holding brakes on one ZLAC8015D V4.2 driver, a DOLD Hexalift V4 lifting column and two OpenArm 2.0 arms; older base: 2 ZD 60 W gearmotors", mcu: "STM32H723 on a Nucleo-144 (planned); Teensy 4.0 on the older base", compute: "Jetson Orin NX (planned); Raspberry Pi 5, 8 GB, on the older base", sensors: ["Slamtec RPLIDAR S3", "Orbbec Gemini 336L front depth camera", "ZED Mini head camera", "4 x MaxBotix MB7060 ultrasonic", "2 x Benewake TF-Luna", "TDK ICM-42688-P IMU"], sim_models: ["URDF of base, lift and both arms, run in Gazebo (openamr-upperbody-sw)", "URDF of the 2.0 base (openamr-platform-sw)"], ros2: official}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-12-20, stars: 10, active: true}
use_cases: [research, manipulation, navigation, logistics]
evidence: researched
last_verified: 2026-11-05
sources:
  - {url: "https://github.com/openAMRobot/openamr-upperbody-hw", title: "openamr-upperbody-hw: README and mounting notes, commit e760126", accessed: 2026-11-05}
  - {url: "https://github.com/openAMRobot/openamr-upperbody-sw", title: "openamr-upperbody-sw: robot model and software, commit 17cf693", accessed: 2026-11-05}
  - {url: "https://github.com/openAMRobot/openamr-platform-hw", title: "openamr-platform-hw: base CAD, BOM, electrical documents and datasheets, commit 8ed2b06", accessed: 2026-11-05}
  - {url: "https://github.com/openAMRobot/openamr-platform-sw", title: "openamr-platform-sw: model of the 2.0 base, commit 4926f40", accessed: 2026-11-05}
  - {url: "https://docs.openamrobot.ai", title: "OpenAMRobot docs site and roadmap, snapshot of 2026-11-02", accessed: 2026-11-05}
  - {url: "https://github.com/orgs/openAMRobot/discussions/27", title: OpenAMRobot release discussion, accessed: 2026-11-05}
  - {url: "https://botshare.ai/openamrobot", title: Botshare shop page for OpenAMRobot, accessed: 2026-11-05}
  - {url: "https://github.com/openAMRobot/openamr-platform-hw/blob/main/CHANGELOG.md", title: "openamr-platform-hw: changelog and 2.0 revision 23, commit 0038149 (2026-12-14)", accessed: 2026-12-23}
---

# OpenAMRobot 2.0

An open two-armed mobile manipulator that Botshare Ltd (Cyprus and Berlin) is developing: a boxy
differential base, one bought lifting column and two OpenArm 2.0 arms. OpenArm, by Enactic, is a
separate project and supplies only the arms. **The lift and the arms have worked only in simulation, and
by its own release note of 14 December 2026 nothing in version 2.0 is built or tested on hardware** [8];
only the older base has driven [3]. It is worth reading for its sheet-metal base, its lift mount and how
openly it lists what is unproven.

## Specs

What exists, as summarised from the project's own roadmap of 2 November 2026:

| Part | State | Source |
|---|---|---|
| Older base (Raspberry Pi 5, Teensy 4.0, 60 W gearmotors) | **Built and driven** | [3] |
| 2.0 robot | A full set of mechanical files since 14 December 2026; not built | [8] |
| Lift and two arms | **Work in simulation only;** the lift's driver and interface are not designed | [1][5] |
| Sensors and navigation | Simulation only: the sensors fail there, and in one test the robot slowed but never stopped | [5] |
| Safety | State machine not started; safety chain blocked on a decision | [5] |

A release was due on 18 December 2026 [5]; on 23 December only a first release candidate, of 29
November, was out ([releases](https://github.com/openAMRobot/openamrobot-release/releases)). The figures
below are design values, not measurements.

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 17 counted: two drive wheels, the lift, two 7-DoF arms; grippers not counted | [2][4] |
| Height | Shoulders at 1,000 to 1,350 mm; at most 1,700 mm in all | [1][2] |
| Lift | Hexalift V4 column, 350 mm stroke, 530 mm tall when retracted | [1] |
| Base | 781 x 582 mm, deck at 294 mm; two 200 mm hub-motor wheels 400 mm apart on the centre line; casters at the corners, 550 x 430 mm apart | [1][4] |
| Battery | 8S LiFePO4, 25.6 V, 105 Ah (about 2.7 kWh, computed) | [5] |
| Computers | Jetson Orin NX (8 GB on the shop page, 16 GB in the roadmap); STM32H723 with micro-ROS | [5][7] |
| Mass | "under 120 kg gross", no breakdown; payload, runtime and lift speed are not published | [6][7] |

## How it works

**Two bases share the repositories, and mixing them up is the main trap.** The platform README, the
mechanical BOM and the production files describe the older one: bent sheet steel (2 mm base, 0.8 mm
sides), with geared motors that turn the wheels through shafts, keys and flange bearings [3]. The
2.0 base keeps the box and replaces that drive with two ZLTECH hub motors, which have holding
brakes, on one ZLAC8015D driver over CAN [3][5].

The bought column stands on a 10 mm aluminium plate that offers two positions, 60 or 110 mm ahead of
the drive axle. On top, a 340 mm length of 60 x 120 mm MISUMI profile holds both arms, 180 mm ahead
of the column's axis, and the head camera rides with them [1]. Three inductive sensors mark stops
for shoulder heights of 1,000, 1,175 and 1,350 mm; there is no continuous height reading [1][5].

The software is ROS 2 Jazzy with Nav2, MoveIt 2 and Gazebo. One URDF joins base, lift and arms, with
the lift as a 0 to 350 mm prismatic joint [2]. Two e-stops cut the motors' power through relays
while the electronics stay on [3][5].

## What it is used for

- The older base is an autonomous mobile robot for logistics and similar transport [3].
- The 2.0 robot is on pre-order as a platform for two-armed work [7]. No use is documented yet.

## Cost and BOM

List prices in euros, without VAT, as summarised from the shop page on 2026-11-05; check them there
[7]. Early orders cost up to 30% less, until 1 January 2027. First dispatch is planned for April
2027.

| Package | DIY kit | Assembled |
|---|---|---|
| Base only | €5,500 | €7,000 |
| Base, lift, arm stand and wiring, no arms | €7,415 | €8,560 |
| The same with two arms, grippers and head camera | €14,600 | €16,600 |

The battery, wireless charger and delivery are extra [7]. The lift with its stand, wiring and 15
hours of support adds €1,560 to €1,915 (computed from [7]). The published BOM has no prices [3].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Older base: sheet parts, assembly, BOM | SolidWorks, STEP, DXF, PDF | [openamr-platform-hw](https://github.com/openAMRobot/openamr-platform-hw) [3] | CERN-OHL-P-2.0 |
| 2.0 robot, revision 23: sheet metal, plates, printed parts, both versions of the whole robot, BOM, assembly guide | STEP, DXF, PDF | [OpenAMRobot_2.0_rev23](https://github.com/openAMRobot/openamr-platform-hw/tree/main/mechanical/cad/OpenAMRobot_2.0_rev23) [8] | CERN-OHL-P-2.0; datasheets are the makers' copyright |
| Lift, arm and camera mounts | Notes with dimensions, not a released design | [openamr-upperbody-hw](https://github.com/openAMRobot/openamr-upperbody-hw) [1] | CERN-OHL-P-2.0 |
| Robot models, ROS 2 packages | URDF, Gazebo, MoveIt 2 | [openamr-upperbody-sw](https://github.com/openAMRobot/openamr-upperbody-sw) [2], [openamr-platform-sw](https://github.com/openAMRobot/openamr-platform-sw) [4] | MIT |
| Documentation | Website | [docs.openamrobot.ai](https://docs.openamrobot.ai) [5] | CC-BY-4.0 |

## Strengths and limits

- **Strengths:** open licences on hardware, software and docs; complete files for a sheet-metal base
  [3] and, on paper, for the whole new robot [8]; a public list of what is not proven [5].
- **Open release gates:** does the lift hold on an e-stop or power loss, how is it driven, and is
  the robot stable with the column in either position [1]. The supplier confirmed 800 N of holding
  force without power in writing; the test on the delivered column is still to do [5].
- **The new drive has little margin.** The motor pair is rated for 100 kg on its drawing and 120 kg
  in the maker's answer; the project's sizing note assumes a 45 kg load on a 10° slope [3]. A 120 kg
  robot would climb about 5° on rated torque and be held on about 6° by the brakes (computed from
  [3]: 2 x 5.5 and 2 x 6 N·m at a 100 mm radius push 110 and 120 N).
- **Do not trust simulated tipping:** the base model's masses add up to 6.7 kg, left over from an
  older export [4].
- The older base still lacks a battery fuse, a battery disconnect and a cooler on the Pi [3].

## What to reuse

- **Sheet steel with rivet nuts:** any laser-cutting shop can make the parts from the DXF files [3].
- **Drive wheels on the centre line, a caster at each corner:** the robot turns on the spot [4].
- **Two column positions in one plate,** to correct the balance without a new chassis [1].
- **An e-stop on the column's fixed part,** outside the cable chain [1].

## Related robots

- [AhaRobot](aharobot.md), [YOR](yor.md), [Nori A3](nori-a3.md): two arms on a lift. See also
  [commercial robots with a lift](reference-lift-column-robots.md).
- Software it builds on: [Nav2](../software/nav2.md) and [micro-ROS](../software/micro-ros.md).

## Sources

1. [openamr-upperbody-hw: README and mounting notes, commit e760126](https://github.com/openAMRobot/openamr-upperbody-hw), accessed 2026-11-05
2. [openamr-upperbody-sw: robot model and software, commit 17cf693](https://github.com/openAMRobot/openamr-upperbody-sw), accessed 2026-11-05
3. [openamr-platform-hw: base CAD, BOM, electrical documents and datasheets, commit 8ed2b06](https://github.com/openAMRobot/openamr-platform-hw), accessed 2026-11-05
4. [openamr-platform-sw: model of the 2.0 base, commit 4926f40](https://github.com/openAMRobot/openamr-platform-sw), accessed 2026-11-05
5. [OpenAMRobot docs site and roadmap, snapshot of 2026-11-02](https://docs.openamrobot.ai), accessed 2026-11-05
6. [OpenAMRobot release discussion](https://github.com/orgs/openAMRobot/discussions/27), accessed 2026-11-05
7. [Botshare shop page for OpenAMRobot](https://botshare.ai/openamrobot), accessed 2026-11-05
8. [openamr-platform-hw: changelog and 2.0 revision 23, commit 0038149](https://github.com/openAMRobot/openamr-platform-hw/blob/main/CHANGELOG.md), accessed 2026-12-23
