---
type: stage
name: Simulation
summary: Test a robot before it exists - masses, joints, contact and friction in MuJoCo or Gazebo, a two-wheeled robot of your own on a ramp, and a check of the simulator against a sum on paper.
tags: [mujoco, gazebo, robot-models, isaac-sim, sim-to-real]
keywords: [learn, course, simulator, physics, mjcf, urdf, sdf, contact, friction, timestep, colab, digital-twin]
picks: [mujoco-tutorial, gazebo-tutorials, nvidia-physical-ai]
build: Put a two-wheeled robot of your own on a ramp in MuJoCo, and find the torque at which it stands still
build_with: [software/simulation/mujoco, concepts/size-a-drive-motor, guides/choose-a-simulator]
evidence: built
last_verified: 2026-12-25
---

# Simulation

In a simulator a robot can fall a thousand times and costs nothing. You need Python from [Computer](computer.md), and a rough idea of force and torque
from [Mechanics](mechanics.md).

## What to know

- **Model and state:** the model says what the robot is, the state where it is now. Each step computes the next state.
- **The time step:** too long, and things shake or fly away. 2 ms is a usual start in [MuJoCo](../software/simulation/mujoco.md).
- **Mass and inertia:** a CAD part without the right material gives a wrong mass, and then every result is wrong. A gearbox makes the rotor
  [feel heavier](../concepts/gears-and-quasi-direct-drive.md).
- **Simple shapes touch, fine shapes are only drawn:** boxes, balls and cylinders are quick and steady in contact.
- **Friction:** decides whether a wheel drives or slips, and a gripper holds. It is the number that you know least.
- **Which simulator:** MuJoCo for contact and learning, Gazebo for a whole robot with ROS 2 and sensors, Isaac Sim with a strong NVIDIA card.
  [The guide](../guides/choose-a-simulator.md) compares nine. For cloth, cables and sand there is [Newton](../software/simulation/newton.md).
- **Never believe a film:** check one result against a sum or a measurement first.

<!-- index:start -->
## Learn it from

- **Start with [MuJoCo tutorial notebook](https://colab.research.google.com/github/google-deepmind/mujoco/blob/main/python/tutorial.ipynb)** by Google DeepMind. Describe bodies and joints, step the time, measure forces, and add motors and sensors. Take it when you want to see physics in the browser today and install nothing. *Interactive; intermediate; free; a simulated robot; from 2026.* Google Colab needs a Google account. The same notebook runs on your own computer.
- **Then, or instead: [Gazebo tutorials](https://gazebosim.org/docs/latest/tutorials/)** by Open Robotics. Build a small robot and its world, move it, and give it sensors. Take it when your robot runs ROS 2, and you want its lidar and camera in the simulation. *Tutorial; intermediate; free; a simulated robot; from 2026.* These pages are for the newest Gazebo, Jetty. With ROS 2 Jazzy choose Harmonic at the top.
- **Then, or instead: [Physical AI Learning](https://docs.nvidia.com/learning/physical-ai/)** by NVIDIA. Isaac Sim and Isaac Lab from the first scene to an SO-101 arm that learned its task in simulation. Take it when you have a strong NVIDIA card, or rent one, and need thousands of robots or pictures that look real. *Course; intermediate; free; a simulated robot; from 2026.* Begin with Getting Started With Isaac Sim. The part with the SO-101 ends on the real arm.

[1 more for this stage](courses/README.md#simulation) in the list of courses.
<!-- index:end -->

## Build this

**First a robot that others made.** Take one from the [100 robots with a model](../robots/models/README.md), such as those in [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie), move its joints, and push it with
the mouse.

**Then your own.** A box of 0.8 kg, two wheels of 66 mm with a motor each, and a ball as a caster, 1 kg together. Tilt gravity by 10 degrees, so the floor
becomes a ramp. Look for the motor torque at which the robot neither climbs nor rolls back. The
[calculator for drive motors](../concepts/size-a-drive-motor.md) says what must come out:

```bash
python tools/calc/drive_motor.py --mass 1 --wheel-diameter 66 --speed 0.3 --slope 10 --rolling-resistance 0 --acceleration 0
```

We did this on 2026-12-25: 0.0281 N·m from the calculator held the simulated robot, and 5 % more or less made it climb or roll.

**A trap that we met:** unless you say otherwise, MuJoCo takes the higher friction of the two things that touch [1]. A caster without friction still dragged on the floor, and the robot
did not move at all, until the caster got `priority="1"`.

**With an AI agent:** the skills [sim-mujoco](../../skills/sim-mujoco/SKILL.md) and [sim-gazebo](../../skills/sim-gazebo/SKILL.md) hold tested helpers and more traps.

**Next, a robot that balances.** [Train a robot to walk or balance](../guides/train-a-robot-to-walk-or-balance.md) begins with a two-wheeled robot whose ready policy runs without a graphics card.

## Ready when

These marks are our own judgement, not a standard:

- Your torque on the ramp and the calculator's are within 5 % of each other.
- You halve the time step, and the result stays the same.
- The mass of your model is the sum of its parts, and you can prove it with one command.
- You can name one thing that your simulation leaves out, and what it would change.

## Sources

1. [MuJoCo documentation, contact parameters](https://mujoco.readthedocs.io/en/stable/modeling.html#contact-parameters), accessed 2026-12-25
