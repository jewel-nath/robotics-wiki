---
type: guide
name: Choose an indoor positioning system
summary: How a small robot or drone knows its place in a room without GPS - flow sensor, camera on a shelf with a paper marker, Lighthouse, UWB radio beacons or a marker seen by its own camera - with the error that each one had when somebody measured it.
tags: [slam, sensor-fusion, flight-control, computer-vision, low-cost]
keywords: [indoor-positioning, localization, uwb, dwm1000, dwm3000, lighthouse, steamvr, motion-capture, optitrack, vicon, optical-flow, apriltag, aruco, ceiling-camera, drone, swarm, anchors, crazyflie, loco-positioning]
question: How does a small robot or drone know where it is in a room, and how exactly?
options: [optical-flow, apriltag, slam-toolbox, crazyflie]
recommendation: "To stay in place for one battery, a flow and a distance sensor. To know the place, add a camera on a shelf and a printed marker: the cheapest reference, wrong by centimetres. Lighthouse for research with several drones, UWB for dark halls and many robots. A robot on wheels with a lidar needs none of them: it has SLAM."
evidence: researched
last_verified: 2026-12-28
---

# Choose an indoor positioning system

For something small that moves through a room: a drone, or a robot without a lidar. **A base on wheels with a lidar** finds its place with [SLAM](choose-a-slam-system.md) and needs nothing on the walls.

## Short answer

- **It only has to stay where it is:** [optical flow](../components/sensors/optical-flow.md) with a distance sensor. Everything is on board. After minutes of flying about the error is a metre.
- **It has to know a point in the room, and money is short:** a camera on a shelf or the ceiling, and a printed marker on the robot.
- **Several drones, centimetres, a fixed laboratory:** Lighthouse.
- **Dark, large, many robots:** UWB. Do not expect more than 20 cm.

## Measured on small drones

Most of these were compared with a motion-capture system.

| System | Error | Who |
|---|---|---|
| Flow and distance sensor, in a hover | about 10 cm to each side | a user, Crazyflie Brushless [1] |
| The same, flying about | 0.20 m (rms) at 0.2 m/s, 0.35 at 0.8 m/s | ETH Zurich [2] |
| Lighthouse | 2 to 4 cm on average; another group got 10 to 20 | Bitcraze [3]; a bachelor's thesis [4] |
| UWB with 8 anchors | about 20 cm (rms) after a learned correction; another group got 30 to 40 | University of Toronto [5]; the same thesis [4] |
| One ceiling camera and a paper marker | 3.1 cm on average, up to 0.34 s late, about $50 of parts by its authors | [6] |
| A marker on the floor or wall, seen by the drone's camera | 0.5 % of the distance below 3 m, 3 to 7 % beyond | Tello and AprilTags [7] |

**Two groups, two results:** the same system differs by a factor of three to five. Placing, clocks and calibration count as much as the principle. Measure yours: [without a laboratory](test-a-small-drone.md#measure-the-hover-without-a-laboratory).

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| **Flow and distance sensor** | two chips | on board, quick, nothing in the room | drifts without limit; wants light and a floor with a pattern | it must hold still, or for short ways |
| **Camera on a shelf, marker on the robot** | a phone or USB camera, paper | knows the place for good; you see what happened | late by 0.1 s and more, needs a PC, sees one corner of the room | lessons, tests, one or two robots |
| **Marker in the room, camera on the robot** | paper | works in any room where you hang the sheets | the robot must carry a camera and find the marker; useless when it looks away | a landing place, a charging station |
| **Lighthouse** | $240 for each of two base stations and $95 for the deck, at Bitcraze on 2026-12-28 [8][9] | centimetres, computed on board, many drones at once | free line of sight, no mirrors, a range of about 5 m for each station [8] | a laboratory with Crazyflies |
| **UWB** | a radio on the robot, four to eight anchors on the walls | works in the dark, any number of robots can listen | 20 cm is no better than flow over a good floor | halls, swarms, places without a pattern |
| Motion capture | many thousand dollars | millimetres | the price, and one room | to check all the others |

- **Flow and a slow camera complete each other.** The flow is quick, smooth and drifts; the camera is late and never drifts. A filter takes the speed from the one and the place from the other: [the Kalman filter](../concepts/kalman-filter.md).
- **Do not close the fast loop through a late camera.** With 0.34 s of delay the robot swings: [why delay hurts](../concepts/pid-control.md).
- **Tell the robot its heading too.** One marker gives place and direction. A radio beacon gives the place alone.

## When the answer changes

- **Outdoors:** [GPS](../components/sensors/gps.md).
- **It has a depth camera or a stereo camera and a real computer:** it can find its place by what it sees: [SLAM systems](choose-a-slam-system.md).
- **More than one robot on Wi-Fi with video:** the network gives out before the positioning does.

## Sources

1. [Bitcraze discussion 2118: hover with the Flow deck v2 against motion capture](https://github.com/orgs/bitcraze/discussions/2118), accessed 2026-12-28
2. [ETH Zurich: mapping with a swarm of nano-drones](https://arxiv.org/abs/2309.03678), accessed 2026-12-28
3. [Bitcraze and W. Hönig: accuracy of the Lighthouse system](https://arxiv.org/abs/2104.11523), accessed 2026-12-28
4. [F. van Teijningen: Lighthouse and UWB compared, bachelor's thesis, University of Amsterdam](https://staff.fnwi.uva.nl/a.visser/education/bachelorAI/BSc_Thesis_Fleur_van_Teijningen.pdf), accessed 2026-12-28
5. [University of Toronto: learned correction for UWB on a nano-drone](https://arxiv.org/abs/2003.09371), accessed 2026-12-28
6. [One ceiling camera and a marker for a small drone](https://arxiv.org/abs/2412.08757), accessed 2026-12-28
7. [Tello and AprilTags, measured against a laser meter](https://arxiv.org/abs/2305.05673), accessed 2026-12-28
8. [Bitcraze: Lighthouse V2 base station](https://store.bitcraze.io/products/lighthouse-v2-base-station), accessed 2026-12-28
9. [Bitcraze: Lighthouse positioning deck](https://store.bitcraze.io/products/lighthouse-positioning-deck), accessed 2026-12-28
