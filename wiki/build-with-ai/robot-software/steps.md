---
type: ai-steps
name: "Write robot software with AI: the steps"
summary: How to get from a list of topics to a robot that drives and stops with an AI agent, in nine steps, from the first look to the recording, with the rules to give the agent and the faults to look for.
tags: [ai-agents, ros2, gazebo, safety]
keywords: [robot-software, colcon, launch-testing, qos, tf, simulation, first-motion, emergency-stop, rosbag, bringup, udev]
job: robot-software
evidence: researched
last_verified: 2026-12-25
---

# Write robot software with AI: the steps

From a list of topics to a robot that drives, and that stops. Which tool to take is on [the page before](README.md). Read on 2026-12-25. Lines without a number are the
wiki's own advice, or come from its skills, which were read in the sources and not run.

## Nine steps

| Step | The AI | You | Go on when |
|---|---|---|---|
| 1. The brief | asks for what is missing | give the robot, the version of ROS, the sensors, the largest speed, and what must stop it | each wish has a number and a unit |
| 2. Look first | lists topics, types, QoS, frames and running nodes, and changes nothing | compare with the robot in front of you | its list is right |
| 3. The plan | draws which node gives what to whom, with frames and units | agree, or take a known package in place of a new one | each topic has one giver, and `cmd_vel` too |
| 4. One package | writes it, builds it, reads the warnings | read the size of the change | a fresh copy builds in the same container |
| 5. A test that runs | starts the node, sends messages, checks the answers | plant a fault, such as a wrong topic name | the test finds it |
| 6. The whole robot, simulated | starts everything in [Gazebo or MuJoCo](../../guides/choose-a-simulator.md) and kills one node after the other | watch what the robot does then | it stops when a sensor or the driver dies |
| 7. The real robot, eyes only | reads sensors, frames, rates and clocks | wheels off the ground, motor power off | the picture on the screen is the room |
| 8. First motion | asks before each command | clear the floor, set the lowest speed, **keep a hand on the emergency stop** | it stops when you press, when you kill the node, and when the network is gone |
| 9. Record and compare | records a bag, and compares it with the simulation; a second agent reads the changes | drive the same way three times | it does the same thing each time |

The skills go through these steps with commands: [nodes and tests](../../../skills/ros2-core/SKILL.md), [the description of the robot](../../../skills/ros2-robot-description/SKILL.md),
[motors](../../../skills/ros2-control/SKILL.md), [navigation](../../../skills/nav-nav2/SKILL.md), [start-up](../../../skills/ops-bringup/SKILL.md) and
[the layers that stop a robot](../../../skills/arch-safety/SKILL.md).

**Before step 8 the firmware must stop the motors by itself** when no command comes. If yours does not, begin with
[its four tests](../firmware/steps.md#four-tests-of-the-stop). The full list for that day: [first power-on](../../../skills/ops-bringup/references/first-power-on.md).

## Rules to give the agent

- **Reading is free, moving is not.** Any command that can move a motor waits for a yes, each time. That counts for `ros2 topic pub`, actions, services and
  launch files that start a controller.
- It looks at the running system before it changes code, and it names the version of ROS that it writes for.
- It takes an existing package before it writes one.
- It says for each result: built, tested with running nodes, seen in simulation, or seen on the robot.
- It may not raise a speed limit or a time limit, or make a safety zone smaller, so that a test passes.
- It works in its own branch and its own container, and changes nothing on the robot's computer that is not in the repository.

## Faults to look for

| Look for | What happened |
|---|---|
| it builds, and fails when it runs | 56.5 % of all answers in one test: wrong names, no answer, wrong times [1] |
| a client that never gets its answer | in the same test every model failed every task about calling a service [1] |
| parts that pass, and a robot that does not drive | lidar, maps and camera had passed their tests; timing, motor control and joining them stopped the project [2] |
| code that nobody built | the makers of a skill set compared two packages by reading them. Neither had been built, and both had faults that stop a build [3] |
| a camera that has another name after it was plugged in again | the picture was gone until a person found it [4]. Use [fixed names](../../../skills/ops-bringup/references/udev.md) |
| wires described twice, in two ways | a hobbyist got different directions for the same circuit, and had to ask again [5]. Draw it before you connect it |
| a long talk that costs much | the same person used up a month's money in a weekend. One question for each talk, and a file with the facts of the robot [5] |

## Sources

1. [ROSTrans](https://arxiv.org/html/2610.41168v1), accessed 2026-12-25
2. [T. Rossbottom: ROSMASTER M1 development using AI](https://hackaday.io/project/207301-rosmaster-m1-development-using-ai), 2026-11-06, accessed 2026-12-25
3. [Robotics Agent Skills: README](https://github.com/arpitg1304/robotics-agent-skills), accessed 2026-12-25
4. [M. Riazantsev: The code was the easy part](https://dev.to/maxriazantsev/the-code-was-the-easy-part-5ap4), October 2026, accessed 2026-12-25
5. [HomeBrew Robotics Club: Vibe coding with Claude](https://groups.google.com/g/hbrobotics/c/N8qfZ2rGB10), May 2026, accessed 2026-12-25
