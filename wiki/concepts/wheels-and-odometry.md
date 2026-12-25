---
type: concept
name: Wheels and odometry
summary: How fast each wheel must turn for a robot on two wheels, omni wheels, mecanum wheels or swerve modules to drive as you want, and back, from the turning wheels to the robot's place; with two calculators.
tags: [kinematics, sensor-fusion, ros2]
keywords: [odometry, dead-reckoning, differential-drive, two-wheels, omni, mecanum, swerve, kiwi-drive, holonomic, wheel-speed, rpm, cmd-vel, track-width, wheel-kinematics, slip, calculator]
area: nav
calculator: [tools/calc/wheel_speeds.py, tools/calc/robot_speed.py]
prerequisites: [frames-units-and-rotations]
related: [choose-a-base-and-its-motors, wheel-caster, size-a-drive-motor, kalman-filter, turtlebot3, lekiwi]
evidence: researched
last_verified: 2026-12-25
---

# Wheels and odometry

A program says "0.2 m/s forward, turn left at 30° a second". The motors want rpm. And the other way: the encoders say how the wheels turned, and the robot wants to know where it is.

## The idea

The robot moves as one stiff body. When it turns, a point at its side moves faster or slower than its middle. So every wheel has a speed of its own, which follows from **where the wheel
is** and **which way it pushes**. Backwards the same sum gives the robot's speed, and adding up small steps gives its place: **odometry**.

Odometry believes that no wheel slips. A wheel that slips, or is 1 % smaller than you think, puts an error in that never goes away. [Joining it with other sensors](kalman-filter.md) helps.

## The math

Forward is x, left is y, and a turn to the left is positive, as in [ROS](frames-units-and-rotations.md).

| Symbol | Is | Unit |
|---|---|---|
| vx, vy | speed of the robot, forward and to the left | m/s |
| ω | how fast it turns | rad/s |
| b, l | half the width between left and right wheels, half the length between the axles | m |
| R, φ | way from the centre to an omni wheel, and its direction counted from forward to the left | m, rad |
| u | speed of the wheel at the floor | m/s |

```text
two wheels   left, right    u = vx ∓ ω · b
omni         each wheel     u = −sin φ · vx + cos φ · vy + ω · R
mecanum      front left     u = vx − vy − ω · (b + l)
             front right    u = vx + vy + ω · (b + l)
             rear left      u = vx + vy − ω · (b + l)
             rear right     u = vx − vy + ω · (b + l)
swerve       wheel at x, y  along = vx − ω · y,  across = vy + ω · x
                            u = √(along² + across²)
                            angle = atan2(across, along)
rpm of the wheel            = u · 60 / (π · diameter)
```

These are the equations of ROS 2's wheel controllers [1] and of *Modern Robotics*, chapter 13 [2].

| Number | Two wheels | Omni, 3 wheels | Omni, 4 wheels | Mecanum, swerve |
|---|---|---|---|---|
| 1 | left | front left, φ = 60° | front left, 45° | front left |
| 2 | right | rear, 180° | rear left, 135° | front right |
| 3 | | front right, 300° | rear right, 225° | rear left |
| 4 | | | front right, 315° | rear right |

**Signs:** for two wheels and mecanum, positive drives forward. For omni wheels, positive pushes the robot round to the left, as in [LeKiwi](../robots/lekiwi.md)'s program [3]; ros2_controllers counts them the
other way round.

## Worked example

LeKiwi has three omni wheels of 100 mm, each 125 mm from its centre, so 250 mm across [3]. It shall drive forward at 0.2 m/s and turn left at 30° a second:

```bash
python tools/calc/wheel_speeds.py --drive omni-3 --forward 0.2 --turn 30 --wheel-diameter 100 --width 250
```

```text
drive           omni-3
forward         0.2 m/s
left            0 m/s  (assumed)
turn            30 °/s
wheel diameter  100 mm
width           250 mm
length          0 mm  (assumed)

wheel 1         -20.6 rpm
wheel 2         12.5 rpm
wheel 3         45.6 rpm
wheel 4         no such wheel
angle 1         fixed
angle 2         fixed
angle 3         fixed
angle 4         fixed
```

45.6 rpm is just above the 45 rpm that its [servo](../components/motors/feetech-sts3215.md) reaches without load. So this is too fast for it.

The other way: a [TurtleBot3 Burger](../robots/turtlebot3.md) has wheels of 66 mm, 160 mm apart [4]. The left one turns at 50 rpm and the right one at 60, for two seconds:

```bash
python tools/calc/robot_speed.py --drive two-wheels --wheel-1 50 --wheel-2 60 --wheel-diameter 66 --width 160 --time 2
```

```text
drive           two-wheels
wheel 1         50 rpm
wheel 2         60 rpm
wheel 3         0 rpm  (assumed)
wheel 4         0 rpm  (assumed)
angle 1         0 °  (assumed)
angle 2         0 °  (assumed)
angle 3         0 °  (assumed)
angle 4         0 °  (assumed)
wheel diameter  66 mm
width           160 mm
length          0 mm  (assumed)
time            2 s

forward         0.190 m/s
left            0.00 m/s
turn            12.4 °/s
x               0.368 m
y               0.0808 m
heading         24.8 °
fight           0.00 m/s
```

## In practice

- **Two numbers decide:** wheel diameter and width. Measure them by driving, not with a ruler. Drive 3 m straight, and correct the diameter by what the tape says. Then turn ten times on the spot, and
  correct the width.
- **Add up small steps,** 20 or more a second, with the speeds of that moment.
- **Turning is the weak part.** One degree wrong is 17 mm beside the way for each metre. A gyro is far better at it than wheels.
- **"Fight" above zero** means that four wheels disagree: one slips, hangs in the air, or has the wrong number or sign.
- **What the sum leaves out:** slip, soft tyres, the time a swerve module needs to turn, and the limit of each motor. If one wheel is asked for too much, slow all of them by the same share, or the robot drives
  another curve.
- **Tracks and four fixed wheels** scrub when they turn. Use two wheels with a larger width that you measure by turning.

## Common mistakes

- **Diameter and radius mixed up,** or the width measured at the outside of the tyres. It counts from middle to middle.
- **Degrees where radians belong.** The formula wants radians; the calculators take degrees.
- **Mecanum wheels in the wrong corner.** The robot drives, but does not turn. [Which way the rollers lie](../components/mechanical/wheel-caster.md).
- **Odometry taken for the truth.** It is smooth and drifts. A map needs a [localization](../guides/choose-a-slam-system.md) on top.

## Sources

1. [ros2_controllers: wheeled mobile robot kinematics](https://github.com/ros-controls/ros2_controllers/blob/master/doc/mobile_robot_kinematics.rst), accessed 2026-12-25
2. [Lynch and Park: Modern Robotics, preprint of 2017, chapter 13](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf), accessed 2026-12-25
3. [LeRobot: LeKiwi's program, wheel angles and sizes](https://github.com/huggingface/lerobot/blob/main/src/lerobot/robots/lekiwi/lekiwi.py), accessed 2026-12-25
4. [TurtleBot3: parameters of the Burger](https://github.com/ROBOTIS-GIT/turtlebot3/blob/main/turtlebot3_node/param/burger.yaml), accessed 2026-12-25
