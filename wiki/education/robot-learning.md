---
type: stage
name: Robots That Learn
summary: Teach a robot by showing or by reward instead of programming each step - a first policy in the browser without a robot, then a task on an SO-101 arm with LeRobot, and how to judge honestly whether it works.
tags: [lerobot, action-policy, vla, so-101, sim-to-real]
keywords: [learn, course, machine-learning, imitation-learning, reinforcement-learning, demonstrations, policy, act, diffusion, dataset, training, gpu, colab]
picks: [lerobot-imitation, zero2robot, robot-learning-tutorial]
build: Train a policy that pushes a block in simulation, then teach an SO-101 arm to put a thing into a cup
build_with: [robot-learning/frameworks/lerobot, robots/so-101, robots/lekiwi, guides/choose-a-way-to-collect-robot-data]
evidence: researched
last_verified: 2026-12-25
---

# Robots That Learn

Some tasks are easy to show and hard to write down. You need Python from [Computer](computer.md). With a real arm, have it move by itself first:
the stage [Arms](arms.md).

## What to know

- **Policy:** a network that gets pictures and joint angles and gives the next motions. [What a network is](courses/README.md#neural-networks-3b1b), in four films.
- **By showing (imitation):** you steer the arm, the robot records, the policy copies. The usual way for tasks with the hand.
- **By reward (reinforcement):** the robot tries thousands of times in simulation. The usual way for [walking and balance](../guides/train-a-robot-to-walk-or-balance.md).
- **Data decide:** what no demonstration shows, the policy cannot do. Move the thing, change the light, show also how to repair a mistake.
- **Count honestly:** try it 20 times from starts that it never saw, and write down each failure. One good film proves nothing.
- **Large models (VLA):** [trained on many robots](../guides/choose-a-robot-learning-policy.md), they take words and pictures. You still show them your task.
- **Delay:** a robot acts on an old picture. [How far its hand moves meanwhile](../concepts/delay-from-policy-to-motor.md).
- **The computer:** training wants a graphics card, your own or a rented one. [How much for which policy](../robot-learning/frameworks/lerobot.md).

<!-- index:start -->
## Learn it from

- **Start with [Imitation Learning on Real-World Robots](https://huggingface.co/docs/lerobot/en/il_robots)** by Hugging Face, LeRobot. Steer a cheap arm by hand, record the task, train a policy and let it run. Take it when an SO-101 or another arm of LeRobot stands on your table. *Tutorial; intermediate; free; SO-101; from 2026.* Training wants a graphics card or a rented one; LeRobot's own advice is not to train on a processor.
- **Then, or instead: [zero2robot](https://zero2robot.com/)** by The zero2robot contributors. Train a first policy in minutes, then imitation, reward and small VLA models, one readable file each. Take it when you have no robot and want to know how learning works inside. *Interactive; intermediate; free; a simulated robot; from 2026.* Young, from July 2026, and few people use it yet. Runs on a laptop, or in Google Colab with a Google account.
- **Then, or instead: [Robot Learning: A Tutorial](https://arxiv.org/abs/2510.12403)** by Francesco Capuano and others, with Hugging Face's LeRobot. Why robots learn, then reward, imitation and models for many tasks, with code for LeRobot. Take it when you want the whole picture in one text before you choose a method. *Book; advanced; free; no robot; from 2025.*

[16 more for this stage](courses/README.md#robots-that-learn) in the list of courses.
<!-- index:end -->

## Build this

**First without a robot.** The first chapter of [zero2robot](https://zero2robot.com/ch0.0-quickstart/) trains a small network that pushes a block to its
place. Its makers measured about 3 minutes on a laptop without a graphics card, and 12 successes in 25 new starts [1]; we read the chapter and did not run
it. The course is young, so treat its code like any code from strangers: run it in Colab or in a container, not beside your private files. Then give it half of the demonstrations, and see what is left.

**Then a real arm.** With an [SO-101](../robots/so-101.md) and its leader arm ([what to order](../guides/parts-for-a-desk-arm.md)), choose one small task, such as a block into a cup. LeRobot's guide suggests
at least 50 recordings, 10 from each place where the thing may lie, with cameras that never move [2]. Train
[ACT](../robot-learning/policies/act.md) first; it is small and quick. An arm that shall also drive is the [LeKiwi](../robots/lekiwi.md).

Other ways to record than a leader arm, with their cost: [Choose a way to collect robot data](../guides/choose-a-way-to-collect-robot-data.md).

**A learned arm does things that nobody planned.** Keep face and hands out of its reach while it runs, clear the table, and keep the switch of its power in
your hand.

**With an AI agent:** the skill [learn-robot-learning](../../skills/learn-robot-learning/SKILL.md) holds the commands, from the first recording to the test.

## Ready when

These marks are our own judgement, not a standard:

- Your policy in simulation succeeds far more often than random motions, on starts that it never saw.
- The real arm does its task 16 times out of 20, with the thing at places between those that you recorded.
- You can say where it fails, and ten new recordings from there make it better.

## Sources

1. [zero2robot, chapter 0.0](https://zero2robot.com/ch0.0-quickstart/): time on a processor 2.83 minutes and 12 of 25 starts with seed 0, both by its makers, accessed 2026-12-25
2. [LeRobot: imitation learning on real robots](https://huggingface.co/docs/lerobot/en/il_robots), accessed 2026-12-25
