---
type: robot
name: Makerspet Mini, Loki, Fido and Snoopy
summary: Round two-wheeled ROS 2 robots on the open Kaia.ai platform, 124 to 300 mm across, where an ESP32 streams raw lidar bytes over WiFi and a PC does the rest; only the Mini is still kept up, as a kit of up to $150.
tags: [kaia-ai, esp32, micro-ros, wifi, lidar, ld14p, n20, differential-drive, ros2, nav2, cartographer, kit, education]
category: mobile-base
tier: B
openness: partial
maker: Makerspet (Kaia.ai)
year: 2023
license: {hardware: Apache-2.0, software: Apache-2.0 AND GPL-3.0, docs: }
links: {repo: "https://github.com/makerspet/makerspet_mini", docs: "https://makerspet.com/blog/bld-120mm-pack/", cad: "https://github.com/makerspet/store", paper: , site: "https://makerspet.com/product/arduino-ros2-self-driving-robot-120mm-build-pack/"}
specs: {dof: 2, payload_kg: , reach_mm: , mass_kg: , size_mm: "124 (round base)", speed_mps: 0.4, runtime_h: }
stack: {actuators: "2 x N20 gear motors with encoders, 12 V, 200 rpm", mcu: "ESP32 DevKit (30-pin) on Makerspet's BDC-30P carrier board", compute: "none on the robot; a PC runs ROS 2", sensors: ["LDROBOT LD14P 2D lidar", "wheel encoders"], sim_models: ["URDF with Gazebo Sim plugins (Mini)", "URDF with Gazebo Classic plugins (Loki, Fido, Snoopy)"], ros2: official}
cost: {type: kit, usd: 150, as_of: 2026-12-14, source: "https://makerspet.com/product/arduino-ros2-self-driving-robot-120mm-build-pack/"}
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: 2026-08-17, stars: 9, active: true}
use_cases: [education, hobby, navigation]
evidence: researched
last_verified: 2026-12-14
sources:
  - {url: "https://github.com/kaiaai/firmware", title: "Kaia.ai ESP32 firmware, iron branch, v0.8.6-iron", accessed: 2026-12-14}
  - {url: "https://github.com/kaiaai/kaiaai_telemetry", title: "kaiaai_telemetry, the PC node, iron branch", accessed: 2026-12-14}
  - {url: "https://github.com/makerspet/makerspet_mini", title: "makerspet_mini robot package, jazzy branch", accessed: 2026-12-14}
  - {url: "https://github.com/makerspet/store", title: "Makerspet boards: schematics, board configs, STEP files", accessed: 2026-12-14}
  - {url: "https://github.com/kaiaai/LDS", title: "Kaia.ai LDS lidar library, v0.6.5", accessed: 2026-12-14}
  - {url: "https://makerspet.com/product/arduino-ros2-self-driving-robot-120mm-build-pack/", title: "Makerspet shop: 120 mm robot build pack", accessed: 2026-12-14}
  - {url: "https://makerspet.com/blog/bld-120mm-pack/", title: "Makerspet blog: build and troubleshooting post (2025-02-11)", accessed: 2026-12-14}
  - {url: "https://github.com/makerspet/makerspet_loki", title: "makerspet_loki robot package, iron branch", accessed: 2026-12-14}
  - {url: "https://github.com/makerspet/makerspet_fido", title: "makerspet_fido robot package, iron branch", accessed: 2026-12-14}
  - {url: "https://github.com/makerspet/makerspet_snoopy", title: "makerspet_snoopy robot package, iron branch", accessed: 2026-12-14}
---

# Makerspet Mini, Loki, Fido and Snoopy

Four round, two-wheeled robots from Makerspet on one open platform, Kaia.ai: an ESP32 on the robot,
WiFi, and a PC that runs ROS 2 [1][3]. The Mini is the current one, sold as a kit [6]. The link is the
part to learn from: a cheap microcontroller carries a lidar scan to ROS 2 with no computer on board.

## Specs

| Item | Value | Source |
|---|---|---|
| Variant in frontmatter | Makerspet Mini | |
| Drive | Two driven wheels on the base's centre line and a rear caster; DOF counts the two wheels | [3] |
| Size | Base 124 mm across, 14.9 mm above the floor; 43 mm wheels, 105 mm apart (URDF) | [3] |
| Motors | Two 12 V N20 gear motors, 200 rpm (maker's figure), gear ratio not published; 4140 encoder counts per wheel turn (1035 pulses read four times, computed from [1]) | [1][6] |
| Speed | About 0.4 m/s: the firmware caps the wheels at 180 rpm (computed from [1][3]); Nav2 is set to 0.1 m/s | [1][3] |
| Sensors | LDROBOT LD14P lidar, 4000 points/s (library's figure), scan target 5 Hz; no IMU or camera | [1][3][5] |
| Power | Six AA cells or two 18650 cells; about 240 mA idle, 430 to 450 mA with both motors at full speed (maker's own readings) | [6][7] |
| Mass | Not settled: about 12 oz (0.34 kg) on the kit page, 0.80 kg as the sum of the URDF's placeholder masses | [3][6] |

## How it works

**On the robot.** An Arduino sketch runs a wheel-speed PID every 30 ms, integrates the odometry and
talks [micro-ROS](../software/micro-ros.md) over WiFi to an agent on the PC at UDP port 8888 [1].
The robot serves a web page for its WiFi settings and keeps its pins in one `config.yaml` [1].

**How the scan crosses WiFi.** The ESP32 neither decodes the lidar nor builds a `LaserScan` [1]:

1. It copies the lidar's raw serial bytes, at most 400 at a time, into a custom message,
   `KaiaaiTelemetry2`, that also holds a time stamp, a sequence number, odometry, WiFi signal strength
   and battery voltage. It goes out when the 400 bytes are full or a turn ends, else every 50 ms [1].
2. It is published best effort. The transport's MTU is 512 bytes and a message is about 480 before its
   headers (estimated from the fields, not captured), so nothing is split. `cmd_vel` is reliable [1].
3. On the PC, `kaiaai_telemetry` finds lost messages by gaps in the sequence numbers and drops a scan
   with a missing piece. It decodes the lidar's own protocol, sorts the points into 360 or 720 slots
   and publishes `/scan`, stamped with the ESP32's time for the first piece, and `/odom` [2].

The load is small: 47 bytes per 12 points at 4000 points/s is 15.7 kB/s, about 39 full messages a
second, and one turn at 6 Hz is about 2.6 kB in six or seven messages (computed from [1][5]). But one
lost message loses the whole scan, and no measured loss or delay is published. The build post shows
"LiDAR RPM 4.75"; the firmware prints the scan frequency there, so it means 4.75 Hz [1][7].

**On the PC.** The Mini runs on ROS 2 Jazzy with Cartographer, AMCL and [Nav2](../software/nav2.md)'s
DWB controller at 5 Hz [3]. Loki, Fido and Snoopy are one older design in three sizes; Snoopy takes a
phone or a 7-inch tablet as its camera and display [9][10].

| | Mini [3] | Loki [8] | Fido [9] | Snoopy [10] |
|---|---|---|---|---|
| Base, track | 124 mm, 105 mm | 204 mm, 159 mm | 254 mm, 214 mm | 300 mm, 263 mm |
| Wheels, caster | 43 mm, rear | 67 mm, front | 67 mm, front | 67 mm, front |
| Lidar | LDROBOT LD14P | YDLIDAR X4 | YDLIDAR X4 | YDLIDAR X4 |
| Nav2 speed limit, radius | 0.1 m/s, 0.0625 m | 0.26 m/s, 0.1 m | 0.26 m/s, 0.125 m | 0.26 m/s, 0.15 m |
| ROS 2, simulator | Jazzy, Gazebo Sim | Iron, Gazebo Classic | Iron, Gazebo Classic | Iron, Gazebo Classic |
| Package last changed | 2026-08-17 | 2025-01-05 | 2025-01-05 | 2025-01-05 |

## What it is used for

- Learning ROS 2 on a small real robot: driving, mapping and navigation [3][6].
- Trying lidars: the PC node decodes 14 models, such as YDLIDAR X4 and LDROBOT LD19, but no T-mini [2].

## Cost and BOM

| Item | Price (USD) | Type | Date | Source |
|---|---|---|---|---|
| Mini build pack (the frontmatter gives the top of the range) | 77 to 150 | kit | 2026-12-14 | [6] |
| Its parts one by one: lidar 59, board 35, two motors 20, body 20, ESP32 9, two wheels 7, clamps 2.50, AA holder 3.50 | 156 (computed from [6]) | retail | 2026-12-14 | [6] |

Shop and blog figures [6][7] were read through a summarising tool; check them before you order. No
price, motor or battery is published for the three larger robots [8][9][10].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Firmware | Arduino sketch | [kaiaai/firmware](https://github.com/kaiaai/firmware) [1] | Apache-2.0, but it includes the GPL-3.0 library PID_Timed, so a built image carries GPL-3.0's terms (a reading, not advice) |
| PC node, launch files, lidar library | ROS 2, Arduino C++ | [kaiaai_telemetry](https://github.com/kaiaai/kaiaai_telemetry) [2], [kaiaai_bringup](https://github.com/kaiaai/kaiaai_bringup), [LDS](https://github.com/kaiaai/LDS) [5] | Apache-2.0 |
| Robot packages: URDF, Nav2, Cartographer, Gazebo | ROS 2 | makerspet repositories [3][8][9][10] | Apache-2.0 |
| Boards BDC-30P and BDC-38C4 | Schematics as PDF only, STEP; no KiCad source found | [makerspet/store](https://github.com/makerspet/store) [4] | Apache-2.0 |

## Strengths and limits

- **Strengths:** one link carries scan, odometry, battery and signal strength, and lost messages can be
  counted [1][2]; all software is public; the Mini's package and the PC node changed in 2026 [2][3].
- **No `cmd_vel` timeout.** The motors stop when WiFi drops. If the agent or the PC dies while WiFi stays
  up, the last command keeps running and nothing reconnects (read from the code, not tested) [1].
- **Old toolchain:** the sketch refuses ESP-IDF 5; its notes name ESP32 Arduino core 2.0.18 [1].
- **Encoders use interrupts, not the pulse counter:** 12,400 a second per wheel at 180 rpm (computed
  from [1]).
- **Files disagree.** A full battery is 9.9 V in the firmware and 9.0 V in the Mini's package [1][3];
  the base is called 120, 124, 125, 170 or 200 mm in different places [3][6].
- **The larger three are left behind.** The firmware has no settings for Loki or Fido, and never fills
  the fields for Snoopy's optional bumpers and cliff sensors [1][10]. Loki's model simulates an IMU and
  a camera it lacks [8]. A misspelt key in Fido's Nav2 file, `required_movement_`, drops a setting [9].

## What to reuse

- Raw lidar pieces that fit one MTU, best effort, each with a sequence number and a time stamp [1][2].
- A boost converter for the motors: the BDC-38C4 board runs 12 V motors from a 6 to 10 V pack [4].

## Related robots

- [ROSMO](rosmo.md): sends the lidar's raw bytes too, but as plain UDP outside micro-ROS.
- [Yahboom's micro-ROS cars](yahboom-microros-cars.md): build the `LaserScan` on the ESP32-S3 instead.
- [FastBot](fastbot.md): the same job with a Raspberry Pi on the robot.
- [linorobot2](../software/linorobot2.md): firmware and launch files for a base of your own.

## Sources

1. [Kaia.ai ESP32 firmware, iron branch, v0.8.6-iron](https://github.com/kaiaai/firmware), accessed 2026-12-14
2. [kaiaai_telemetry, the PC node, iron branch](https://github.com/kaiaai/kaiaai_telemetry), accessed 2026-12-14
3. [makerspet_mini robot package, jazzy branch](https://github.com/makerspet/makerspet_mini), accessed 2026-12-14
4. [Makerspet boards: schematics, board configs, STEP files](https://github.com/makerspet/store), accessed 2026-12-14
5. [Kaia.ai LDS lidar library, v0.6.5](https://github.com/kaiaai/LDS), accessed 2026-12-14
6. [Makerspet shop: 120 mm robot build pack](https://makerspet.com/product/arduino-ros2-self-driving-robot-120mm-build-pack/), accessed 2026-12-14
7. [Makerspet blog: build and troubleshooting post (2025-02-11)](https://makerspet.com/blog/bld-120mm-pack/), accessed 2026-12-14
8. [makerspet_loki robot package, iron branch](https://github.com/makerspet/makerspet_loki), accessed 2026-12-14
9. [makerspet_fido robot package, iron branch](https://github.com/makerspet/makerspet_fido), accessed 2026-12-14
10. [makerspet_snoopy robot package, iron branch](https://github.com/makerspet/makerspet_snoopy), accessed 2026-12-14
