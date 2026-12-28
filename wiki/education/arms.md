---
type: stage
name: Arms
summary: How the joints of an arm bring its hand to a point, how it finds a way there, and how it picks something up; with free lessons, and an SO-101 arm to build.
tags: [kinematics, motion-planning, grasping, so-101, moveit]
keywords: [learn, course, robot-arm, forward-kinematics, inverse-kinematics, jacobian, singularity, pick-and-place, workspace]
picks: [robot-academy, modern-robotics, robotic-manipulation]
build: Pick up a block with an SO-101 arm, first in simulation and then on the table
build_with: [robots/so-101, lab-tools/sets/build-an-so-101, concepts/forward-and-inverse-kinematics]
evidence: researched
last_verified: 2026-12-25
---

# Arms

Learn first how one joint holds its angle (the stage Motion), and a little Python.

## What to know

- **Forward kinematics:** from the joint angles to the place of the hand. There is always exactly one answer. [Try both ways with your own numbers](../concepts/forward-and-inverse-kinematics.md).
- **Inverse kinematics:** from the place of the hand to the joint angles. There can be several answers, or none. [Watch an SO-101 work it out](courses/README.md#inverse-kinematics-so-101).
- **Frames:** where the hand is, seen from the base, from the camera or from the thing to grasp. Most mistakes of beginners are a wrong frame. [Frames and rotations](../concepts/frames-units-and-rotations.md).
- **How many joints are enough:** six give the hand any place and any direction. The SO-101 has five and a gripper [1], so it reaches a
  point, but not from every side.
- **Bad poses:** where the arm is stretched out or two axes line up, it can no longer move in one direction, and the joints race.
- **The way there:** a straight line of the hand or the shortest way of the joints, and nothing in between that it hits. [Try it in the browser](courses/README.md#arm-planning-is-not-magic).
- **The grasp:** come from above, stop, close, check that something is there, lift.

<!-- index:start -->
## Learn it from

- **Start with [Robot Academy](https://robotacademy.net.au/)** by Peter Corke, QUT. Over 200 lessons of a few minutes on robot arms, frames, motion and robot vision, in any order. Take it when you want to see how an arm works before you read a formula. *Videos; beginner; free; no robot; from 2015.* The code beside some lessons is for MATLAB. Each masterclass says how much mathematics it expects.
- **Then, or instead: [Modern Robotics](https://hades.mech.northwestern.edu/index.php/Modern_Robotics)** by Kevin Lynch and Frank Park, Northwestern. The kinematics, dynamics, planning and control of arms, as a free book with videos, code and a simulator. Take it when you want to compute an arm yourself, and to look things up later. *Book; advanced; free, certificate paid; a simulated robot; about 120 hours; from 2019.* The hours are those of the six courses on Coursera that follow the book; their marked exercises cost money.
- **Then, or instead: [Robotic Manipulation](https://manipulation.csail.mit.edu/)** by Russ Tedrake, MIT. How an arm sees a thing, finds a grasp, plans the way and moves, as a free online text that you can run. Take it when your arm moves already, and it shall find and grasp things that lie anywhere. *Course; advanced; free; a simulated robot; from 2026.*

[12 more for this stage](courses/README.md#arms) in the list of courses.
<!-- index:end -->

## Build this

**First without an arm.** Load the open [MuJoCo](../software/simulation/mujoco.md) model of the [SO-101](../robots/so-101.md) [2]. Write a
function that gives the place of the gripper from five joint angles, and compare it with what the simulator says. Then turn it round:
give a point, get the angles.

**Then on the table.** Build the arm: its page names the parts, the files and the traps, and the
[set for it](../lab-tools/sets/build-an-so-101/README.md) the tools. Put three crosses of tape where a block can lie, measure them from the
base, and let your program fetch the block from each.

**With an AI agent:** the skills [manip-moveit2](../../skills/manip-moveit2/SKILL.md) and
[manip-grasping](../../skills/manip-grasping/SKILL.md) hold the steps and the known faults for ROS 2.

## Ready when

These marks are our own judgement, not a standard:

- You name a point on the table, and the tip of the gripper stops within 1 cm of it, ten times out of ten.
- It fetches the block from all three crosses and drops it into a cup, eight times out of ten, and nobody touches the arm.
- You name a point that it cannot reach, and your program says so and does not move.

## Sources

1. [SO-101 in this wiki: joints, parts and files, with their sources](../robots/so-101.md), and [its repository](https://github.com/TheRobotStudio/SO-ARM100), accessed 2026-11-17
2. [MuJoCo Menagerie, robotstudio_so101](https://github.com/google-deepmind/mujoco_menagerie/tree/main/robotstudio_so101), accessed 2026-12-25
