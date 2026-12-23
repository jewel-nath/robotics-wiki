---
type: robot
name: YOR
summary: Open two-armed mobile robot from NYU, UC Berkeley and CUNY, with four swerve modules, a standing-desk lift and two bought AgileX PiPER arms, about $9,242 in parts; MIT code and a step-by-step build guide, but no hardware licence stated.
tags: [bimanual, swerve, maxswerve, lift, agilex-piper, nero, meta-quest, teleoperation, imitation-learning, slam]
category: mobile-manipulator
tier: B
openness: partial
maker: "New York University, UC Berkeley and CUNY"
year: 2026
license: {hardware: , software: MIT, docs: }
links: {repo: "https://github.com/YOR-robot/YOR", docs: "https://build.yourownrobot.ai/", cad: "https://yourownrobot.ai/#build", paper: "https://arxiv.org/abs/2602.11150", site: "https://yourownrobot.ai"}
specs: {dof: 18, payload_kg: , reach_mm: , mass_kg: , size_mm: "430 x 345 footprint", speed_mps: , runtime_h: }
stack: {actuators: "REV NEO Vortex (drive) and NEO 550 (steer) in four REV 3 in MAXSwerve modules; FlexiSpot E6 desk column on a BTS7960; two AgileX PiPER arms; Dynamixel XL430 grippers", mcu: "Raspberry Pi Pico (lift)", compute: "Raspberry Pi 5 (16 GB); Jetson Orin NX for optional SLAM", sensors: ["two iPhones as wrist cameras", "ZED 2i head camera (optional)", "single-channel encoder on the lift"], sim_models: ["MuJoCo (YOR repository)"], ros2: }
cost: {type: bom, usd: 9241.86, as_of: 2026-11-05, source: "https://docs.google.com/spreadsheets/d/1GDxBS6ucfL-fw-ZQtKJndYl2ijbO_JREO6FNqKc-5tE/edit?gid=0#gid=0"}
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-03-09, stars: 117, active: true}
use_cases: [teleop, imitation-learning, data-collection, mobile-manipulation, research]
evidence: researched
last_verified: 2026-11-05
sources:
  - {url: "https://arxiv.org/abs/2602.11150", title: "YOR: Your Own Mobile Manipulator for Generalizable Robotics", accessed: 2026-11-05}
  - {url: "https://yourownrobot.ai", title: YOR project site, accessed: 2026-11-05}
  - {url: "https://build.yourownrobot.ai/", title: YOR build guide, accessed: 2026-11-05}
  - {url: "https://docs.google.com/spreadsheets/d/1GDxBS6ucfL-fw-ZQtKJndYl2ijbO_JREO6FNqKc-5tE/edit?gid=0#gid=0", title: YOR parts list spreadsheet, accessed: 2026-11-05}
  - {url: "https://github.com/YOR-robot/YOR", title: "YOR code repository, commit 2cc6dd2", accessed: 2026-11-05}
  - {url: "https://www.revrobotics.com/rev-21-3005/", title: "REV 3 in MAXSwerve module (REV-21-3005)", accessed: 2026-11-05}
---

# YOR

YOR ("Your Own Robot") is a wheeled robot with two bought arms on a standing-desk lift, over a base of
four swerve modules. NYU, UC Berkeley and CUNY designed it for labs to build for under $10,000 [1]. It
comes with a step-by-step build guide, a parts list with suppliers and MIT code [3][4][5], but no licence
for the hardware was found in any of its sources: ask the authors before you sell anything based on it.

## Specs

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 18 counted: base 3 (x, y, turn), lift 1, arms 2 x 6, grippers 2 | [1][4] |
| Footprint | 430 x 345 mm; height, mass and payload not published | [1] |
| Lift | One FlexiSpot E6 desk column: 635 mm at 35 mm/s, self-locking; shoulders 0.60 to 1.24 m high | [1] |
| Arms | Two AgileX PiPER, 6 DoF, 4.2 kg and $2,500 each; the guide also has a plate for 7-DoF NERO arms | [1][3] |
| Base | Four REV 3 in MAXSwerve modules, a NEO Vortex driving and a NEO 550 steering each | [1][4] |
| Speed | 1.5 m/s mechanical; software cap 0.25 m/s in the paper, but 1.0 m/s by default in the code | [1][5] |
| Battery | 24 V, 20 Ah LiFePO4; running time not published | [4] |
| Computer | Raspberry Pi 5 (16 GB) and a Raspberry Pi Pico for the lift; a Jetson Orin NX for optional SLAM | [4] |

Figures from the paper [1] and the guide [3] were read through an automated summary: check them in the
originals before you design around one.

## How it works

The swerve modules sit at the corners of an aluminium extrusion frame, for the widest support, with the
battery, power parts and computer low in the middle [1]. The paper's module centres are 304 x 212 mm apart
(computed from its half-spacings), but the code uses 0.170 and 0.1225 m [1][5]: measure your frame and set
the code to match. The code drives all eight motors through SPARK Flex controllers over CAN and leaves
them in coast mode, so nothing brakes the wheels when commands stop [5].

The Pico drives the desk column's motor at full power through a BTS7960. Its encoder uses one channel, so
the direction comes from the last command, at 0.20018 mm a count. It finds both ends by driving until the
encoder stops for 100 ms: software protection only, with no limit switch or current limit in the guide [3].

The arms bolt to one 4.7 mm stainless steel plate with two 45° bends, on eight M5 x 25 mm bolts, and the
plate bolts to the column's top [3]. Each custom gripper runs on a Dynamixel XL430 and carries an iPhone
as its camera [1][4]. The Pi runs a 200 Hz control loop with task-space inverse kinematics and compliant
arms [1]. The operator uses a Meta Quest 3 or 3S: controllers for the arms, grip buttons for the lift and
joysticks for the base [1]. The repository adds a MuJoCo simulation, a ZED node and navigation [5].

## What it is used for

- Teleoperation and collecting demonstrations. A VQ-BeT policy trained on 100 of them did a recycling
  task in 9 of 10 trials; the failure was odometry drift while the head camera was blocked (authors'
  test) [1].
- Navigation: after ten loops the robot returned to its marks within 12 mm, though the paper states its
  positional accuracy as 50 mm (authors' test) [1].
- Videos show it loading a dishwasher and watering plants [2].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Robot without SLAM | 9,241.86 | BOM | read 2026-11-05 | [4] |
| SLAM option: Jetson Orin NX computer and ZED 2i | 1,556.00 | BOM | read 2026-11-05 | [4] |

The arms take $5,199.50, the four modules $2,700, power $488.88, the frame $275.25, computing $261.25, the
lift $175 and small hardware $141.98 [4]. The totals do not all agree: the sheet's total with SLAM is $34.34
below the sum of its lines, and it lists the USB hub twice [4]; the paper gives $9,207.52 in a table and
about $9,250 in its text [1]. The sheet pays $675 a module, with no separate motors or controllers, where
REV sells the bare module for $275 [4][6]: make sure your order includes them.

## Building it

**Difficulty 3:** bought arms, modules and lift on an extrusion frame, but a 24 V system with CAN motor
controllers to set up.

- **Frame:** the guide gives no bolt torques and no overall size. Test all four swerve modules before you
  close the frame: taking one out later is "difficult and time-consuming" [3].
- **Power:** the e-stop is on its normally closed contact and cuts the main rail. The swerve controllers
  get eight 10 A fuses, the Orin and the gripper adapter two 5 A fuses [3].
- **Motor controllers:** drive motors take CAN IDs 1 to 4, steering motors 5 to 8. Set each up over USB-C
  with REV's tool, on firmware 25.X.X, with two 120 Ω terminators on the bus [3].
- **Printing:** 16 cover plates, controller plates, converter mounts and a cable tray; print time is not
  stated [3].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Code | Control, simulation, teleoperation, navigation | [YOR-robot/YOR](https://github.com/YOR-robot/YOR) [5] | MIT |
| Parts list | Spreadsheet with supplier links | Google Sheets [4] | Not stated |
| Build guide | Eight chapters online | [build.yourownrobot.ai](https://build.yourownrobot.ai/) [3] | Not stated |
| CAD | Viewer on the site and a Google Drive folder; none in the repository | [yourownrobot.ai](https://yourownrobot.ai) [2] | Not stated |

## Strengths and limits

- **Strengths:** little to machine beyond one bent plate; a build guide that covers wiring, fuses and an
  e-stop; a simulation; two arms and a lift for under $10,000 in parts.
- **Limits:** no published height, mass, payload or running time; a lift with no limit switch or current
  limit; wheels that coast; module spacing, speed cap and prices that differ between paper, code and
  sheet; no hardware licence; four commits, the last in March 2026 [5].

## What to reuse

- An e-stop on its normally closed contact that cuts the main rail, and a fuse for each motor controller.
- A desk column as the lift: $175 with its motor driver [4]. Add a limit switch and a current limit.
- One bent steel plate to carry two bought arms on the column.

## Related robots

- [MABEL](mabel.md): a later, harder build with three swerve modules, a waist and 17-DoF hands, on a
  desk-column lift like YOR's.
- [Stanford TidyBot and TidyBot++](tidybot.md): another open holonomic base, on powered casters.
- [Mobile ALOHA](mobile-aloha.md): two-armed teleoperation on a wheeled base without a lift.

## Sources

1. [YOR: Your Own Mobile Manipulator for Generalizable Robotics](https://arxiv.org/abs/2602.11150), accessed 2026-11-05
2. [YOR project site](https://yourownrobot.ai), accessed 2026-11-05
3. [YOR build guide](https://build.yourownrobot.ai/), accessed 2026-11-05
4. [YOR parts list spreadsheet](https://docs.google.com/spreadsheets/d/1GDxBS6ucfL-fw-ZQtKJndYl2ijbO_JREO6FNqKc-5tE/edit?gid=0#gid=0), accessed 2026-11-05
5. [YOR code repository, commit 2cc6dd2](https://github.com/YOR-robot/YOR), accessed 2026-11-05
6. [REV 3 in MAXSwerve module (REV-21-3005)](https://www.revrobotics.com/rev-21-3005/), accessed 2026-11-05
