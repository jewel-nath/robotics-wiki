---
type: robot
name: MABEL
summary: Open 56-DoF mobile two-armed robot from NYU with a three-module swerve base, a desk-column lift, back-drivable arms and tendon hands, about $8,056 in parts for the cheapest build; its base firmware, print files and power design are not in the release.
tags: [bimanual, swerve, lift, openarm, orca-hand, damiao, vision-pro, whole-body, teleoperation, mujoco, lerobot, tip-over]
category: mobile-manipulator
tier: A
openness: full
maker: "New York University (CREO), University of Toronto and LAAS-CNRS"
year: 2026
license: {hardware: CERN-OHL-S-2.0, software: Apache-2.0, docs: CC-BY-4.0}
links: {repo: "https://github.com/robotmabel/open_mabel", docs: "https://robotmabel.github.io/website/docs/", cad: "https://github.com/robotmabel/open_mabel/tree/main/hardware", paper: "https://arxiv.org/abs/2611.04083", site: "https://robotmabel.github.io/website/"}
specs: {dof: 56, payload_kg: , reach_mm: , mass_kg: 61.8, size_mm: "490 x 490 x 1160-1800", speed_mps: 1.0, runtime_h: 4}
stack: {actuators: "REV NEO and NEO 550 in three REV 3 in MAXSwerve modules; FlexiSpot E7 Pro desk column on a BTS7960; Damiao DM-J10422P (torso), DM-J8009P, DM-J4340 and DM-J4310 (arms), DM-J4310 (neck yaw); Dynamixel 2XL430-W250-T (neck pitch and roll); Feetech HL-3915 and HL-3930 (hands)", mcu: "two Teensy 4.1 (base; arms, torso and neck) and a Raspberry Pi Pico (lift)", compute: "Raspberry Pi 5, Jetson Orin NX or Jetson AGX Thor by build tier; the robot code is set up for a Jetson AGX Thor", sensors: ["stereo head camera", "two wrist cameras", "2D lidar", "RealSense D435i base camera (Maximum build)", "BNO085 IMU on the base board (no released firmware reads it)"], sim_models: ["MJCF (mabel_full.xml, the master model, with ORCA hands)", "URDF generated from it (ros/src/mabel_description)"], ros2: jazzy}
cost: {type: bom, usd: 8056.03, as_of: 2026-07-31, source: "https://github.com/robotmabel/open_mabel/tree/main/hardware/bom"}
build: {difficulty: 5, hours: , print_hours: }
maturity: {last_commit: 2026-12-18, stars: 86, active: true}
use_cases: [teleop, imitation-learning, data-collection, mobile-manipulation, research]
evidence: researched
last_verified: 2026-11-24
sources:
  - {url: "https://arxiv.org/abs/2611.04083", title: "MABEL: An Open Anthropomorphic Mobile Bimanual Platform for Teleoperation and Learning", accessed: 2026-11-05}
  - {url: "https://github.com/robotmabel/open_mabel", title: "open_mabel repository, commit 2f9229f", accessed: 2026-11-09}
  - {url: "https://github.com/robotmabel/open_mabel/tree/main/hardware/bom/data", title: "MABEL bill of materials data (CSV)", accessed: 2026-11-05}
  - {url: "https://robotmabel.github.io/website/hardware.html", title: "MABEL site, hardware page", accessed: 2026-11-24}
  - {url: "https://robotmabel.github.io/website/", title: "MABEL site, overview", accessed: 2026-11-24}
  - {url: "https://robotmabel.github.io/website/docs/", title: "MABEL build guide", accessed: 2026-11-09}
  - {url: "https://robotmabel.github.io/website/order.html", title: "MABEL site, order page", accessed: 2026-11-05}
  - {url: "https://github.com/robotmabel/website", title: "MABEL website repository, with the Wiring Guide PDF", accessed: 2026-11-24}
  - {url: "https://robotmabel.github.io/website/simulation.html", title: "MABEL site, simulation page", accessed: 2026-11-24}
  - {url: "https://docs.openarm.dev/", title: "OpenArm documentation, versions 1.0 and 2.0", accessed: 2026-11-06}
  - {url: "https://github.com/orcahand/orcahand_hardware", title: "ORCA Hand hardware repository", accessed: 2026-11-06}
  - {url: "https://www.revrobotics.com/rev-21-1650/", title: "REV: NEO Brushless Motor V1.1 (REV-21-1650)", accessed: 2026-12-23}
  - {url: "https://github.com/robotmabel/open_mabel/tree/bc27966/hardware/sheet_metal", title: "open_mabel: sheet-metal files and v4 upper assembly, commit bc27966 (2026-12-18)", accessed: 2026-12-23}
---

# MABEL

An open, wheeled, two-armed robot with a human-like upper body: a swerve base, a desk-column lift, a
pitching torso, a moving head, two 7-DoF arms and two 17-DoF hands [1]. New York University, the
University of Toronto and LAAS-CNRS released it in November 2026 [1][2]. There is much to learn from it,
but its files alone are not enough to build it: read [Building it](#building-it) before you order parts.

## Specs

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 56: base 3 (x, y, turn), lift 1, torso 1, neck 3, arms 2 x 7, hands 2 x 17; 59 actuators | [1] |
| Size | Base 0.49 x 0.49 m; height 1.16 to 1.80 m; wheels on a 0.34 x 0.35 m triangle | [1] |
| Mass | 61.8 kg (authors; not said to be weighed); the simulation model adds up to 61.75 kg | [1][2] |
| Vertical reach | Fingertips from the floor to 2.23 m (computed by the authors on the model) | [1][5] |
| Lift | 0.635 m; about 37 mm/s up and 36 mm/s down at full power, measured by the authors on NOVA, their other robot | [1][2] |
| Torso | Pitches from −60° to +15°; motor rated 100 N·m, 400 N·m peak | [1][2] |
| Payload per arm | "Model load limit" about 3.5 kg, at no stated reach (paper); 6.0 kg peak (parts list) | [1][3] |
| Payload, arm straight out | About 0.4 to 1.0 kg continuously, 2 to 3 kg briefly (computed from [2], see below) | [2] |
| Arm accuracy | Median repeatability 1.65 mm, best 0.46 mm; path shape held to 3.7 to 6.7 mm RMS, or 15 to 19 mm with time lag (authors' tests; position from the joint encoders, so backlash does not show) | [1][4] |
| Wheel odometry | 13.5 mm RMS from the ZED camera's tracking over 5.72 m, 17.7 mm over 1.55 m (authors' test) | [1] |
| Speed | Software cap 1.0 m/s and 2.0 rad/s; forward, the tip check allows 0.80 m/s with the lift down and 0.47 m/s with it up (computed from the constants in [2]) | [9][2] |
| Running time | About 4 h on a 24 V pack, about 2 h on 40 V power-tool batteries (authors; test not described) | [1] |
| Video delay | 137 ± 5 ms from camera to headset over the robot's own Wi-Fi (authors' test) | [1] |

**Payload.** With the arm level and straight (0.52 m from shoulder to palm, hand on), gravity alone uses
about 5 to 7 N·m of a DM-J4340 motor's 9 N·m rating, depending on how the elbow is turned. The computed
row is what the motors' rated (20, 9 and 3 N·m) and peak torques (40, 27 and 7 N·m) leave [2]. The 6.0 kg
matches OpenArm's one-second peak; its one-minute rating is 4.1 kg, and both include the end effector [10].

## How it works

### Mechanics and actuation

- **Base:** three REV 3 in MAXSwerve modules in a triangle, so every wheel stays on the floor. This saves
  about $700 against four modules but leaves a smaller support area [1]. The code puts the centre of mass
  78 mm behind the line between the front wheels, so the robot tips forward at about 12° with the lift
  down and 7° with it up (computed from [2]).
- **Lift:** one column of a FlexiSpot E7 Pro standing desk, driven by a Raspberry Pi Pico and a BTS7960
  with an encoder. By the firmware's notes, the load cannot turn its leadscrew [2][3].
- **Torso and arms:** a Damiao DM-J10422P pitches the upper body. The arms are OpenArm v1.1 joints in new
  housings: from the shoulder, two DM-J8009P, two DM-J4340 and three DM-J4310 each [2]. On the model an
  arm weighs about 6.0 kg, 7.1 kg with its hand (computed from [2]). Torso and arms are back-drivable [1].
- **Hands:** the ORCA Hand v1, 16 finger joints on tendons and a wrist, on Feetech bus servos [2][11].
  The wrist also takes an OpenArm gripper [1], but only the arm board's firmware has a channel for it: the
  hardware layer drives just the seven arm joints, and the full model has no gripper [2].
- **Neck:** a DM-J4310 turns the head and one Dynamixel 2XL430-W250-T tilts and rolls it [2].

### Electronics and firmware

- Two Teensy 4.1 boards, one for the base and one for the arms, torso and neck, link to the robot computer
  by Ethernet; the lift's Pico and the hand servos link by USB [2]. By the paper and the arm firmware, both
  Teensys use the same carrier board [1][2]. It has no fuse, switch or reverse-polarity protection: 24 V
  goes straight to its outputs [2].
- If the host stops, the arm board damps the joints after 150 ms and turns the motors off after 250 ms.
  The lift has no such timer and runs on to its last target, and the hands keep their torque [2].

### Software and control

- One process owns every device and one controller checks every motion; the Vision Pro app, iPhone,
  browser, gamepad, navigation and learned policies all send the same messages to one gateway [2].
- Vision Pro tracking of head, wrists and fingers drives the whole body [1]. Base commands pass a
  tip-over check that uses the lift height, but not the torso angle. ROS 2 Jazzy does mapping and
  navigation, with a lidar or with visual SLAM [2].
- The paper says the software is validated on a Raspberry Pi 5, Jetson Orin and Jetson Thor; the repository
  has scripts and tuning only for a Jetson AGX Thor [1][2]. The cheapest build runs policies off the robot [3].

### Simulation

`simulation/mabel_mujoco/models/mabel_full.xml` is the master model; the URDF and the tip constants come
from it. The release has 30 MuJoCo scenes, where the paper and the site say 35 [1][2][9]. The paper also
names an Isaac Lab model, but the repository's Isaac Lab code trains NOVA, and no USD of MABEL is there [1][2].

In a run of the published simulator on Linux (2026-11-09), the README's steps were not enough [2]. The
gateway imports a package, `animation_demo`, that the repository does not hold; FastAPI, uvicorn, psutil
and h5py are in no requirements file; the camera server needs `MUJOCO_GL=egl`, which no launcher sets;
and the studio looks for its navigation code in `web_gui/server/`, not `server/`, so navigation stays
off. With those fixed, the base, arms, cameras and a navigation goal all worked.

## What it is used for

- Whole-body teleoperation and recording demonstrations, in simulation or on the robot [1][2].
- Imitation learning: ACT, trained on 80 recorded takes, put a small object on a plate in 8 of 10 trials.
  The takes were mostly upper-body, so this tests the pipeline, not mobile manipulation [1].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Essential build, Raspberry Pi 5 | 8,056.03 | BOM | 2026-07-31 | [3] |
| Recommended build, Jetson Orin NX 16 GB | 9,283.03 | BOM | 2026-07-31 | [3] |
| Maximum build, Jetson AGX Thor and depth cameras | 14,721.06 | BOM | 2026-07-31 | [3] |

The part common to all builds costs $7,650.05: arms 34%, base 25%, hands 16%, lift and torso 12% [3]. The
totals leave out shipping, tax, labour and $528 to $1,118 of open items (computed from [3]): two Teensys,
hand frames and tendons, circuit boards, a USB-CAN adapter, an e-stop and a microphone. The arm harness
is priced as 865 yuan from Taobao; if that was in dollars, every total rises by $740.93 [3].

## Building it

**Difficulty 5:** bent sheet metal, large printed housings, tendon hands, motors on several buses and a
base whose robot firmware is not released. The authors built a second robot in about two weeks from
parts to tested machine [1]; the site says "one weekend" [4]. What the files lack or contradict (commit
2f9229f, and [13] for sheet metal and CAD):

| Item | What the files say | Source |
|---|---|---|
| **Base firmware** | The README has you flash `firmware/swerve_drive`, whose own README says it does not speak the robot software's protocol. The firmware that does is not released | [2] |
| **Base motor controllers** | Parts list: two SPARK MAX a module. Build guide: a SPARK Flex and a SPARK MAX. CAD and bench scripts: SPARK Flex | [2][3][6] |
| **Base supply** | Wiring Guide: 12 V from one buck converter. Carrier board: 24 V to each module | [2][8] |
| **Battery, fuses, wires** | Battery is "Main pack", 2 at $46.81, with no chemistry, voltage, capacity or connector. Fuse ratings and wire sizes are left out on purpose: measure your stall currents first | [3][8] |
| **Emergency stop** | Order page: a hardware e-stop cuts every actuator. Build guide: the build has none, so fit one ($30 to $80) before powering the arms | [6][7] |
| **Neck servos** | Parts list and arm firmware: one 2XL430-W250-T. Build guide: two XC330-T181 | [2][3][6] |
| **Sheet metal** | Flat patterns (DXF) for all seven designs came out in November and December 2026, with the stock to use: 5052-H32 in 3.2 mm, 6.3 mm for the torso plate, 1/8 in for the lower base. The CAD still draws that base sheet 6.0 mm thick, and the published quotes ($450 for one robot) are for 2.0 mm stock: ask for new ones | [2][13] |
| **Printed parts** | STEP of the whole robot and, since December 2026, of a newer upper body; no STL or 3MF of MABEL's own parts and no print settings. The guide points to arm-housing STLs that are not there, and the whole robot's front body cover is not a valid solid | [2][6][13] |

- **Buying the base:** REV's bundle of motors and controllers in the parts list was out of stock on
  2026-11-05, and its page was gone on 2026-12-23. The NEO V1.1 drive motor was out of stock on that day
  too [12]: plan for a newer drive motor.
- **Motor settings:** untuned, the authors' wheels reached about half the commanded speed, and two of
  three dropped out above 1.5 m/s commanded; set their feed-forward gain and current limits in REV's tool.
  Check each Damiao motor's ranges in the maker's tool: a mismatch silently rescales every command. The
  neck servo line is 5 V logic, which the Teensy does not tolerate: add a level shifter [2].
- **Tools and checks:** two or three 3D printers, one with a large bed, for about a week of printing
  (authors' estimate); a bench supply with a current limit; about 60 Ω across each CAN chain; a powered
  USB port for the lidar. The two wrist cameras share one hub, which holds them to about 15 Hz [6].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD, sheet metal, parts list | STEP; DXF; CSV and PDF | [hardware/](https://github.com/robotmabel/open_mabel/tree/main/hardware) | CERN-OHL-S-2.0 |
| Carrier board | KiCad and Gerbers; the robot needs two, one for the base and one for the upper body [1] | [electrical/](https://github.com/robotmabel/open_mabel/tree/main/electrical) | CERN-OHL-S-2.0 |
| Firmware | Arms, lift and hand tools; for the base, a reference only | [firmware/](https://github.com/robotmabel/open_mabel/tree/main/firmware) | Apache-2.0 |
| Software and models | Hardware layer, controller, gateway, ROS 2, web studios, apps as source, MJCF, URDF | [open_mabel](https://github.com/robotmabel/open_mabel) | Apache-2.0; third-party assets keep theirs |
| Arms | OpenArm CAD | OpenArm [10] | CERN-OHL-S-2.0 |
| Hands | ORCA Hand CAD | ORCA [11] | CC BY 4.0 |

Under CERN-OHL-S-2.0, if you pass on a robot or files based on this design, you must share your changes.

## Strengths and limits

- **Strengths:** one model, one controller and one message format for simulation and robot; soft,
  back-drivable arms; published repeatability, path and delay tests [1][2].
- **Failing tests:** in a run of the published controller tests (2026-11-08), 317 passed, 25 failed and 4
  stopped on a folder path from the authors' computer. The same 25 failed on 2026-11-30: changing the
  control mode moved the torso up to 14.6° and a wrist 16.3°, where the test allows 0.25°; with the
  self-collision guard on, an arm went 24.6 mm into the body's guard shape; and one gravity term, built on
  a mount angle 22.2° off the model's, made an arm droop more. Three fail on any MuJoCo from 3.10 [2].
- **Limits:** a small payload at reach; a narrow support triangle, with no tip test on real hardware
  reported [2]; a slow lift, by the authors' own account [1]; hands whose printed frames wear fastest [3].

## What to reuse

- One process that owns the hardware and one gate for every motion, so no input can skip the checks [2].
- Speed limits that fall as the lift rises, from a fit of the centre of mass [2].
- Joint targets kept 0.05 rad short of each measured stop, where a parked joint stalled and overheated [2].
- A standing-desk column as a lift, about $425 with its Pico and driver (computed from [3]).
- Arm power split into three lines by joint group, so a loose plug costs one group, not the arm [8].

## Related robots

- [YOR](yor.md): four swerve modules and two bought arms on a desk lift, which MABEL's follows [1].
- [Stanford TidyBot and TidyBot++](tidybot.md): an open powered-caster base for one bought arm.
- [Mobile ALOHA](mobile-aloha.md) and [XLeRobot](xlerobot.md): two-armed robots without a lift, at about
  $32,000 and $660 in the authors' comparison; [AhaRobot](aharobot.md) adds a lift for about $1,000 [5].
- [Wheeled robots with a lift, from their makers' pages](reference-lift-column-robots.md): the same body
  plan, closed.

## Sources

1. [MABEL: An Open Anthropomorphic Mobile Bimanual Platform for Teleoperation and Learning](https://arxiv.org/abs/2611.04083), accessed 2026-11-05
2. [open_mabel repository, commit 2f9229f](https://github.com/robotmabel/open_mabel), accessed 2026-11-09
3. [MABEL bill of materials data (CSV)](https://github.com/robotmabel/open_mabel/tree/main/hardware/bom/data), accessed 2026-11-05
4. [MABEL site, hardware page](https://robotmabel.github.io/website/hardware.html), accessed 2026-11-24
5. [MABEL site, overview](https://robotmabel.github.io/website/), accessed 2026-11-24
6. [MABEL build guide](https://robotmabel.github.io/website/docs/), accessed 2026-11-09
7. [MABEL site, order page](https://robotmabel.github.io/website/order.html), accessed 2026-11-05
8. [MABEL website repository, with the Wiring Guide PDF](https://github.com/robotmabel/website), accessed 2026-11-24
9. [MABEL site, simulation page](https://robotmabel.github.io/website/simulation.html), accessed 2026-11-24
10. [OpenArm documentation, versions 1.0 and 2.0](https://docs.openarm.dev/), accessed 2026-11-06
11. [ORCA Hand hardware repository](https://github.com/orcahand/orcahand_hardware), accessed 2026-11-06
12. [REV: NEO Brushless Motor V1.1 (REV-21-1650)](https://www.revrobotics.com/rev-21-1650/), accessed 2026-12-23
13. [open_mabel: sheet-metal files and v4 upper assembly, commit bc27966](https://github.com/robotmabel/open_mabel/tree/bc27966/hardware/sheet_metal), accessed 2026-12-23
