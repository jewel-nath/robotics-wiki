---
type: robot
name: OpenMantaClaus
summary: One builder's underwater robot from bought tubes, five thrusters, a Raspberry Pi and a USB webcam, second at the SAUVC 2026 contest; the parts list, wiring and ROS 2 code are open, for about 2,500 Australian dollars.
tags: [ros2, raspberry-pi, slam, computer-vision, docker]
keywords: [underwater, auv, water-robot, mantaclaus, sauvc, ardusub, blueos, navigator, mavros, ekf-slam, yolo, tflite, competition, monocular]
types: [water-robot]
tier: B
drive: [thrusters]
openness: full
maker: Kushagra Javeri
year: 2026
license: {hardware: Apache-2.0, software: Apache-2.0, docs: Apache-2.0}
links: {repo: "https://github.com/kushagra77/OpenMantaClaus", docs: "https://github.com/kushagra77/OpenMantaClaus/blob/HEAD/docs/architecture.md", cad: "https://grabcad.com/library/mantaclaus-auv-1", paper: "https://github.com/kushagra77/OpenMantaClaus/blob/HEAD/docs/paper/paper.pdf", site: , shop: }
specs: {arms: , dof: 5, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "5 thrusters: 2 forward, 3 upward, with ESCs; one underwater servo that drops a ball", mcu: , compute: [raspberry-pi, "Raspberry Pi 4B (8 GB) under a Blue Robotics Navigator board"], sensors: [usb-camera, "eMeet USB webcam", "OpenMV H7 camera for the floor (optional)", "depth sensor", "IMU on the Navigator"], sim_models: [], ros2: official}
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 3, hours: , print_hours: }
maturity: {last_commit: 2026-11-29, stars: 31, active: true}
use_cases: [competition, research, navigation, education]
evidence: researched
last_verified: 2026-12-25
---

# OpenMantaClaus

An underwater robot that swims on its own, built by one person for SAUVC 2026, a contest for such robots in Singapore, where it came second [1][2].
It replaces the usual costly computer, stereo cameras and sonar by a Raspberry Pi 4 and one webcam. For a student team it is the most complete
cheap example that we found: parts with prices, wiring, code and an honest list of what went wrong.

## Specs

| Item | Value | Source |
|---|---|---|
| Thrusters | 5: two push forward and turn, three push up and hold the angle; `dof: 5` is our own count from that | [1] |
| Computer | Raspberry Pi 4B, 8 GB; finds objects at 10 to 12 pictures a second | [1] |
| Control | Task loop at 20 Hz, map and position at 25 Hz | [1] |
| Body | One 4-inch acrylic tube, 300 mm long, with a dome; frame of steel and acrylic sheet and printed parts | [3] |
| Battery | Two 4S LiPo packs | [3] |
| Mass, depth, running time | Not stated | |

## How it works

BlueOS and [ArduPilot](../software/firmware/ardupilot.md)'s ArduSub keep the robot level and at its depth. ROS 2 Humble runs beside them in a container
and sends commands through [MAVROS](../software/ros2/mavros.md) [1]. A small YOLO network finds gates, poles and buckets in the picture. From the
direction to each of them, with no distance, a filter works out a map and the robot's place in it [1]. Between two sightings the robot
guesses its way from the thrust it asked for. The author calls that the weak point: it drifts with the battery's voltage [1].

## What it is used for

Built for SAUVC. In the final it went through the gate both ways, just missed the poles, and dropped its ball one bucket too far [1].

## Cost and BOM

The author's list adds up to **2,200 to 2,700 Australian dollars** with delivery [3]. Its prices are in four currencies, so no sum in US dollars
stands here. The dearest lines are the acrylic tube at $330 and the Navigator board at $220 [3]. A Chinese maker's tube is cheaper, but
may need changes to the inner tray [3].

## Building it

- Two sheets are cut by laser or by a workshop, some parts are printed, wires are soldered and crimped [3].
- **An assembly guide does not exist yet.** The author will write it if people ask [1]. CAD and wiring drawing are there [1].
- Test each closed tube with a vacuum pump before it gets wet; the parts list recommends it [3].
- Write your own odometry: the author says in plain words not to use his on another robot [1].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| ROS 2 code, training scripts, paper, wiring | C++, Python, PDF, picture | [OpenMantaClaus](https://github.com/kushagra77/OpenMantaClaus) [1] | Apache-2.0 |
| CAD | GrabCAD | [MantaClaus AUV](https://grabcad.com/library/mantaclaus-auv-1), which asks for an account; not opened | Not checked |
| Pictures to train on | Kaggle | Linked from the README [1] | Not checked |

## Safety

- It has a real emergency stop: a red button on top cuts the power through a relay [1][3]. Build that part first.
- LiPo packs and water do not go together: leak test, then a dry run, then the pool. See [batteries](../components/power/battery.md) and
  [emergency stop](../components/power/emergency-stop.md).
- Nobody is in the water while it runs; check the direction of each thruster by hand command first, as the README asks [1].

## Strengths and limits

- **Strengths:** cheap for its kind; shows the whole way from picture to motion; says where it fails [1].
- **Limits:** one robot by one person; no assembly guide; no simulation model found; drift [1].

## What to reuse

- A map from directions alone, with one cheap camera, where landmarks are known.
- ROS 2 as a BlueOS extension in a container: the same way works on a [BlueROV2](bluerov2.md).

## Related robots

- [BlueROV2](bluerov2.md): the finished kit from the same maker of parts.
- [LoCO AUV](loco-auv.md): a university's open design with two tubes and two cameras.

## Sources

1. [OpenMantaClaus repository: README, LICENSE and last push](https://github.com/kushagra77/OpenMantaClaus), accessed 2026-12-25
2. [Blue Robotics forum: OpenMantaClaus, by its builder](https://discuss.bluerobotics.com/t/openmantaclaus-low-cost-open-source-auv-2nd-place-sauvc-blueos-ros-2/23412), accessed 2026-12-25
3. [OpenMantaClaus: bill of materials](https://github.com/kushagra77/OpenMantaClaus/blob/HEAD/BOM.md), accessed 2026-12-25
