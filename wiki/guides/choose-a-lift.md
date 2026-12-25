---
type: guide
name: Choose a lift for a robot with arms
summary: How a wheeled robot raises its arms from the floor to a shelf - a standing-desk column, an industrial lifting column, a rail with a screw, a belt or a servo and rack - compared by travel, speed, price, stiffness and whether it holds with the power off, with what nine real robots use.
tags: [bimanual, lift, safety]
keywords: [lifting-column, desk-column, flexispot, timotion, thomson, linear-rail, lead-screw, ball-screw, belt-drive, rack-and-pinion, mobile-manipulator, self-locking, brake]
question: How should my robot raise and lower its arms?
options: [yor, mabel, nori-a3, aharobot, alohamini, hello-robot-stretch]
recommendation: "One column of a standing desk for a two-armed robot of 20 kg and more: about 600 mm of travel, 30 to 37 mm/s, and it holds itself; a rail with a lead screw when the lift must be light or cost little; a belt with a brake when it must be fast. Ask for the bending load before you buy: desk makers do not publish one."
evidence: researched
last_verified: 2026-12-23
---

# Choose a lift for a robot with arms

A lift moves the shoulders, so that short, cheap arms reach the floor and the shelf. It also moves the heaviest part of the robot up, which
makes it easier to tip over.

## Short answer

| You need | Take | Travel, speed |
|---|---|---|
| Two arms of a few kilograms each, slowly | **one leg of a standing desk** | 600 to 760 mm, 30 to 37 mm/s |
| The same, with a bending load in writing | an industrial lifting column | 200 to 600 mm, 15 to 40 mm/s |
| A light lift, or less than 5 kg to carry | a rail with a lead screw, or a servo on a rack | up to 600 mm |
| Speed | a [belt](../components/mechanical/bearing-belt-gearbox.md) with a brake | 1,200 mm, 300 to 500 mm/s |

**First ask whether you need one.** Arms with 700 mm of reach on a fixed post cover a table and one shelf. Every lift brings weight, price
and play.

## What real robots use

| Robot | Lift | Travel | Speed | With the power off |
|---|---|---|---|---|
| [YOR](../robots/yor.md) | leg of a FlexiSpot E6 desk, $165 [1] | 635 mm | 35 mm/s | holds itself |
| [MABEL](../robots/mabel.md) | leg of a FlexiSpot E7 Pro desk | 635 mm | about 37 mm/s | holds itself |
| [Nori A3](../robots/nori-a3.md) | three-stage desk column, 55 kg | 760 mm | 30 mm/s | not stated |
| [Pixel](../robots/cmu-pixel.md) | table column with its own strong motor, 26 kg | 430 mm | 75 mm/s | holds itself |
| [OpenAMRobot](../robots/openamrobot.md) | industrial column, planned | 350 mm | | |
| Nori's earlier robot | two rails and a ball screw, $287 with its frame [2] | 600 mm | slow | the servo's gears |
| [AlohaMini](../robots/alohamini.md) | servo and toothed rack on a printed tower | 600 mm | | the servo's gears |
| [AhaRobot](../robots/aharobot.md) | a belt slide for each arm | 1,250 mm | 300 mm/s | not stated |
| [Stretch 4](../robots/hello-robot-stretch.md) | belt | 1,200 mm | 500 mm/s | a brake |

## The four kinds

**A leg of a standing desk.** Motor, screw, guides and end stops in one steel tube for about $165. Throw the desk's control box away and drive
the motor with an H-bridge and a microcontroller, as YOR and MABEL do with a Pi Pico and a BTS7960. It carries far more than two arms
weigh. What nobody publishes is how much it bends sideways, and that decides how steady the hands are.

**An industrial column.** The same idea with a data sheet. Thomson's LC2000 carries 2,000 N and 150 N·m of bending while it moves, at 15 to
19 mm/s, with a holding brake [3]. TiMOTION's TL47S-2 carries 700 N over 430 mm at 30 to 42 mm/s and weighs 4.8 kg, without a figure for
bending [4]. Prices only on request.

**A [rail](../components/mechanical/bearing-belt-gearbox.md) and a screw, built by you.** You choose the length and the stiffness, and it is the lightest. The rail takes the bending, the screw
only lifts. Nori built one of 600 mm for $287 [2].

**A belt.** Ten times as fast, long and light. It holds nothing by itself: without a brake the arms come down when the power goes.

## Does the screw hold by itself?

A screw holds when the friction in its nut is larger than its lead ÷ (π × its middle diameter). For the common 8 mm threaded rod (computed):

| Lead, travel for each turn | Friction it needs | Holds? |
|---|---|---|
| 2 mm | 0.09 | just: a dry brass nut yes, a well greased one perhaps not |
| 4 mm | 0.18 | not reliably |
| 8 mm, the 3D printer's screw | 0.36 | **no, it runs down** |

Ball screws, belts and racks always run back. If something could fall on a hand, add a brake that closes without power, whatever the table
says.

## Size it

- **Force:** the mass of arms, head and load × 9.81, times two in reserve. 20 kg asks for about 400 N.
- **Bending:** add up mass × 9.81 × distance from the column. Two 5 kg arms with their middle 0.3 m out and 1 kg in each hand at 0.6 m make
  41 N·m (computed). Compare it with the column's bending load, or test: hang the weight on a bar and measure how far the hand sinks.
- **Play counts double.** A gap of 0.2 mm in a guide 100 mm long moves a hand 600 mm away by 1.2 mm (computed). Nori's makers saw
  that on their first lift policies trained at one height did worse at another.
- **Time:** 600 mm at 30 mm/s takes 20 seconds. Fine between tasks, bad within one.
- **Rest:** Thomson allows its motor 15 % of the time under full load and 60 seconds at a stretch [3]. Desk motors are of the same kind.

## Traps

- **It lifts the centre of mass,** and [the robot tips earlier](../concepts/tipping-and-braking.md). MABEL's own check allows 0.80 m/s with the lift down and only 0.47 m/s with it up. Make the top speed
  depend on the height.
- **It crushes fingers** where the tubes slide into each other. Cover the gap, and stop when the motor current jumps.
- **It forgets its height.** Fit an [end switch](../components/sensors/touch-sensor.md) at the bottom and an [encoder](../components/sensors/encoder.md), and find zero at every start. YOR and Nori find it by driving
  against the stop: use little current for that.
- **Cables.** Arm power and data move with it. Use a cable chain or a long loose loop, and test a thousand strokes before you trust it.
- **Desk legs push, they do not pull.** Do not hang a robot from one upside down without asking the maker.

## When the answer changes

- **Only the floor and the table:** a waist joint that bends forward reaches the floor without a lift, with a strong motor:
  [Choose a joint motor](choose-a-joint-motor.md).
- **Only one arm that reaches up:** Stretch's way, one arm on a mast, needs no strong shoulder at all.
- **Under 10 kg of robot:** a printed tower with a servo, as on AlohaMini. A desk column would weigh as much as the robot.
- **Commercial robots with lifts** are on [one reference page](../robots/reference-lift-column-robots.md).

## Sources

1. [YOR parts list](https://docs.google.com/spreadsheets/d/1GDxBS6ucfL-fw-ZQtKJndYl2ijbO_JREO6FNqKc-5tE/edit?gid=0#gid=0), accessed 2026-11-05
2. [Nori Bot paper, version 1](https://arxiv.org/abs/2605.16537v1), accessed 2026-11-05
3. [Thomson: lifting columns LC2000 and LC3000, catalogue](https://www.micromech.co.uk/wp-content/uploads/2025/10/Lifting_Columns_bruk.pdf), accessed 2026-12-23
4. [TiMOTION: TL47S-2](https://www.timotion.com/en/products/lifting-columns/tl47s-2-series), accessed 2026-12-23
