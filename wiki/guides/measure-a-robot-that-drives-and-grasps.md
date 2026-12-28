---
type: guide
name: Measure a robot that drives and grasps
summary: Ten tests with kitchen scales, a marker pen, tape and a phone that turn "it works" into numbers - centre of mass, tipping, stopping, odometry, where it really stands when it has arrived, how hard it pushes, hours of use, and success after a drive - with how many tries each needs.
tags: [benchmark, beginner-friendly, low-cost]
keywords: [measuring, evaluation, umbmark, odometry, centre-of-mass, tipping, stopping-distance, arrival-error, repeatability, goal-tolerance, success-rate, wilson-interval, run-time, mobile-robot, mobile-manipulator, test-protocol]
question: How do I measure my driving robot with simple tools, and how many tries are enough?
options: [turtlebot, lekiwi, xlerobot, innate-mars, llmy]
recommendation: "Two pens through the robot and twenty arrivals first: that spread decides everything after it. Forty tries for a success rate, more when two ways are to be compared, and every miss with its reason."
evidence: researched
last_verified: 2026-12-28
---

# Measure a robot that drives and grasps

For small robots indoors. The arm alone has [its own tests](../../skills/manip-measure-an-arm/SKILL.md). **Nobody ran these ten as a set for this page:** single tests are published where a source stands, the rest follows from geometry. Figures without a source are computed.

## The ten tests

Fresh battery, tyres clean, floor named (tiles, wood, carpet), load named.

| # | Test | Tools | How | What it gives |
|---|---|---|---|---|
| 1 | **Weight on each wheel** | kitchen scales, blocks of the same height | robot level, read each contact; wheels free | mass, and where its centre lies: 5 g wrong is less than 1 mm at 7 kg |
| 2 | **Height of the centre** | the same, a phone for the angle | lift the free wheels by 10 to 15°, read them again. [The formula](#the-height-of-the-centre) | ±5 mm at 10° |
| 3 | **Tipping** | luggage scale, string, a hand on the other side | pull level at a known height until the far wheels lift; each side, arm in its worst pose, five times | margin = force × height ÷ weight |
| 4 | **Stopping** | tape on the floor, a phone that films 240 pictures a second | full speed, then stop command, then Wi-Fi off, then program killed | way and time for each kind of stop |
| 5 | **Odometry** | tape measure, two walls or a tape cross | a square of 4 m, turning on the spot at each corner, **five times one way round and five times the other** [1] | wheel diameter and track to correct; both directions, or two errors hide each other |
| 6 | **Arrival** | two marker pens through holes in the robot, 200 mm apart or more; paper on the floor | the same goal twenty times, from three directions, after at least 5 m; mark, number, measure | mean miss and spread, in place and angle (0.2° with pens read to 0.5 mm) |
| 7 | **Sills and ramps** | strips of wood, a board | 5, 8, 10, 13 mm: slowly, then with a run-up; ten times each | what one may promise |
| 8 | **Pushing** | kitchen scale upright against a wall | drive against it slowly, five seconds | the force, and whether it stops itself ([safety](keep-a-small-driving-robot-safe.md)) |
| 9 | **Hours of use** | clock, watt meter or the pack's gauge | a fixed round: drive 10 m, grasp, drive back, wait a minute; until it stops itself | rounds and hours; standing still apart |
| 10 | **Success after a drive** | list of start places and things, drawn before | robot starts elsewhere, drives there by itself, grasps, brings it back. Nobody touches it | rate with its interval, and at which step each miss happened |

## Test 6 decides the rest

- **What the robot says about its place is not where it stands.** Nav2 reports success inside its own tolerance and by its own belief.
- **A camera from above** does it without pens: a printed AprilTag on the robot and a camera that looks down at each goal. So a TurtleBot 2 was measured in an office, on a 45 m round with six goals: with SLAM Toolbox it came within one robot diameter of its own mean place every time, and mostly far closer [2].
- **Twenty arrivals** tell the spread to about ±30 %; five only to ±65 %.
- **Then write the parking error of every grasp beside its success.** From the two follows how exactly the robot must park, for your arm and your policy.

## How many tries?

| Tries | 80 % seen means | Tells 50 from 80 % in | Tells 70 from 90 % in |
|---|---|---|---|
| 10 | 49 to 94 % | | |
| 20 | 58 to 92 % | 54 of 100 studies | 36 |
| 40 | 65 to 90 % | 82 | 63 |
| 60 | | 94 | 80 |
| 100 | 71 to 87 % | 100 | 96 |

95 % intervals after Wilson; two-sided comparison at 5 %, as many tries for each way.

**Compare in turns:** A, B, A, B on the same places on the same day, by somebody who does not know which one runs. Otherwise the evening light wins.

## The height of the centre

```text
h = r + ( a · cos θ − (N / W) · (L · cos θ + r · sin θ) ) / sin θ
```

r radius of the drive wheels; a level distance from the drive axle to the centre of mass (test 1); L from the drive axle to the free wheels; θ tilt, free wheels up; N what they weigh then, W the whole robot. The drive wheels must be able to roll. **By hand:** W 7 kg, a 110, L 210, r 50 mm; at 10° the scales show 3.12 kg
and h is 120 mm.

## What to write beside each number

Floor, speed, load, pose of the arm, battery's state, versions of the software, number of tries, and what was left out. A rate without its number of tries is a rumour.

## Sources

1. [Borenstein and Feng: Measurement and correction of systematic odometry errors, UMBmark, section 3 (1996)](https://cs.au.dk/~ocaprani/legolab/DigitalControl.dir/NXT/Lesson10.dir/paper58.pdf), accessed 2026-12-28
2. [TaskSLAM-Bench, sections III-B and III-D](https://arxiv.org/abs/2409.16573), accessed 2026-12-28
