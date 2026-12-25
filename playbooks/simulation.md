---
type: playbook
name: Simulation
summary: How to test a robot before it is built or switched on - a model that weighs what the robot weighs, the sums first, the physics in MuJoCo, the software in Gazebo, planted faults, and predictions to compare with the real robot.
tags: [mujoco, gazebo, robot-models, sim-to-real]
keywords: [playbook, checklist, simulation, digital-twin, urdf, mjcf, tipping, planted-fault, prediction, headless]
done: The model weighs what the robot weighs, the software drives it to ten goals out of ten, and the predictions for the real robot are written down
evidence: researched
last_verified: 2026-12-25
---

# Simulation

**Stage 7 of 12.** CAD and software go in. Answers come out, and predictions that the real robot will confirm or correct.

**In your hand at the end:** a model in Git, a test that can fail, and a list of predictions with a number each.

**Who can do it:** you and an AI agent, on an ordinary PC and without any risk. That makes it the best place to let an agent work alone.

## Before you start

- Sizes and masses of [stage 3](mechanics.md). Boxes are enough to begin; the weighed mass comes later.
- For the software test: the workspace of [stage 6](software.md).

## Checklist

1. [ ] **Ask one question with a yes or no:** "does it tip when it brakes on the ramp?" [Nine steps with AI](../wiki/build-with-ai/simulation/steps.md).
2. [ ] **Work out the simplest case by hand.** The calculators of [Concepts](../wiki/concepts/README.md) are made for that.
3. [ ] **Write the limits into the test** before the first run.

   *With an AI agent:* it builds and runs. It may not move a limit, and it says of each number: measured, from a data sheet, computed or assumed.
4. [ ] **Export the model from the CAD and check it:** mass, inertia, directions, collision shapes. [The script that checks a model](../wiki/guides/get-from-cad-to-a-robot-model.md#check-it).
5. [ ] **Choose the simulator:** MuJoCo for forces, Gazebo for ROS 2 software. [Choose a simulator](../wiki/guides/choose-a-simulator.md).
6. [ ] **Test the body in this order:** tilt, push, brake, motor torque, sill. [The tests in MuJoCo](../skills/sim-mujoco/SKILL.md#3-run-the-tests-in-this-order).
7. [ ] **Plant a fault:** swap the two motors, double a mass. The test must fail. If it passes, it proves nothing.
8. [ ] **Drive the real software in Gazebo:** a map, then ten goals. [Gazebo with ROS 2](../skills/sim-gazebo/SKILL.md).
9. [ ] **Kill one program after the other while it drives,** lidar and driver too. It stops each time.
10. [ ] **Write down what the model leaves out, and your predictions** for the first real tests.

## Gate

- The model weighs what the CAD says; once the body is built, what the scale says, within a few per cent.
- Simulation and sum agree, or you know why not.
- Ten goals out of ten are reached in simulation, and the robot stops for each killed program.
- The predictions have a date before the first real drive.

A simulated pass is a reason to test the real robot. It is no result, and it makes nothing safe.

## The example robot

Predictions for stages 8 and 9, all computed:

| Question | Prediction | From |
|---|---|---|
| At which slope does it tip forwards, standing? | about 20° | [stage 3](mechanics.md#the-example-robot) |
| Does it climb the ramp of 3°? | yes, with a quarter of the torque free | [stage 2](architecture.md#the-example-robot) |
| How far does it go when the network fails at full speed? | 0.15 m until the time limit of 0.5 s, then the braking | speed × time |
| How far does it roll after the red button? | up to 0.3 m on a hard floor, if the gears do not hold it | [stage 4](electronics.md#the-example-robot) |
| How long does it run? | about an hour | stage 2 |

**The braking:** `python tools/calc/tipping.py --height 80 --edge 30 --speed 0.3 --braking 1 --slope 3` gives **stopping way 0.0450 m**, if the tyres hold: **grip 0.155** is needed. So it should stand after
about 0.2 m.

## What goes wrong most

- [The robot explodes or flies away](../wiki/guides/find-a-fault.md#the-robot-explodes-shakes-or-flies-away-in-simulation)
- [It falls through the floor](../wiki/guides/find-a-fault.md#the-robot-falls-through-the-floor-in-simulation)
- [It does not move](../wiki/guides/find-a-fault.md#the-simulated-robot-does-not-move)
- [The model weighs half of the robot](../wiki/guides/get-from-cad-to-a-robot-model.md#check-it): its first link was screwed to the world.

## If you go back

It tips or gets stuck: [stage 3](mechanics.md). The motors are too weak: [stage 2](architecture.md). It loses its way: [stage 6](software.md).

Next: [First power-on](bringup.md).
