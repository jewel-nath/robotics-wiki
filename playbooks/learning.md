---
type: playbook
name: Learning
summary: When a robot should be taught instead of programmed, and how - one task with fixed rules, limits outside the policy, fifty recordings, a small policy, and twenty tries against the programmed way.
tags: [action-policy, lerobot, safety, ros2]
keywords: [playbook, checklist, learning, imitation-learning, policy, demonstrations, dataset, training, evaluation, success-rate, act]
done: The learned policy beats the programmed way over the same twenty starts, inside limits that it cannot change
evidence: researched
last_verified: 2026-12-25
---

# Learning

**Stage 10 of 12.** A tested robot and a task that resists a program go in. A policy comes out that does it better, or the proof that you do not need one.

**In your hand at the end:** a dataset, a policy, and two counts out of twenty: programmed and learned.

**Who can do it:** you, after the stage [Robots That Learn](../wiki/education/robot-learning.md) of Education, with a graphics card or rented time. Most driving robots skip this stage.

## Before you start

- The gate of [stage 9](testing.md) is passed. A policy hides faults of the robot, it does not heal them.
- Limits of speed and force that hold without the policy: in the firmware, and the red button.

## Checklist

1. [ ] **First do it with a program,** and count twenty tries. For parking: a [printed marker](../wiki/software/perception/apriltag.md) and [Nav2's docking](../skills/nav-nav2/references/docking.md). Good enough? Skip this stage.
2. [ ] **Fix the task on paper:** places to start from, what counts as done, the time limit. Fix the camera with screws. [The protocol](../skills/learn-robot-learning/references/evaluation.md#protocol).
3. [ ] **Choose the smallest policy** that can do it, and read the licence of its weights. [Choose a policy](../wiki/guides/choose-a-robot-learning-policy.md).
4. [ ] **Compute the delay** from the picture to the wheel or joint, and from it the speed. [Delay](../wiki/concepts/delay-from-policy-to-motor.md).
5. [ ] **Set the limits outside the policy** and test them with nonsense orders, wheels in the air. [Limits for policy runs](../skills/learn-robot-learning/references/evaluation.md#limits-for-policy-runs).

   *With an AI agent:* it may start a training run and read its curves. It may not widen a limit, and it does not start the policy on the robot without your yes.
6. [ ] **Practise, then record fifty tries,** ten from each start. Other people in the picture? [Ask them first](../wiki/guides/what-a-robot-may-record-in-a-home.md#before-you-record). [How much to record](../wiki/guides/choose-a-way-to-collect-robot-data.md#how-much-to-record); [with a ROS 2 robot](../skills/learn-robot-learning/references/ros2.md).
7. [ ] **Look at the recordings** before you train: frozen pictures, jumps, wrong starts. [Checks of a dataset](../skills/learn-robot-learning/references/dataset-checks.md).
8. [ ] **Train, and test without the robot** on recordings that it never saw. [Training](../skills/learn-robot-learning/references/training.md).
9. [ ] **Run it wheels up, then slowly on the floor,** then at full speed. Stop at the first new kind of failure. [Stages of the first run](../skills/sim-to-real/SKILL.md#workflow), step 8.
10. [ ] **Count twenty tries** from the same starts as the program, in mixed order, and write each failure down.

## Gate

- The policy did better than the program from the same twenty starts. 18 against 14 can still be luck: [give the interval](../skills/learn-robot-learning/references/evaluation.md#3-report-numbers-with-an-interval), and try more when the two overlap.
- No try went beyond the limits, and the red button stopped it while the policy ran.
- The robot still does its other jobs: the tests of stage 9 pass again.

**Safety never depends on the policy.** For a robot that is sold, a learned part that carries the safety needs [an outside body](../wiki/guides/what-a-robot-must-meet-before-it-is-sold.md#when-an-outside-body-is-needed).

## The example robot

Task: park in front of the blue letter box, 10 cm away, from five places in the hall. The marker does it by program, so the policy has a rival.

- **What the camera sees:** `python tools/calc/camera_view.py --distance 0.5 --view-width 102 --pixels-across 640 --pixels-down 360` gives **sees across 1.23 m** and **pixel 1.93 mm**. The box is in the picture.
- **How fast it may go:** `python tools/calc/command_delay.py --picture-rate 30 --picture-delay 30 --thinking 370 --motor-delay 50 --hand-speed 0.1 --command-rate 30 --allowed-error 50` gives **delay 483 ms** and
  **moved blind 48.3 mm**. The times are assumed; measure yours. So 0.1 m/s for the last metre, a third of its speed.
- **Where it runs:** on a PC over Wi-Fi. The Pi stops the robot when the answer is late.
- **Data:** each recording holds the picture, the counted speed and the order from the joystick. In the [script of the skill](../skills/learn-robot-learning/references/ros2.md#record-with-rosbag2-and-convert) set `JOINTS = []` and `BASE = ["x.vel", "theta.vel"]`.

## What goes wrong most

- [The policy does nonsense](../wiki/guides/find-a-fault.md#the-trained-policy-moves-strangely-or-does-nonsense)
- [Good training, bad robot](../wiki/guides/find-a-fault.md#the-training-looks-good-but-the-robot-fails)
- [It pauses again and again](../wiki/guides/find-a-fault.md#the-arm-stops-for-a-moment-again-and-again-while-the-policy-runs)
- [Out of memory](../wiki/guides/find-a-fault.md#training-or-the-model-stops-with-out-of-memory)

## If you go back

The camera does not see what the task needs, or the computer is too slow: [stage 2](architecture.md). The robot does not repeat the same order twice in the same way: [stage 8](bringup.md).

Next: [Deployment](deployment.md).
