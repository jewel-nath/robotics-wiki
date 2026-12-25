---
type: robot
name: Blue Robotics BlueROV2 (ROV)
summary: Blue Robotics' open-frame underwater robot on a cable, a kit of 6 to 8 hours for 100 or 300 m of depth, with open software from the seabed to the laptop; a common base for research on robots that swim on their own.
tags: [raspberry-pi, ros2, gazebo, outdoor]
keywords: [underwater, rov, auv, water-robot, bluerov, blue-robotics, ardusub, blueos, cockpit, navigator, t200, thruster, tether, orca4, marine]
types: [water-robot]
tier: A
drive: [thrusters]
openness: software-only
maker: Blue Robotics
year:
license: {hardware: , software: "AGPL-3.0-only or a custom licence (BlueOS, Cockpit); GPL-3.0 (ArduSub)", docs: }
links: {repo: "https://github.com/bluerobotics/BlueOS", docs: "https://bluerobotics.com/learn/bluerov2-assembly/", cad: "https://bluerobotics.com/store/rov/bluerov2/", paper: , site: "https://bluerobotics.com/store/rov/bluerov2/", shop: "https://bluerobotics.com/store/rov/bluerov2/"}
specs: {arms: , dof: 5, payload_kg: 1.2, reach_mm: , mass_kg: 11.5, size_mm: "457 x 338 x 254", speed_mps: 1.5, runtime_h: 2}
stack: {actuators: "6 x Blue Robotics T200 thrusters with Basic ESCs (8 in the Heavy version)", mcu: , compute: [raspberry-pi, "Raspberry Pi 4 (2 GB) under a Blue Robotics Navigator board"], sensors: ["IMU and compass on the Navigator", "Bar30 depth and temperature sensor", "leak sensor", "1080p low-light camera on a tilt", "current and voltage sensor"], ros2: community}
models:
  - {format: [sdf], shows: "BlueROV2 and Heavy, Gazebo Harmonic", url: "https://github.com/clydemcqueen/bluerov2_gz/tree/main/models", license: MIT}
  - {format: [sdf], shows: "robot with sonar and camera, Gazebo Harmonic", url: "https://github.com/clydemcqueen/orca4/tree/main/orca_description/models/orca4", license: MIT}
  - {format: [urdf], shows: "BlueROV2 and Heavy, ROS 2", url: "https://github.com/Robotic-Decision-Making-Lab/blue/tree/main/blue_description/description", license: MIT}
cost: {type: kit, usd: 5200, as_of: 2026-12-25, source: "https://bluerobotics.com/store/rov/bluerov2/"}
build: {difficulty: 1, hours: 8, print_hours: }
maturity: {last_commit: 2026-12-21, stars: 482, active: true}
use_cases: [research, education, teleop, industry]
evidence: researched
last_verified: 2026-12-25
---

# Blue Robotics BlueROV2

A robot for work under water that a pilot steers over a cable, which is called an ROV. It comes as a kit, partly assembled [1]. Its frame is
open on all sides, so a gripper, a sonar or an extra battery is screwed on where it is needed. The software is open, a Raspberry Pi 4 runs it,
and labs use it as the base of robots that swim on their own [1][4][5]. If you want a robot in the water and not a year of sealing work, start
here.

## Specs

| Item | Value | Source |
|---|---|---|
| Size | 457 x 338 x 254 mm | [1] |
| Mass in air | 11 to 12 kg with ballast and battery (the frontmatter takes the middle); 9 to 10 kg without | [1] |
| Depth | 100 m with acrylic tubes, 300 m with aluminium ones (maker's ratings) | [1] |
| Speed | 1.5 m/s forward (maker's claim) | [1] |
| Thrust | 9 kgf forward and sideways, 7 kgf up and down (maker's claims) | [1] |
| Payload | 1.2 kg with four lights, 1.4 kg without lights | [1] |
| Battery | About 2 hours of normal use with the 15.6 Ah battery (maker's claim) | [1] |
| Cable | 25 to 300 m | [1] |
| Thrusters | 6 x T200; the Heavy upgrade has 8 and controls all six directions | [1] |

With six thrusters it moves forward, sideways and up, and turns and rolls: `dof: 5` is our own count, because the maker gives six directions
only to the Heavy version [1].

## How it works

### Mechanics and actuation

Two watertight tubes hold electronics and battery. Four thrusters stand at an angle, so together they push in every level direction, and two
push up and down [1]. Foam and steel weights are balanced until the robot nearly floats by itself: then the motors only steer, and the battery
lasts.

### Electronics and firmware

A Navigator board sits on the Raspberry Pi 4. It has the motion sensor, compass, a leak sensor and 16 outputs for thrusters, lights and
grippers [1]. Outside sits a pressure sensor that measures depth [1].

### Software and control

- **BlueOS** runs on the Raspberry Pi. It looks after the autopilot, camera and cable, and takes extensions in containers [1][2].
- **ArduSub**, part of [ArduPilot](../software/firmware/ardupilot.md), holds depth and heading [1].
- **Cockpit** on the laptop shows the picture and sends the gamepad's commands [1].
- **ROS 2** comes from the community: `blue` is a set of packages for underwater robots with ArduSub, and `orca4` turns the robot
  into one that swims on its own, with [Nav2](../software/navigation/nav2.md) [4][5]. Both are MIT.

### Simulation

`bluerov2_gz` has the base and the Heavy version for [Gazebo](../software/simulation/gazebo.md) Harmonic, with ArduSub in the loop. Its author
calls it a proof of concept [6]. We found no licence file in it.

## What it is used for

The maker names inspection, search and recovery, fish farms, environmental research and photogrammetry [1]. Research code on GitHub uses it for
work on autonomy [4][5].

## Cost and BOM

From **$5,200.00** in the maker's shop on 2026-12-25 (type `kit`) [1]. Cable, battery, charger, lights, gamepad and laptop are choices or come on
top, so plan more than that. A comparison: [OpenMantaClaus](openmantaclaus.md) is a small robot from similar parts that you build yourself.

## Building it

6 to 8 hours with hand tools; no soldering and no potting [1][3]. The step that matters is the vacuum test: a hand pump sucks the air out of the
closed tubes, and when the pressure holds, water will stay out. The guide does it before the wiring, when a leak is easy to find [3].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| BlueOS | Python, web | [BlueOS](https://github.com/bluerobotics/BlueOS) [2] | AGPL-3.0-only or a custom licence, by its SPDX line; the sentence above it says GPLv3 |
| ArduSub | C++ | [ArduPilot](../software/firmware/ardupilot.md) | GPL-3.0 |
| 3D models of the robot | Zip files | Product page [1] | None stated |
| Boards, thrusters | Closed; the T200 is patented | [1] | |

## Safety

- **Never close a wet tube, and test for leaks before every dive.** Water in the battery tube can start a fire. A tube that leaked at depth may
  hold pressure: open it slowly, away from your face.
- Keep fingers, hair and cables out of the thrusters: they start without warning when the autopilot corrects.
- The cable can catch divers and propellers. Let nobody swim near it, and have one person who only minds the cable.
- Large lithium batteries: see [batteries](../components/power/battery.md).

These four are our own advice, apart from the vacuum test [3].

## Strengths and limits

- **Strengths:** a kit without sealing work [3]; open software in active work [2]; ROS 2 and Gazebo from the community [4-6]; spare parts sold one
  by one.
- **Limits:** the price; no position under water, where GPS does not reach, without a costly sonar sensor; six thrusters cannot hold every
  angle [1].

## What to reuse

- The vacuum test, for any watertight box.
- An open frame with everything screwed to flat panels, so each user adds tools without new parts.
- One small computer that carries the autopilot, camera and web page, with extensions in containers.

## Related robots

- [OpenMantaClaus](openmantaclaus.md): a cheap robot of the same family of parts, which swims on its own.
- [LoCO AUV](loco-auv.md): an open research design with two cameras.
- [BlueBoat](blueboat.md): the same maker's boat, with the same computer and software.

## Sources

1. [Blue Robotics: BlueROV2, product page with specifications](https://bluerobotics.com/store/rov/bluerov2/), accessed 2026-12-25
2. [BlueOS repository: LICENSE.md and last push](https://github.com/bluerobotics/BlueOS), accessed 2026-12-25
3. [Blue Robotics: BlueROV2 assembly guide](https://bluerobotics.com/learn/bluerov2-assembly/), accessed 2026-12-25
4. [blue: ROS 2 packages for underwater vehicles with ArduSub](https://github.com/Robotic-Decision-Making-Lab/blue), accessed 2026-12-25
5. [orca4: a ROS 2 underwater robot on the BlueROV2](https://github.com/clydemcqueen/orca4), accessed 2026-12-25
6. [bluerov2_gz: BlueROV2 in Gazebo Harmonic](https://github.com/clydemcqueen/bluerov2_gz), accessed 2026-12-25
