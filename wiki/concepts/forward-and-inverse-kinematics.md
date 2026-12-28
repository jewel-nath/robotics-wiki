---
type: concept
name: Forward and inverse kinematics
summary: Where an arm's hand is when you know its joint angles, and which angles bring the hand to a point, worked out for an arm like the SO-101 that turns on its base and bends in three joints; with two calculators.
tags: [kinematics, so-101, motion-planning]
keywords: [five-joints, 5-dof, top-down-grasp, inverse-kinematics, forward-kinematics, ik, fk, joint-angle, elbow-up, reach, workspace, singularity, law-of-cosines, atan2, robot-arm, calculator]
area: manip
calculator: [tools/calc/inverse_kinematics.py, tools/calc/forward_kinematics.py]
prerequisites: [frames-units-and-rotations]
related: [so-101, arms, moveit2, pinocchio, size-an-arm-joint]
evidence: researched
last_verified: 2026-12-25
---

# Forward and inverse kinematics

You know where the cup is. The motors only know angles. Forward kinematics goes from the angles to the hand, inverse kinematics from the cup to the angles.

## The idea

**Forward** is easy and has one answer: put the links one after the other, each turned by its joint.

**Inverse** is a triangle. First step back from the point by the length of the hand; that is where the wrist must be. Shoulder, elbow and wrist then make a triangle with two known sides, the upper arm and the
forearm. The third side is the way from the shoulder to the wrist. School geometry gives the angles, and mostly **two answers**: the elbow above that line or below it. Too far away, or too near: no answer.

This page is about the common small arm: it turns on its base, and shoulder, elbow and wrist bend in one upright plane. For six joints or more use a
[library](../software/manipulation/pinocchio.md) or [MoveIt 2](../software/manipulation/moveit2.md).

## The math

| Symbol | Is | Unit |
|---|---|---|
| a, b, h | length of upper arm, forearm and hand | mm |
| θ1, θ2, θ3 | shoulder above level, elbow and wrist bent up from the straight line | ° |
| ψ | turn of the whole arm, to the left | ° |
| ρ | pitch of the hand above level; −90° points down | ° |
| o, z₀ | how far ahead of the upright axis the shoulder sits, and how high | mm |

```text
forward
  out = o + a·cos θ1 + b·cos(θ1+θ2) + h·cos(θ1+θ2+θ3)
  x = out · cos ψ,   y = out · sin ψ
  z = z₀ + a·sin θ1 + b·sin(θ1+θ2) + h·sin(θ1+θ2+θ3)

inverse
  ψ  = atan2(y, x)
  u  = √(x² + y²) − o − h·cos ρ        the wrist, ahead of the shoulder
  w  = z − z₀ − h·sin ρ                the wrist, above the shoulder
  θ2 = ∓ acos((u² + w² − a² − b²) / (2·a·b))
  θ1 = atan2(w, u) − atan2(b·sin θ2, a + b·cos θ2)
  θ3 = ρ − θ1 − θ2
```

The triangle is the arm with two joints in *Modern Robotics*, chapter 6 [1].

## Worked example

An [SO-101](../robots/so-101.md) shall take a block 25 cm in front of its turning axis from straight above, with its fingertips 2 cm over the table. From its robot file: upper arm 116 mm, forearm 135 mm, hand 159 mm,
shoulder 117 mm high and 30 mm ahead of the axis (computed from [2]):

```bash
python tools/calc/inverse_kinematics.py --x 250 --y 0 --z 20 --pitch -90 --upper-arm 116 --forearm 135 --hand 159 --shoulder-height 117 --shoulder-ahead 30
```

```text
x                250 mm
y                0 mm
z                20 mm
pitch            -90 °
upper arm        116 mm
forearm          135 mm
hand             159 mm
shoulder height  117 mm
shoulder ahead   30 mm
bend             elbow-up  (assumed)

turn             0.00 °
shoulder         42.2 °
elbow            -49.0 °
wrist            -83.2 °
stretched        91.1 %
```

Put the angles back in, and the hand is where it should be, up to the rounding:

```bash
python tools/calc/forward_kinematics.py --turn 0 --shoulder 42.2 --elbow -49 --wrist -83.2 --upper-arm 116 --forearm 135 --hand 159 --shoulder-height 117 --shoulder-ahead 30
```

```text
turn             0 °
shoulder         42.2 °
elbow            -49 °
wrist            -83.2 °
upper arm        116 mm
forearm          135 mm
hand             159 mm
shoulder height  117 mm
shoulder ahead   30 mm

x                250 mm
y                0.00 mm
z                19.9 mm
pitch            -90.0 °
```

The arm is 91 % stretched. The same block 28 cm away would be out of reach from straight above; it needs a hand that comes in slanted.

## What five joints cannot do

A turning base, three bends and a rolling hand: that is most small arms. They reach a place with any pitch and roll the bends allow, but the hand always points away from the base or
towards it, never sideways. A direction picked at random lies 33° from the nearest one the arm can point (computed).

**From straight above they are complete.** The roll then turns the jaws over the table, so place and turn are both free. That is why such arms pick from above.
What it costs, for an SO-101 with the grasp point between the jaws 15 mm over the table (computed from [2], no check for things in the way):

| Hand | Farthest from the turning axis |
|---|---|
| straight down | 281 mm |
| tilted 10° outward | 310 mm |
| tilted 20° | 338 mm |
| tilted 30° | 364 mm |

- **The wrist's stop sets the height.** At ±95° the hand can point straight down only up to 90 mm over the table. With a stop at 115° it would be 130 mm. Look at this before you plan to fill a high box.
- **Near the edge the joints race.** To move the hand outward at 100 mm/s the elbow turns 60°/s at 200 mm, and 300°/s at 279 mm; the servo manages 270°/s without load. Keep about 20 mm away from the edge.
- **One count of a 4,096-count encoder** is 0.7 mm at the hand of the stretched arm. Play in the gears and sagging are ten times that: see [size a joint](size-an-arm-joint.md).
- **A sixth joint** between wrist and hand frees the direction, and hangs its weight on the shoulder.

## In practice

- **Your servos have another zero.** Here all angles are 0 when the arm lies stretched out forward. Move each joint by hand to that pose, note what the servo says, and add it. Check the sign of each joint too. The upper arm of the SO-101 is bent: the
  line from axis to axis counts, not the plastic.
- **Stay below 95 % stretched.** Near the end a small step of the hand asks for a large, fast one of the joints.
- **Keep the same elbow** along a path. Changing over in the middle swings the whole arm.
- **Test it in the air first,** slowly, and compare with a ruler.
- **What the sum leaves out:** the limits of the joints, the table, the arm hitting itself, sagging, and what lies between here and there. That is the work of a [motion planner](../guides/choose-an-arm-motion-planner.md).

## Common mistakes

- **atan in place of atan2.** It cannot tell ahead from behind, and the arm turns the wrong way for half of all points.
- **The hand forgotten.** The formula brings the wrist to the cup, and the fingers go through it.
- **Any place and any direction wanted** from an arm with five joints. It cannot; ask for the place and the pitch.
- **"Out of reach" caught and ignored.** The arm then goes to the last good angles, or to zero.

## Sources

1. [Lynch and Park: Modern Robotics, preprint of 2017, chapter 6](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf), accessed 2026-12-25
2. [SO-101 robot description, joint positions](https://github.com/TheRobotStudio/SO-ARM100/blob/main/Simulation/SO101/so101_new_calib.urdf), accessed 2026-12-25
