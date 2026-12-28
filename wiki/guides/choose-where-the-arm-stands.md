---
type: guide
name: Choose where the arm stands on a driving robot
summary: How high a small arm must stand on wheels to take things from the floor, a sofa, a table or a worktop, with the real heights, doors and weights; for an SO-101 the places for the floor and for a table lie 260 mm apart, so one fixed place serves only one of them.
tags: [so-101, kinematics, lift, grasping]
keywords: [mobile-manipulator, mounting-height, deck, tower, floor, table, worktop, reach, workspace, door-width, threshold, ycb, furniture-height, tipping, five-joint]
question: How high should the arm of my small driving robot stand?
options: [lekiwi, innate-mars, xlerobot, alohamini, hello-robot-stretch]
recommendation: "For an SO-101-class arm: its foot at 80 to 180 mm for the floor, or at 600 to 800 mm for tables. Both in one task need a lift of about 500 mm; both on different days need two places for the same arm. Decide by the tasks first."
evidence: researched
last_verified: 2026-12-28
---

# Choose where the arm stands on a driving robot

A small arm reaches 300 to 400 mm. A floor and a table lie 740 mm apart. So the height of the arm's foot decides which tasks a robot can ever do, long before its motors or its software do.

## Short answer

For an [SO-101](../robots/so-101.md), its turning axis 120 mm behind the robot's front edge (computed: links from its URDF [1], 28 mm of room round each link, a thing 30 mm thick):

| The arm's foot stands at | Floor | Sofa, low table, 450 mm | Table, 740 mm | Worktop, 900 mm |
|---|---|---|---|---|
| 100 mm | 12 to 264 mm before the robot | no | no | no |
| 200 mm | 12 to 157 mm | 15 to 152 mm | no | no |
| 300 to 400 mm | **no** | 0 to 250 mm and more | no | no |
| 500 mm | no | 0 to 268 mm | 3 to 165 mm | no |
| 600 mm | no | 0 to 203 mm | 0 to 254 mm | no |
| 700 mm | no | no | 0 to 280 mm | 1 to 209 mm |
| 800 mm | no | no | 0 to 264 mm | 0 to 270 mm |

The hand may tilt up to 60° from straight down; depth is counted from the robot's front or the furniture's edge.

- **Floor and table do not go together.** For 100 mm of useful depth the foot has to be at 220 mm or lower for the floor, and at 480 mm or higher for the table (585 mm if the hand shall come nearly from above).
- **The worst place is the one in between.** At 300 to 400 mm, the height of many decks with boxes on top, the arm reaches neither.
- **Every millimetre of deck in front of the arm is lost on the floor.** Move the arm forward by 60 mm and the hand reaches 60 mm further; the robot tips a little earlier.
- **A wrist that bends further helps only when the arm stands below the surface.** From 95° to 115° a hand straight down gets onto a table from a foot about 50 mm lower; on the floor nothing changes.

## What do you want it to do?

We counted nine courses, challenges, papers and demos of small mobile manipulators by where they take and put things (our own rough judgement, one can count twice):

| Height | Of 9 | Such as |
|---|---|---|
| Floor to 0.2 m | 6 | [TurtleBot3's Home Service Challenge](https://emanual.robotis.com/docs/en/platform/turtlebot3/home_service_challenge/), TidyBot's tidying [2], RoboCup@Work's tables of 0 to 150 mm [3] |
| Seat, sofa, bed, low table | 4 | OK-Robot in ten homes [4] |
| Table | 6 | RoboCup@Home [5], AnywhereVLA |
| Worktop, sink | 3 | HomeRobot's challenge |
| Shelf, cabinet | 5 | RoboCup@Home [5] |

People who were asked what a robot should do for them put cleaning first: floors, bathrooms, the kitchen after a party [6].

## Real heights, doors and weights

| Thing | mm | Source |
|---|---|---|
| Low table; seat of a sofa | 450; 450 | IKEA LACK [7], EKTORP [8] |
| Dining table | 740 | IKEA LISABO [9] |
| Office desk, fixed; adjustable while sitting | 740 ± 20; 650 to 850 | EN 527-1:2011, table 1 [10] |
| Kitchen worktop | 850 to 950 | EN 1116, second-hand [11] |
| Door, clear width, for a wheelchair in the US | 815 or more | ADA 404.2.3 [12] |
| Threshold there | 13 or less | ADA 404.2.5 [12] |

Old homes have narrower doors and higher thresholds: measure yours.

**Things are light, and many are wide.** Of 70 objects of the YCB set with one stated mass, 60 % weigh less than 150 g, 73 % less than 250 g and 84 % less than 500 g (computed from [13]). A quarter is wider than 60 mm on every side: a can of
soup (66 mm, 349 g), a mug (80 mm, 118 g). So a hand that opens to 80 mm wins more things than a stronger shoulder.

## The ways to carry the arm

| Way | Serves | Price |
|---|---|---|
| **Low deck,** foot at 80 to 180 mm, as on [LeKiwi](../robots/lekiwi.md) and, lower still, [Innate MARS](../robots/innate-mars.md) | floor, boxes, low shelves | nothing. The steadiest |
| **Fixed tower,** 600 to 800 mm, as on [XLeRobot](../robots/xlerobot.md) | tables, partly seats and worktops | about 1 kg up high; the robot must brake more gently |
| **Two places, one arm:** the same plate on the deck and on a post, changed by hand | both, not in one task | the same post; a locked plate and a longer cable |
| **Lift** of about 500 mm, as on [AlohaMini](../robots/alohamini.md) | everything between, in one task | 1.5 to 2.1 kg, $20 to $375, one more thing to keep up: [Choose a lift](choose-a-lift.md) |

Work out [tipping](../concepts/tipping-and-braking.md) for the arm stretched out with its load **and** for braking with the arm folded. On a robot of 7 kg in all, with a track of 300 mm and the arm folded, the braking that tips it falls from 0.8 g with the arm on the deck to 0.4 g on a post of 1 kg and 650 mm, and to 0.24 g on one of 2.5 kg (computed).

## When the answer changes

- **A longer arm** closes the gap: with about 700 mm of reach one place at 450 to 500 mm serves both (ASSUMED; compute it for yours).
- **An arm that leans or hangs** turns the workspace but does not lengthen it. The shoulder itself has to come below about 340 mm for the floor and above about 550 mm for the table.
- **Without a thick deck edge,** with the arm at the very front, the floor reach grows by the length of the edge.

## Traps

- **The reach on the data sheet** is measured from the arm's axis, stretched level, at shoulder height. What counts is the depth behind the table's edge.
- **The base under the table:** many tables have a rail below the top. If the base can roll under it, only the tower's own thickness is lost.
- **A camera at the wrist** and a big hand take away the last centimetres near the robot's own front.

## Sources

1. [SO-101 URDF, new calibration](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Simulation/SO101), accessed 2026-12-28
2. [TidyBot paper](https://arxiv.org/abs/2305.05658), accessed 2026-12-28
3. [RoboCup@Work rulebook 2023, page 26](https://atwork.robocup.org/wp-content/uploads/2023/07/Rulebook.pdf), accessed 2026-12-28
4. [OK-Robot paper, table I](https://arxiv.org/abs/2401.12202), accessed 2026-12-28
5. [RoboCup@Home rulebook 2026.2](https://github.com/RoboCupAtHome/RuleBook/releases/download/2026.2/rulebook.pdf), accessed 2026-12-28
6. [BEHAVIOR-1K paper, figure 1: 1,461 people ranked activities](https://arxiv.org/abs/2403.09227), accessed 2026-12-28
7. [IKEA: LACK coffee table](https://www.ikea.com/gb/en/p/lack-coffee-table-white-90449905/), accessed 2026-12-28
8. [IKEA: EKTORP sofa, seat height](https://www.ikea.com/in/en/p/ektorp-2-seat-sofa-kilanda-dark-blue-s99509023), accessed 2026-12-28
9. [IKEA: LISABO table](https://www.ikea.com/gb/en/p/lisabo-table-ash-veneer-70294339/), accessed 2026-12-28
10. [EN 527-1:2011, free sample, page 9](https://cdn.standards.iteh.ai/samples/26022/6cc3729a004c4ce9a231c68a38e8620c/SIST-EN-527-1-2012.pdf), accessed 2026-12-28
11. [CATAS on EN 1116](https://catas.com/uploads/media/unien1116-eng.pdf), accessed 2026-12-28
12. [ADA Accessibility Standards](https://www.access-board.gov/ada/), accessed 2026-12-28
13. [YCB object and model set, table II](https://arxiv.org/abs/1502.03143), accessed 2026-12-28
