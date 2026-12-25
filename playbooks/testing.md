---
type: playbook
name: Testing
summary: How to prove that a robot does what the first page promised - tests of the program at each change, sensors pulled on purpose, stopping, driving, running time, heat - with a table of required, predicted and measured.
tags: [safety, ros2, sim-to-real, nav2]
keywords: [playbook, checklist, testing, test-plan, validation, acceptance-test, hardware-in-the-loop, field-test, regression, stopping-distance, success-rate, rosbag]
done: Each requirement of the first page has a measured number beside it, and each one passes or was changed on purpose
evidence: researched
last_verified: 2026-12-25
---

# Testing

**Stage 9 of 12.** A robot that drives goes in. A table comes out: what was asked, what was predicted, what was measured.

**In your hand at the end:** that table, the recordings behind it, and a list of what still fails.

**Who can do it:** you and one more person for everything that moves. Somebody who did not build it finds more.

## Before you start

- The gate of [stage 8](bringup.md) is passed. The red button is tested today, not last week.
- A clear room, and a rule who may be in it. Test with boxes and an old shoe on a stick, never with a person's foot.

## Checklist

1. [ ] **Write one test for each requirement of [stage 1](requirements.md),** with its pass mark and how often you try, before the first run.

   *With an AI agent:* it writes the plan and counts. It may not leave a failed try out, nor change a mark after the run.
2. [ ] **Test the program at each change,** without a robot, by a machine that does not forget. [Tests on GitHub](../skills/ops-docker-ci/SKILL.md).
3. [ ] **Run the simulation again** with the weighed mass and the measured times. Compare it with the predictions. [The gap to reality](../skills/sim-to-real/references/reality-gap.md).
4. [ ] **Break it on purpose, wheels in the air:** pull the lidar, the camera, the network, and stop each program. Each time it stops or says so. [Tests of a stop](../skills/arch-safety/references/stop-chain.md#tests).
5. [ ] **Measure the way to stop** at full speed with the full load, by button and by lost network, on the smoothest floor and down the ramp. [Braking](../wiki/concepts/tipping-and-braking.md).
6. [ ] **Drive ten goals through all rooms,** then with boxes in the way, chair legs and an open drawer. [Checks for driving](../skills/nav-nav2/SKILL.md#checks).
7. [ ] **Run the battery down** in real work, until the robot itself says that it is low. Read a watt meter in the battery lead. [Running time](../wiki/concepts/battery-run-time-and-peak-current.md#in-practice).
8. [ ] **Feel and measure heat** after half an hour of full work: motors, drivers, converter, plugs. [Thermal camera](../wiki/lab-tools/testing/thermal-camera.md).
9. [ ] **Record each run,** and keep the ones that failed. [Record and replay](../skills/perception-slam/references/bags-evaluation.md).
10. [ ] **One day where it will live,** with you in the same room. Write down each time when you had to help.

## Gate

- The table has no empty cell. Each requirement passes, or stage 1 was changed with a reason.
- Nothing is open that could hurt somebody.
- Nine goals out of ten are reached within 20 cm: the mark of [Driving](../wiki/education/driving.md#ready-when), our own judgement.
- The button stopped it each time. One failure sends you back to stage 4.

**Few tries prove little.** Ten out of ten still fits a robot that fails one time in four (computed, 95 % interval from 72 % up). For what can hurt, try more often. And passed tests do not replace the
[risk assessment](../skills/arch-safety/SKILL.md#workflow) of a robot for other people.

## The example robot

| Required | Predicted | Measured |
|---|---|---|
| at most 1.2 kg with 200 g of load | 1.2 kg | |
| climbs 3° | yes | |
| 0.3 m/s | yes: the wheels need 64 of their 200 rpm | |
| stops within half a second after the network fails | about 0.2 m of way | |
| stops after the red button | up to 0.3 m of way | |
| runs 45 minutes | 64 minutes | |
| crosses 5 mm | yes, the ball is the limit | |

The third column stays empty: nobody has built it. Copy the table for your own robot.

## What goes wrong most

- [It brushes corners or drives into things](../wiki/guides/find-a-fault.md#the-robot-brushes-corners-or-drives-into-things)
- [It drifts away on the map](../wiki/guides/find-a-fault.md#the-robot-drifts-away-from-its-place-on-the-map)
- [The battery is empty too soon](../wiki/guides/find-a-fault.md#the-battery-is-empty-much-too-soon)
- [It works in simulation only](../wiki/guides/find-a-fault.md#it-works-in-simulation-but-not-on-the-robot)

## If you go back

| It fails at | Open |
|---|---|
| stopping by the button | [Electronics](electronics.md) |
| stopping by itself | [Firmware](firmware.md), then [Software](software.md) |
| ramp, speed, running time | [Architecture](architecture.md) |
| tipping, sill, rattling | [Mechanics](mechanics.md) |
| finding its way | [Software](software.md), in [Simulation](simulation.md) first |

After the repair the gate of that stage and of each later one is tested again.

Next: [Learning](learning.md) only if the robot needs it. Else [Deployment](deployment.md).
