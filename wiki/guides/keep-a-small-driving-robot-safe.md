---
type: guide
name: Keep a small driving robot safe
summary: What a robot of 5 to 15 kg on wheels, with or without an arm, can do to a foot, a shin, a child, a staircase and itself, in numbers, and the few limits that remove most of it - speed, wheel current, a stop when commands end, sensors for edges, and no blind reversing.
tags: [safety, beginner-friendly]
keywords: [collision, impact-force, pain-threshold, shin, pushing-force, current-limit, stairs, cliff-sensor, reversing, backup-limit, children, pets, watchdog, speed-limit, tip-over]
question: What can my small driving robot do to people and to itself, and which limits help most?
options: [turtlebot, lekiwi, innate-mars, llmy]
recommendation: "At most 0.35 m/s in rooms with people and 0.15 to 0.25 m/s with an arm outside the outline, a current limit on the wheels, a stop by the motor board itself when commands end, sensors at edges, and no reversing further than the robot has just driven forward."
evidence: researched
last_verified: 2026-12-28
---

# Keep a small driving robot safe

> **This is no risk assessment, and nothing here is certified.** It gives the facts for one. For a robot that is sold or works among other people: [arch-safety](../../skills/arch-safety/SKILL.md) and
> [what a robot must meet](what-a-robot-must-meet-before-it-is-sold.md).

For robots of 5 to 15 kg indoors. Figures without a number in brackets are computed by the wiki on 2026-12-28 and were not measured.

## Short answer, the largest danger first

| Danger | How much | What removes most of it |
|---|---|---|
| **It falls down stairs** on somebody | 10 kg gain 17 J on each step, thirty times the energy of driving at 0.35 m/s | sensors that look down **before the first wheel**, and a speed at which it still stops; a gate at the stairs |
| **It tips over** with its arm up | the top of a 0.75 m tower lands with 4 to 5 m/s | [arm low while driving, gentle braking](../concepts/tipping-and-braking.md) |
| **The arm hits a face** while the base drives | an eye has no safe contact | nothing outside the outline while it drives |
| **It hits a shin or a foot** | see the table below | 0.35 m/s |
| **It goes on pushing** somebody or a door | as hard as the tyres hold: 27 N at 7 kg, 54 N at 14 kg | a current limit on the wheels |
| Fingers between wheel and body | a wheel turns with 2 N·m or more | gaps under 4 mm or over 25 mm; covered wheels |
| It runs on when program or radio end | without a limit until it meets something | a timer in the motor board |

## Hitting a leg

| Robot | 0.25 m/s | 0.35 m/s | 0.5 m/s | 0.73 m/s |
|---|---|---|---|---|
| 7 kg | 109 N | 153 N | 218 N | 319 N |
| 10 kg | 131 N | 183 N | 261 N | 381 N |
| 14 kg | 154 N | 216 N | 309 N | 451 N |

Peak force on a shin that cannot give way: `F = v · √(k · m)`, with 60 N/mm for the leg [1] and 50 N/mm for a printed shell (assumed) in a row. A soft edge that makes the two together four times as soft halves the force.

**What people bear:** ISO/TS 15066 is quoted with 130 N for the lower leg [1]. That is its limit for a leg that is **squeezed;** in the first half second of a hit from which the leg can give way it allows twice as much [5], so 260 N. Volunteers of working age felt much the same: pain at the middle of the shin began on average at 128 N when a blunt body of 30 mm squeezed slowly, and at 219 N when it struck; the spread was very large, ±61 and ±107 N [2].
So 0.35 m/s is about where a hit begins to hurt some people, and **nobody in that study was a child.** With heavier robots at 3.1 m/s, crash tests found risks of serious injury for a child's head, neck and chest [3]; small robots at walking pace are far below that, and we found no test of one.

## Limits that cost nothing

1. **Speed.** 0.35 m/s in a room with people. TurtleBot 4's base, Create 3, holds itself to 0.306 m/s as long as its safety is on, because of the stairs [4]. With an arm up or outside the outline 0.15 to 0.25 m/s.
2. **Current of the wheels.** A robot of 7 kg needs 2 to 3 N to roll on a smooth carpet, perhaps 12 N on a deep one, and about 6 N more up a ramp of 1:12 (computed from assumed rolling resistances of 0.035 and 0.18). A limit at 25 to 30 N leaves room for a door sill and does not crush a foot. Let it stop and say so when it pushes for longer than a second.
3. **A stop when commands end,** in the motor board and not in ROS: slower after 0.5 s, still after 1 s. At 0.35 m/s the robot drives about 0.2 m in half a second. Smart hub motors such as the [DDSM115](../components/motors/waveshare-ddsm115.md) keep turning at the last speed.
4. **No blind reversing.** Few robots look down behind them. Create 3 may reverse only as far as it has just driven forward, and not at all after it was lifted [4]. Copy that rule.
5. **After lifting, a stop or a restart: stand still** until a person says go.

## The edge of a staircase

The way to a stand is `v · t + v² / (2a)`. At 0.35 m/s, 0.1 s to react and 0.2 g it is 66 mm; at 0.5 m/s 114 mm. So the sensor looks down that much before the first wheel, casters included. More on the sensors: [choose a lidar and a depth camera](choose-a-lidar-and-a-depth-camera.md).
A lidar does not see a staircase that goes down, and a map with a forbidden zone helps only while the robot knows where it is.

## Children and pets

A robot with a face or an arm invites a child to hold on to it, sit on it and reach into it. Speed limits do not help against that: the arm's [own limits](../../skills/arch-safety/SKILL.md) do, and somebody who watches. **Never run a program alone in a room with a small child.** Cables, small screws and an
open battery are out of reach.

## Test it

1. Kill the program, the computer, the Wi-Fi and the command source, one after the other, at full speed. Measure how far it rolls.
2. Drive slowly at a kitchen scale held against a wall: read how hard it pushes, and for how long.
3. An edge of 10 cm with a mat below: ten times, forwards, slanting and in a turn, on a dark and a shiny floor.
4. The stop at full speed with the arm in its highest allowed pose, a hand ready to catch it.
5. Lift it, carry it, put it down: it stays where it is.

## Sources

1. [Safe physical human-robot interaction through variable impedance control based on ISO/TS 15066, table on page 4](https://arxiv.org/abs/2311.13814), accessed 2026-12-28. The standard itself was not opened
2. [A statistical model to determine biomechanical limits, Tables 4 and 7 (Frontiers, 2021)](https://www.frontiersin.org/articles/10.3389/frobt.2021.667818/full), accessed 2026-12-28
3. [Paez-Granados and Billard: crash tests of service robots with pedestrians, abstract (2022)](https://infoscience.epfl.ch/record/293075), accessed 2026-12-28
4. [iRobot: Create 3 safety overrides](https://iroboteducation.github.io/create3_docs/api/safety/), accessed 2026-12-28
5. [Svarny and others: 3D Collision-Force-Map, what TS 15066 allows for a hit and for a squeeze, pages 2 and 7](https://arxiv.org/abs/2009.01036), accessed 2026-12-28
