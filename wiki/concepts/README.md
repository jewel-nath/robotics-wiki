# Concepts

How things work, explained for builders: the idea, the formula, an example with real numbers, and a calculator for your own.

<!-- index:start -->
| Concept | Area | Summary | Calculator |
|---|---|---|---|
| [Gears and quasi-direct drive](gears-and-quasi-direct-drive.md) | control | What a gear ratio does to torque and speed, and why the rotor feels heavier by the square of the ratio, which decides whether an arm or leg yields to a push or breaks its teeth; with a calculator. | [gears](../../tools/calc/gears.py) |
| [Motor heat](motor-heat.md) | control | Why a motor gives three times its rated torque for a second and burns after a minute, how long an overload may last, and how much of the time a joint may work that hard; with a calculator that errs on the careful side. | [motor_heat](../../tools/calc/motor_heat.py) |
| [PID control](pid-control.md) | control | What the three gains P, I and D do to the speed of a wheel, how to find them, and why delay and full power make a loop swing; with a simulated motor to try your gains on. | [pid](../../tools/calc/pid.py) |
| [Size a drive motor](size-a-drive-motor.md) | control | How much torque, speed and power the wheels of a robot need, from its mass, its wheels, the steepest ramp and how fast it starts; with a calculator. | [drive_motor](../../tools/calc/drive_motor.py) |
| [Why a servo arm sags](why-a-servo-arm-sags.md) | control | Why an arm of bus servos comes to rest below its goal and in another place from each side, how many millimetres that makes, and what helps - gain, a shifted goal, one side of approach, a model - with who measured what; with a calculator. | [servo_sag](../../tools/calc/servo_sag.py) |
| [Work out a leg](work-out-a-leg.md) | control | The torque that the knee of a walking robot must hold standing, in a trot and in a crouch, and how fast and how sharply its joints must turn at a walking speed, from the robot's mass and the length of its links; with a calculator. | [leg](../../tools/calc/leg.py) |
| [How fast a bus is](how-fast-a-bus-is.md) | firmware | How many times a second a servo bus or a CAN bus can read and command all joints of a robot, and why the waiting for answers and for USB costs more than the bits; with a calculator. | [bus_speed](../../tools/calc/bus_speed.py) |
| [Delay from the policy to the motor](delay-from-policy-to-motor.md) | learning | How far the hand moves before the robot can answer to what its camera saw, how slowly it must go for that to be harmless, and how many steps a policy must plan ahead; with a calculator. | [command_delay](../../tools/calc/command_delay.py) |
| [World model](world-model.md) | learning | A network that foresees what a motion will do. What it is good for today - fewer real tries, planning to a goal picture, dropping bad policies early - and which ones you can run on a card with 8 GB, 24 GB or only in a data centre. | — |
| [Forward and inverse kinematics](forward-and-inverse-kinematics.md) | manip | Where an arm's hand is when you know its joint angles, and which angles bring the hand to a point, worked out for an arm like the SO-101 that turns on its base and bends in three joints; with two calculators. | [inverse_kinematics](../../tools/calc/inverse_kinematics.py), [forward_kinematics](../../tools/calc/forward_kinematics.py) |
| [Size the joint of an arm](size-an-arm-joint.md) | manip | The torque that a shoulder, elbow or wrist must hold with the arm stretched out, in N·m and kg·cm, how much of the motor's all-day torque that is, and the heaviest load that leaves a reserve; with a calculator. | [arm_joint](../../tools/calc/arm_joint.py) |
| [Tipping and braking](tipping-and-braking.md) | nav | The ramp, the braking and the curve at which a robot falls over, from the height of its centre of mass and the way to its wheels, and how much reserve your own braking leaves; with a calculator. | [tipping](../../tools/calc/tipping.py) |
| [Wheels and odometry](wheels-and-odometry.md) | nav | How fast each wheel must turn for a robot on two wheels, omni wheels, mecanum wheels or swerve modules to drive as you want, and back, from the turning wheels to the robot's place; with two calculators. | [wheel_speeds](../../tools/calc/wheel_speeds.py), [robot_speed](../../tools/calc/robot_speed.py) |
| [Joining sensors with a Kalman filter](kalman-filter.md) | perception | How a robot joins wheels, gyro and camera into one place that is better than each of them, and what happens when it trusts one of them too much; with a simulated drive to try it on. | [position_filter](../../tools/calc/position_filter.py) |
| [What a camera sees](what-a-camera-sees.md) | perception | How wide a camera sees at a distance, how large one pixel is there, and how far a stereo camera errs in the depth, so that you choose the camera and its place before you buy; with a calculator. | [camera_view](../../tools/calc/camera_view.py) |
| [Battery, run time and peak current](battery-run-time-and-peak-current.md) | power | How many hours a pack lasts, and the amperes it must give when all motors pull at once and it is nearly empty, which is what trips a BMS and resets the computer; with a calculator. | [battery](../../tools/calc/battery.py) |
| [Wire, voltage drop and fuse](wire-voltage-drop-and-fuse.md) | power | The fuse for a branch of a battery robot and the thinnest wire that the fuse still protects, in AWG and mm², with the voltage that gets lost on the way; with a calculator for up to 60 V direct current. | [wire_and_fuse](../../tools/calc/wire_and_fuse.py) |
| [Frames, units and rotations](frames-units-and-rotations.md) | ros2 | Which way x, y and z point on a robot in ROS, what base_link, odom and map are, and how to turn a quaternion into roll, pitch and yaw and back without mixing up the order; with two calculators. | [quaternion_to_angles](../../tools/calc/quaternion_to_angles.py), [angles_to_quaternion](../../tools/calc/angles_to_quaternion.py) |
<!-- index:end -->

## How this list is kept

- Template: [templates/concept.md](../../templates/concept.md). One concept per page, named after it: `pid-control.md`.
- Show the working: formulas with units, a worked example, and a calculator in `tools/calc/` where there is something to compute. The example is a
  test: the lint runs it, and `tools/calc_test.py` checks each formula in a second way. [How a calculator is made](../../docs/frontmatter.md#type-concept).
- Link the skills and parts that apply the concept.
