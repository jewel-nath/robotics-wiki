---
type: robot
name: Nori A3
summary: Two-armed wheeled home robot sold assembled for $1,688, with both arms on one desk-type lifting column, Feetech servos and a Raspberry Pi 5; SDK, protocol and robot model are open, the mechanical design is closed, and Nori publishes no measured performance.
tags: [mobile-manipulator, bimanual, lifting-column, desk-column, differential-drive, feetech, sts3215, sts3250, sts3095, servo-protection, webrtc, lerobot, home-robot]
category: mobile-manipulator
tier: B
openness: software-only
maker: Nori Robotics
year: 2026
license: {hardware: , software: Apache-2.0, docs: }
links: {repo: "https://github.com/Nori-Robotics/nori_description", docs: "https://docs.norirobotics.com/guide/a3", cad: "https://github.com/Nori-Robotics/nori-printables", paper: "https://arxiv.org/abs/2605.16537", site: "https://www.norirobotics.com"}
specs: {dof: 19, payload_kg: 1.5, reach_mm: 550, mass_kg: 22.9, size_mm: "450 x 450 x 690", speed_mps: , runtime_h: 6}
stack: {actuators: "Feetech serial-bus servos: 6 x STS3095, 2 x STS3250 and 10 x STS3215 (16 in the arms and grippers, 2 on the wheels); one unnamed electric motor in the lifting column", mcu: [raspberry-pi-rp2040, "Raspberry Pi Pico for the lift, the IMU and battery voltage"], compute: "Raspberry Pi 5, 4 GB; policies run on a laptop or server", sensors: ["4 x 720p RGB cameras (two wrists, overhead, front)", "2D LiDAR, 12 m", "IMU"], sim_models: ["URDF/xacro with ros2_control (nori_description)"], ros2: official}
cost: {type: retail, usd: 1688, as_of: 2026-11-05, source: "https://www.norirobotics.com"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-12-01, stars: 5, active: true}
use_cases: [teleop, data-collection, imitation-learning, home]
evidence: researched
last_verified: 2026-11-05
sources:
  - {url: "https://arxiv.org/abs/2605.16537", title: "Nori A3: A Bimanual Mobile Manipulator at the Appliance Price Point (version 2, 2026-08-22)", accessed: 2026-11-05}
  - {url: "https://arxiv.org/abs/2605.16537v1", title: "Nori Bot: A Sub-$1,000 Floor-to-Counter Mobile Manipulator (version 1, 2026-05-15)", accessed: 2026-11-05}
  - {url: "https://github.com/Nori-Robotics/nori_description", title: "nori_description: A3 robot model 0.2.0, commit b00c80b", accessed: 2026-12-23}
  - {url: "https://github.com/Nori-Robotics/nori-printables", title: "nori-printables: printable A3 parts", accessed: 2026-11-05}
  - {url: "https://github.com/Nori-Robotics/Nori-Protocol", title: "Nori-Protocol: schemas and example messages, commit b779005", accessed: 2026-11-05}
  - {url: "https://github.com/Nori-Robotics/nori-sdk-py", title: "nori-sdk-py: Python SDK 1.1.0, commit be990c3", accessed: 2026-11-05}
  - {url: "https://github.com/Nori-Robotics/Nori-Lab", title: "Nori-Lab: laptop app and source of the docs", accessed: 2026-11-05}
  - {url: "https://docs.norirobotics.com/guide/a3", title: "Nori docs: A3 and the guide pages", accessed: 2026-11-05}
  - {url: "https://www.norirobotics.com", title: Nori Robotics site, accessed: 2026-11-05}
  - {url: "https://github.com/Nori-Robotics/feetech-motorlab", title: "feetech-motorlab: servo bench", accessed: 2026-11-05}
---

# Nori A3

A wheeled, two-armed home robot from Nori Robotics of San Francisco, sold assembled for $1,688 [9].
One telescoping column carries the head and both arms. Nori publishes its reasoning on that column
and on servo protection, and a robot model [1][2][3], but no mechanical design and no measured
performance [1][2].

## Specs

All figures are Nori's claims unless marked.

| Item | Value | Source |
|---|---|---|
| Degrees of freedom | 19: two 7-joint arms with grippers (16), the lift (1), two wheels (2); the head is fixed in the model | [1][3] |
| Size | 69 cm tall stowed, 145 cm raised; footprint 45 x 45 cm in the paper; the shell in Nori's first model measured 39 x 27 cm | [1][3] |
| Mass | 22.9 kg, weighed by Nori for its model of December 2026; the paper says 20.4 kg | [3][1] |
| Lift | 76 cm of travel at 30 mm/s, 55 kg vertical load; the model has 72 cm and commands 70 cm | [1][3] |
| Arms | 55 cm reach and 1.5 kg payload each; links printed in black PLA | [1][3] |
| Servos | Feetech STS3095 (95 kg·cm), STS3250 (50) and STS3215 (30), chosen by joint load | [1] |
| Base | Differential; two STS3215 servos on 152 mm wheels at the front, two casters at the rear | [3] |
| Sensors | Four 720p cameras, 12 m 2D LiDAR, IMU | [1][3][8] |
| Compute | Raspberry Pi 5, 4 GB, for motor control, protection and SLAM; policies run elsewhere | [1] |
| Battery | 24 V, 18 Ah (432 Wh), 6 to 8 h | [8] |

## How it works

The lift is a bought three-stage steel column of the kind used in height-adjustable desks, with one
electric motor [1]; its maker, motor and height sensor are not named. A Raspberry Pi Pico drives it
by PWM and homes it at start-up [3]. The paper argues that sideways stiffness matters more than
lifting force: the arm's length multiplies any play, and on an early single-rod lift, policies
trained at one height did worse at another [1][2]. How far the new column bends is still to be
published [1].

Each arm has eight servos on a 1 Mbaud bus: STS3095 at shoulder pitch, shoulder roll and elbow,
STS3250 at the upper-arm yaw, STS3215 from the forearm to the two-finger claw. The left bus also
carries the two wheel servos [3].

The robot runs ROS 2 with ros2_control [3]. Clients reach it over WebRTC, and a Supabase cloud
service sets up every remote session [6]. Silence is a stop: in the protocol's A3 example, motion
scales to zero after 300 ms without a control frame and stops at 1,000 ms; an e-stop stays latched
until the client resets it [5].

Since December 2026 the model's link masses are weighed and add up to the whole robot; centres of mass
and inertia come from CAD. Its notice still bars its use for clearance, reach, stopping, load or
tipping [3].

## What it is used for

- Teleoperation and recording: Nori-Lab, a fork of Hugging Face's LeLab, drives the robot and saves
  LeRobot datasets. Training runs only in Nori's cloud; inference can run on a laptop [7].
- Results are thin: the earlier prototype, Nori Bot, learned one skill, picking a small motor off a
  desk, and neither paper gives a success rate [1][2].

## Cost and BOM

**$1,688**, retail, assembled, on Nori's site on 2026-11-05 [9]. There is no BOM. The prototype, a
different robot, took $947 in parts, $287 of it for a ball-screw lift: rails $22, screw and supports
$80, servo and cable $40, frame $145 [2].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Robot model | URDF/xacro, ros2_control, STL for viewing (not watertight) | [nori_description](https://github.com/Nori-Robotics/nori_description) [3] | CC-BY-NC-SA-4.0, no commercial use |
| Gripper mounting interface, ear covers, head pegs | STL; STEP for the interface | [nori-printables](https://github.com/Nori-Robotics/nori-printables) [4] | CC-BY-4.0 |
| Protocol; Python SDK with a mock robot | JSON Schema, Python | [Nori-Protocol](https://github.com/Nori-Robotics/Nori-Protocol) [5], [nori-sdk-py](https://github.com/Nori-Robotics/nori-sdk-py) [6] | Apache-2.0 |
| Laptop app | Web app, Python | [Nori-Lab](https://github.com/Nori-Robotics/Nori-Lab) [7] | Apache-2.0 |
| Test bench for these three Feetech servos | Browser app | [feetech-motorlab](https://github.com/Nori-Robotics/feetech-motorlab) [10] | MIT |
| Software on a "developer unit" | Source, internal use only | [8] | PolyForm Internal Use 1.0.0 |
| BOM, drawings of column, base and arms, firmware, protection code | — | Not published | Closed |

## Strengths and limits

- **Strengths:** the price [9]; a model with weighed link masses [3]; a protocol with example messages
  [5]; a mock robot that enforces the stop on silence [6].
- **No tip margin is published.** The drive wheels are at the front, the column stands 130 mm
  behind their axle, and the arms reach out past them [3]. The lift is a third of the mass, the base
  with its wheels and casters 44% (computed from [3]: 7.56 and 10.04 of 22.88 kg).
- **The sources disagree.** Lift speed is 30 mm/s in the paper [1], 50 mm/s in the protocol [5], 100
  and 150 mm/s in the model [3]. The first wrist axis has an STS3250 in the paper [1], an STS3215 in
  the control file [3]. The site ships in "Fall 2026" [9]; the paper says since 21 July 2026 [1].
- **Little is proven:** the SDK lists only base motion, pose, link mode and e-stop as verified on an
  A3 [6]. The assembly, charging, calibration and e-stop pages said "coming soon" [8].
- **Security:** by the developer docs, the robot does not authenticate clients on the local network.
  Switching to a developer unit removes the cloud features for good [8].

## What to reuse

- **Layered servo protection.** A goal past a stop strips an STS3215's plastic gears in seconds. The
  prototype clamped every goal at the bus, watched current and position over 15 loops before cutting
  torque, and stored limits in each motor (`Protection_Current` 450, `Over_Current_Protection_Time`
  150, `Max_Torque_Limit` 600); its authors count no burnt servo in ten weeks on one robot, after
  two before [2]. The paper calls 450 "1.8 A", but its own 6.5 mA per unit makes it 2.9 A (computed
  from [2]), so check the unit. A3 adds cutoffs at 60 °C per motor and 59 °C for the whole bus [1].
- **Grip force from motor current:** with a soft TPU finger, scale 20 raw units (free motion) to 90
  (stall) into 0 to 1. The paper's force curve is modelled, not measured [2].
- **One cross-member for both arms,** so lifting never changes the distance between them [1].

## Related robots

- [XLeRobot](xlerobot.md) and [SO-101](so-101.md): the prototype was an XLeRobot cart with a lift
  and two SO-101 arms [2]; A3 replaces all of it.
- [YOR](yor.md): the paper compares its column to YOR's [1]. More: [commercial robots with a
  lift](reference-lift-column-robots.md).
- [LeRobot](../learning/frameworks/lerobot.md): the dataset format Nori-Lab saves.

## Sources

1. [Nori A3: A Bimanual Mobile Manipulator at the Appliance Price Point (version 2, 2026-08-22)](https://arxiv.org/abs/2605.16537), accessed 2026-11-05
2. [Nori Bot: A Sub-$1,000 Floor-to-Counter Mobile Manipulator (version 1, 2026-05-15)](https://arxiv.org/abs/2605.16537v1), accessed 2026-11-05
3. [nori_description: A3 robot model 0.2.0, commit b00c80b](https://github.com/Nori-Robotics/nori_description), accessed 2026-12-23
4. [nori-printables: printable A3 parts](https://github.com/Nori-Robotics/nori-printables), accessed 2026-11-05
5. [Nori-Protocol: schemas and example messages, commit b779005](https://github.com/Nori-Robotics/Nori-Protocol), accessed 2026-11-05
6. [nori-sdk-py: Python SDK 1.1.0, commit be990c3](https://github.com/Nori-Robotics/nori-sdk-py), accessed 2026-11-05
7. [Nori-Lab: laptop app and source of the docs](https://github.com/Nori-Robotics/Nori-Lab), accessed 2026-11-05
8. [Nori docs: A3 and the guide pages](https://docs.norirobotics.com/guide/a3), accessed 2026-11-05
9. [Nori Robotics site](https://www.norirobotics.com), accessed 2026-11-05
10. [feetech-motorlab: servo bench](https://github.com/Nori-Robotics/feetech-motorlab), accessed 2026-11-05
