---
type: playbook
name: First power-on
summary: How to switch a robot on for the first time, step by step - measure, supply with a current limit, red button, battery, wheels in the air, floor, calibration, first drive - with what a person does and what an agent may do.
tags: [safety, power-design, calibration, ros2, ai-agents]
keywords: [playbook, checklist, bringup, first-power-on, power-up, smoke-test, emergency-stop, first-motion, odometry, imu, assembly]
done: The robot stands on the floor, drives a metre and a circle that the tape measure confirms, and stops each time the red button is pressed
evidence: researched
last_verified: 2026-12-25
---

# First power-on

**Stage 8 of 12.** A wired table, a body and tested programs go in. A robot comes out that drives slowly beside you, and stops when you say so.

**In your hand at the end:** the assembled robot, a page with every measured number, and a photo of the wiring.

**Who can do it:** two people. One works, the other keeps a hand on the red button and does nothing else.

## Before you start

- The gates of stages [3](mechanics.md), [4](electronics.md), [5](firmware.md) and [6](software.md) are passed, and the predictions of [7](simulation.md) are written down.
- A [bench supply with a current limit](../wiki/lab-tools/measuring/dc-power-supply.md), a multimeter, glasses, a clear table and a clear floor. Stairs closed, children and pets in another room.
- Both have read [Before you touch anything](../wiki/guides/find-a-fault.md#before-you-touch-anything).

**A lithium battery that smells, hisses, smokes or swells:** do not touch or carry it. Leave the room and [call the fire service](../wiki/lab-tools/safety/lipo-bag-extinguisher.md#using-it).

## Checklist

**Supply off, or battery out, before you plug or unplug anything.**

1. [ ] **Put everything into the body, without battery,** and take a photo. Then measure again: no beep from plus to minus, each plug the right way round. [What to measure](../wiki/guides/size-the-power-and-the-emergency-stop.md#before-the-first-power-on).
2. [ ] **Bench supply on, low limit, computer and motor board unplugged.** The converter gives its voltage, and the supply shows almost no current. It shows its limit? Off, and look for the short.
3. [ ] **Supply off, plug the computer in, raise the limit, supply on.** It starts and stays on for ten minutes. Nothing smells, no wire is warm.
4. [ ] **Supply off, plug the motor board in, wheels in the air, no program that sends a speed, supply on, press start.** Nothing moves by itself. Press the red button: the motor side is dead, the computer stays on. Let it out: nothing starts.
5. [ ] **Red button pressed, let the agent do its checks that move nothing:** clocks, devices, frames, sensors. [Steps 1 to 8](../skills/ops-bringup/references/first-power-on.md).

   *With an AI agent:* this is its part of the day. Reading is free. Before step 7 it asks, and it goes on only when the person at the button says yes.
6. [ ] **Unplug the supply, and now the battery,** charged by its own charger, through its fuse. The red button works as before.
7. [ ] **First motion, wheels in the air,** at 0.05 m/s for two seconds. Both wheels turn forwards and stop when the messages stop. [Step 9 there](../skills/ops-bringup/references/first-power-on.md#9-first-motion-only-after-the-person-confirms).
8. [ ] **Stop it in every way while the wheels turn:** first look that the [door of the relay's test button](../wiki/components/power/emergency-stop.md#traps) is open; then red button, program killed, cable to the board pulled, Wi-Fi off. Write each time down. After the red button, stop the program before you press start: [why](../wiki/concepts/pid-control.md#common-mistakes). [Tests of a stop](../skills/arch-safety/references/stop-chain.md#tests).
9. [ ] **On the floor:** drive one metre along a tape measure, then turn once round. Put the difference into the wheel's diameter and the distance of the wheels. [Wheels and odometry](../wiki/concepts/wheels-and-odometry.md).
10. [ ] **Check the sensors on the moving robot:** the gyro stands still when the robot does, and walls stay one line when it turns. [Motion sensor](../skills/perception-slam/references/imu.md), [lidar](../skills/perception-lidar/SKILL.md#checks), [camera](../skills/perception-camera/references/calibration.md).
11. [ ] **First map and first goal,** at half speed, with somebody walking beside it, hand ready.
12. [ ] **Shut the computer down** (`sudo shutdown now`), **then take the battery out.** Write the day's numbers and the version of the programs into the project.

## Gate

Our own judgement, not a standard:

- The red button stopped it ten times out of ten, and letting it out never started it.
- A dead program, cable or network stops it within half a second, each time.
- One metre is right within 2 cm, and one turn within 5°.
- It ran for half an hour, and no plug, wire or motor got too warm to hold.

**A full list of ticks does not make a robot safe.** It says that these tests passed on this day. Keep the distance, the slow speed and the hand at the button.

## The example robot

- **Limits of the bench supply:** 11.1 V; 0.1 A for step 2, 3 A for step 3 (25 W for the computer, with its converter, are about 2.5 A), 3 A for step 4 with the wheels free. A small supply on USB-C gives no more than its charger: take one of 65 W.
- **One metre:** `python tools/calc/robot_speed.py --drive two-wheels --wheel-1 32 --wheel-2 32 --wheel-diameter 90 --width 160 --time 6.63` gives **x 1.000 m**. The tape says 0.97? Then the wheel is really 87.3 mm.
- **One turn:** `python tools/calc/robot_speed.py --drive two-wheels --wheel-1 -16 --wheel-2 16 --wheel-diameter 90 --width 160 --time 6.667` gives **heading 360 °**. It turned only 350°? Then the wheels stand
  164.6 mm apart for the sum.
- First the metre, then the turn: a wrong wheel spoils both.

## What goes wrong most

- [The computer restarts when the motors move](../wiki/guides/find-a-fault.md#the-computer-or-board-restarts-when-the-motors-move)
- [One wheel turns the wrong way](../wiki/guides/find-a-fault.md#one-wheel-turns-the-wrong-way-or-the-robot-spins-instead-of-driving-straight)
- [Motors jump at switch-on](../wiki/guides/find-a-fault.md#motors-or-servos-jump-when-i-switch-on)
- [The base ignores the command](../wiki/guides/find-a-fault.md#the-base-ignores-cmd_vel)

## If you go back

A short, a hot wire or a weak supply: [stage 4](electronics.md). It does not stop in time: [stage 5](firmware.md), and nothing drives until it does. It tips: [stage 3](mechanics.md).

Next: [Testing](testing.md). You can already make the pictures of [stage 12](showing.md).
