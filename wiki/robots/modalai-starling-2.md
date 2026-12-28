---
type: robot
name: ModalAI Starling 2
summary: ModalAI's 285 g development drone that finds its way indoors with its own cameras and a depth sensor; sold ready to fly, with an open software kit, ROS 2 on board and a STEP file of the drone.
tags: [flight-control, ros2, slam, computer-vision, edge-ai, ready-made]
keywords: [drone, quadcopter, modalai, voxl, voxl-2, px4, vio, visual-inertial-odometry, time-of-flight, gps-denied, ndaa, starling-2-max, indoor-drone]
types: [drone]
tier: B
drive: [flying]
openness: software-only
maker: ModalAI
year:
license: {hardware: , software: , docs: }
links: {repo: , docs: "https://docs.modalai.com/starling-2/", cad: "https://docs.modalai.com/starling-2-datasheet/", paper: , site: "https://docs.px4.io/main/en/complete_vehicles_mc/modalai_starling", shop: }
specs: {arms: , dof: 4, payload_kg: , reach_mm: , mass_kg: 0.285, size_mm: , speed_mps: , runtime_h: 0.58}
stack: {actuators: "4 x 1504 3000 KV brushless motors, 120 mm propellers, ModalAI 4-in-1 ESC", mcu: , compute: "ModalAI VOXL 2: flight controller and companion computer in one board", sensors: [gps, "IMX412 colour camera", "time-of-flight depth sensor", "2 or 3 x AR0144 tracking cameras", "u-blox M10 GPS"], ros2: official}
models: []
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: , stars: , active: }
use_cases: [research, navigation]
evidence: vendor-claim
last_verified: 2026-12-25
---

# ModalAI Starling 2

A drone for people who write flight software. One small board, the VOXL 2, flies it with [PX4](../software/firmware/px4.md) and at the same time
runs cameras, mapping and AI models [2]. It is made to know its place without GPS, indoors above all [2]. You cannot build it from files; it is in
the wiki because it shows how few grams a drone needs to see.

## Specs

| Item | Value | Source |
|---|---|---|
| Mass at take-off | 285 g; 182 g without battery (maker's claims). PX4's page says 280 g | [1][2] |
| Size | 230 mm across the diagonal; frame of 3 mm carbon fibre | [1] |
| Flight time | Over 35 minutes (datasheet). PX4's page says 40 minutes | [1][2] |
| Motors, propellers | 4 x 1504, 3000 KV; 120 mm | [1] |
| Eyes | IMX412 colour camera, time-of-flight sensor, two or three AR0144 cameras | [1] |
| Larger sister | Starling 2 Max: 500 g, up to 500 g payload, up to 55 minutes (maker's claims) | [2][3] |

The frontmatter takes the datasheet's figures: 35 minutes are 0.58 h.

## How it works

The tracking cameras watch how the picture moves, and the software joins that with the motion sensor. This is called visual-inertial odometry; the
wiki has open programs for it, such as [VINS-Fusion](../software/perception/vins-fusion.md) and [OpenVINS](../software/perception/openvins.md).
The time-of-flight sensor measures distance for maps and against collisions. Your own code runs on the same board through ModalAI's open VOXL
SDK, ROS 2 or MAVSDK [3].

## What it is used for

Work on navigation without GPS, mapping and computer vision in flight [2][3].

## Cost and BOM

No price stands here: the maker's shop refused our script. PX4's page links to it [2].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| VOXL SDK | Source | Named open by its maker [2][3] | Not checked, it has many parts |
| Drone | STEP, wiring drawing | Datasheet page [1] | None stated |
| Boards | Closed | | |

## Safety

- The maker's first-flight guide begins with an arming test without propellers and asks to check each propeller's direction and fit [4].
- A camera drone loses its place over bare floors, in the dark and in smoke. Keep a pilot at the controls who can take over.
- PX4's rules for a first flight, people at a distance and the local law first, count here too [5].

## Strengths and limits

- **Strengths:** sees, thinks and flies at 285 g [1]; both ROS 2 and MAVSDK [3]; long flight for its size [1].
- **Limits:** one maker for board, software and spare parts; figures are the maker's own; not a design to copy.

## What to reuse

- The set of sensors: two or three cheap cameras for tracking, one depth sensor, one good camera.
- One board for flight and vision saves a cable, a battery converter and many grams.

## Related robots

- [Holybro X500 V2](holybro-x500-v2.md): larger, a kit, with a computer and cameras of your choice.
- [Crazyflie](crazyflie.md): a tenth of the mass and far more open.
- [StampFly](stampfly.md): a small one on an ESP32-S3, to learn how height and place are held.

## Sources

1. [ModalAI docs: Starling 2 datasheet](https://docs.modalai.com/starling-2-datasheet/), accessed 2026-12-25
2. [PX4 docs: ModalAI Starling 2](https://docs.px4.io/main/en/complete_vehicles_mc/modalai_starling), accessed 2026-12-25
3. [PX4 docs: developer kits](https://docs.px4.io/main/en/dev_kits/), accessed 2026-12-25
4. [ModalAI docs: Starling 2 first flight](https://docs.modalai.com/starling-2-first-flight/), accessed 2026-12-25
5. [PX4 docs: first flight guidelines](https://docs.px4.io/main/en/flying/first_flight_guidelines), accessed 2026-12-25
