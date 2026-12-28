---
type: concept
name: Frames, units and rotations
summary: Which way x, y and z point on a robot in ROS, what base_link, odom and map are, and how to turn a quaternion into roll, pitch and yaw and back without mixing up the order; with two calculators.
tags: [ros2, kinematics, beginner-friendly]
keywords: [frame, coordinate-frame, quaternion, euler, roll, pitch, yaw, rpy, rotation, orientation, rep-103, rep-105, base-link, odom, map, optical-frame, radians, units, tf, calculator]
area: ros2
calculator: [tools/calc/quaternion_to_angles.py, tools/calc/angles_to_quaternion.py]
prerequisites: []
related: [tf2, urdf, robot-localization, ros2-robot-description, wheels-and-odometry]
evidence: researched
last_verified: 2026-12-25
---

# Frames, units and rotations

"30 cm ahead and a bit to the left" means nothing before both sides agree what ahead is, from where, and in which unit. ROS has two short rules for that, and most strange motions come from
breaking one of them.

## The idea

**Units:** metres, kilograms, seconds, radians [1]. Degrees are for people.

**Axes** of a body: x forward, y left, z up. A frame of a camera whose name ends in `_optical` has z forward, x right, y down [1]. Turns count by the right hand: seen from above, to the left is positive.

**Frames** of a robot that moves [2]:

| Frame | Is | Moves how |
|---|---|---|
| `base_link` | fixed to the robot | with it |
| `odom` | where wheels and gyro think it started | smooth, but drifts away without limit |
| `map` | the building | right over a long time, but the robot's place in it can jump |

Steer by `odom`, plan by `map`.

**A rotation** can be written as three angles or as a quaternion, four numbers whose squares add up to 1. People read angles. Programs use quaternions, because angles break down when something points
straight up or down: roll and yaw then turn the same way.

## The math

| Symbol | Is | Unit |
|---|---|---|
| r, p, y | roll about x, pitch about y, yaw about z, about fixed axes and in this order | rad |
| q | quaternion (x, y, z, w) | |
| c, s | cosine and sine of half the angle in the index | |

```text
from angles:   x = sr·cp·cy − cr·sp·sy        y = cr·sp·cy + sr·cp·sy
               z = cr·cp·sy − sr·sp·cy        w = cr·cp·cy + sr·sp·sy

to angles:     roll  = atan2(2·(w·x + y·z), 1 − 2·(x² + y²))
               pitch = asin(2·(w·y − z·x))
               yaw   = atan2(2·(w·z + x·y), 1 − 2·(y² + z²))
```

Fixed axes in the order X, Y, Z are the one way of writing angles that REP 103 calls free of doubt [1]; the `rpy` of a [URDF](../software/ros2/urdf.md) means the same. *Modern Robotics*,
appendix B, has the matrices behind it [3].

## Worked example

A camera looks forward. Its optical frame must have z forward and x to the right. In a URDF that is `rpy="-1.5708 0 -1.5708"`. As a quaternion:

```bash
python tools/calc/angles_to_quaternion.py --roll -90 --pitch 0 --yaw -90
```

```text
roll   -90
pitch  0
yaw    -90
unit   degrees  (assumed)

x      -0.5
y      0.5
z      -0.5
w      0.5
```

And back, as you would read it from a message:

```bash
python tools/calc/quaternion_to_angles.py --x -0.5 --y 0.5 --z -0.5 --w 0.5
```

```text
x       -0.5
y       0.5
z       -0.5
w       0.5

roll    -90.0 °
pitch   0.00 °
yaw     -90.0 °
turned  120 °
length  1
```

## In practice

- **Look at it.** Show the frames in RViz: red is x, green y, blue z. A wrong turn is seen at once and hard to read from numbers. The commands are on the page of [tf2](../software/ros2/tf2.md).
- **A robot on a floor only has yaw:** x = y = 0, z = sin(yaw / 2), w = cos(yaw / 2).
- **q and −q are the same rotation.** Never subtract two quaternions to compare them.
- **Between two angles there are two ways.** Bring a difference into −180° to 180° before you steer by it.
- **From a drone's autopilot to ROS:** MAVLink counts north, east, down. World: ROS (x, y, z) = MAVLink (y, x, −z). Body: (x, −y, −z). Heading: 90° − MAVLink's. As turns that is 180° about x, then **90°** about z. The drawing in mavros' document writes 180° for the second one; the text beside it is
  right [4]. A drone without a compass starts `odom` at its own nose and needs the changes of sign only.
- **What the calculators leave out:** they turn, they do not move. A place seen from another frame needs the way between the frames too, which tf2 adds.

## Common mistakes

- **w first or last?** ROS writes x, y, z, w. [MuJoCo](../software/simulation/mujoco.md) writes w, x, y, z. With the order wrong, "not turned" becomes half a turn, and no error is shown.
- **Four zeros** in a message that nobody filled in. That is no rotation; "not turned" is w = 1.
- **A compass read as yaw.** A compass counts from north to the right; yaw counts from east to the left [1].
- **Two programs that both publish `odom → base_link`.** The robot jumps to and fro. [One owner only](../software/ros2/tf2.md).

## Sources

1. [REP 103: standard units of measure and coordinate conventions](https://github.com/ros-infrastructure/rep/blob/master/rep-0103.rst), accessed 2026-12-25
2. [REP 105: coordinate frames for mobile platforms](https://github.com/ros-infrastructure/rep/blob/master/rep-0105.rst), accessed 2026-12-25
3. [Lynch and Park: Modern Robotics, preprint of 2017, appendix B](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf), accessed 2026-12-25
4. [mavros: frames](https://github.com/mavlink/mavros/blob/ros2/docs/frames.md), accessed 2026-12-28
