---
type: ai-tests
name: "Write robot software with AI: the tests"
summary: What robot software written by AI has really shown by December 2026 - an arm that did 23 of 30 tries, a camera stand made in 12 hours, a car that never drove by itself - and a benchmark in which most code was built and then failed.
tags: [ai-agents, ros2, benchmark, moveit]
keywords: [robot-software, openrua, rostrans, body-of-thought, franka, unitree-g1, rosmaster, raspberry-pi, claude-code, codex]
job: robot-software
evidence: researched
last_verified: 2026-12-25
---

# Write robot software with AI: the tests

The strongest result: an agent with nothing but a terminal on the robot did 23 of 30 tries with a real arm, as its authors report [1]. **Nobody was found who measured a whole
robot whose software an AI had written.** The words in bold are explained [here](../README.md#how-to-read-a-page). Nothing was run for this wiki.

## Robot software made with AI

| What | AI and tools | Result | What a person did |
|---|---|---|---|
| Franka arm on a table: put things on plates, nest cups, set bottles upright [1] | Codex with OpenRUA, ROS 2 | **Made** (authors): 23 of 30 tries, ten tasks, each from the start and within 30 minutes | set up the arm and the driver, watched |
| Unitree G1 humanoid: long tasks with the whole body [2] | a coding agent with a ROS 2 stack | **Made** (authors): trying again with what the real robot showed was "critical". The abstract gives no number | built the stack and the controllers |
| Camera stand on a Raspberry Pi, with object detection and updates that undo themselves [3] | Claude, ROS 2, Docker | **Made** by a web programmer new to ROS 2, in about 12 hours. Nothing in it moves. 11 to 12 pictures a second, after the size of the picture was halved | made the plan, solved the network and the camera |
| Yahboom ROSMASTER M1: explore a home by itself [4] | ChatGPT and Codex, ROS 2 | **Checked,** not made: lidar, maps and camera passed many tests, but it never drove by itself in a way one could trust. After weeks the maker's software went back on | an engineer gave the goals and judged |
| A floor robot that maps rooms, with lights and warning sounds [5] | Claude Opus 4.7 | **Made,** says its owner, who is no programmer. No measurements | watched the robot, told what it did, built the circuit |

## Benchmarks

| Test | Task | Result |
|---|---|---|
| ROSTrans [6] | 108 pieces of code from more than 70 projects, from ROS 1 to ROS 2; each is started and tested | first answer: 10.9 % right for the best of six models. After three rounds with the errors: 49.1 % (Claude Opus 4.6) and 47.2 % (GPT-5.5) |
| OpenRUA in simulation [7] | an arm in two known test sets | 99.0 % and 87.0 % with Claude Opus 5 (authors, abstract) |
| Test-driven controllers [8] | drive through a map in 2D and in Webots | testing and repairing made the code more reliable than one answer (abstract, without a number) |

The two models with 49.1 and 47.2 % got their three rounds in a first, small study, say the authors [6].

## What they agree on

1. **Run it.** In ROSTrans 26.1 % of the answers did not build, and 56.5 % built and then failed [6].
2. **Errors are the best teacher.** Where the agent could try again, more came out: in ROSTrans over four times as much [6].
3. **Simulation flatters.** The same idea reached 87 to 99 % in simulation [7] and 77 % on a real arm [1]; the tasks were not the same.
4. **The code is the small part.** Computers that are too slow, networks, cameras and clocks took the time [3][4].

## Sources

1. [OpenRUA: trials on a real robot](https://anon-openrua.github.io), the authors' page, accessed 2026-12-25
2. [Body-of-Thought, abstract](https://arxiv.org/abs/2612.37604), accessed 2026-12-25
3. [M. Riazantsev: The code was the easy part](https://dev.to/maxriazantsev/the-code-was-the-easy-part-5ap4), October 2026, accessed 2026-12-25
4. [T. Rossbottom: ROSMASTER M1 development using AI](https://hackaday.io/project/207301-rosmaster-m1-development-using-ai), 2026-11-06, accessed 2026-12-25
5. [HomeBrew Robotics Club: Vibe coding with Claude](https://groups.google.com/g/hbrobotics/c/N8qfZ2rGB10), May 2026, accessed 2026-12-25
6. [ROSTrans](https://arxiv.org/html/2610.41168v1), accessed 2026-12-25
7. [OpenRUA, abstract](https://arxiv.org/abs/2610.02459), accessed 2026-12-25
8. [Test-Driven Agentic Framework for Reliable Robot Controller, abstract](https://arxiv.org/abs/2603.00455), accessed 2026-12-25
