---
type: playbook
name: Architecture
summary: How to decide on paper which computer does what, how strong the motors and how big the battery must be, what the red button cuts, and which parts to buy, before anything is drawn or ordered.
tags: [power-design, safety, ros2]
keywords: [playbook, checklist, architecture, block-diagram, system-design, power-budget, motor-sizing, battery, fuse, emergency-stop, bill-of-materials]
done: A block diagram, the sums for motors, battery, fuse and wire, a drawing of the stop, and a list of parts within the budget
evidence: researched
last_verified: 2026-12-25
---

# Architecture

**Stage 2 of 12.** The page of numbers goes in. A drawing with sums comes out, and a list of parts that you can order.

**In your hand at the end:** a block diagram, five sums, a drawing of the stop, and the parts on order.

**Who can do it:** you alone up to about 30 V and a few kilograms. Above 60 V, or with an arm that can hurt somebody, ask a person who has done it.

## Before you start

The page of [stage 1](requirements.md), with a number for mass, speed, ramp and running time.

## Checklist

1. [ ] **Draw every motor, sensor, board and computer, and the lines between them.** Each motor gets its orders from one place, each sensor has one program that reads it. [Structure a robot's software](../skills/arch-robot-architecture/SKILL.md).

   *With an AI agent:* let it draw from your list, with a tool from [this skill](../skills/diagram-figures/SKILL.md). It adds no part that you did not name.
2. [ ] **Decide which computer does what.** What must work without a network stays on board: motor control, stopping, seeing obstacles. [Choose a robot computer](../wiki/guides/choose-a-robot-computer.md).
3. [ ] **Compute the motors.** The steady torque is below what the motor gives all day; for small gear motors that is a quarter of stall. Figures: [motors](../wiki/components/motors/README.md). Calculator: [drive motor](../wiki/concepts/size-a-drive-motor.md), or [the joint of an arm](../wiki/concepts/size-an-arm-joint.md).
4. [ ] **Choose the sensors.** Each answers a question that the job asks. [Lidar and depth camera](../wiki/guides/choose-a-lidar-and-a-depth-camera.md).
5. [ ] **Add up the watts** ([what to plan for each part](../wiki/guides/size-the-power-and-the-emergency-stop.md#1-add-up-the-watts)) **and compute the battery:** the running time of stage 1, and a peak that leaves a quarter of the pack's limit free. [Battery](../wiki/concepts/battery-run-time-and-peak-current.md).
6. [ ] **Compare voltages.** Each part bears the full pack and still works at the empty one. [A table of packs and parts](../wiki/guides/size-the-power-and-the-emergency-stop.md#3-watch-the-voltage-24-v-is-not-24-v).
7. [ ] **Compute the fuse, then the wire.** The fuse is smaller than what the wire carries. [Wire and fuse](../wiki/concepts/wire-voltage-drop-and-fuse.md).
8. [ ] **Draw the stop:** what the button cuts, what stays on, what then rolls or falls, and what starts the robot again. [The emergency stop](../wiki/guides/size-the-power-and-the-emergency-stop.md#8-the-emergency-stop).
9. [ ] **Choose board and software together:** a ready board that a known package supports, with your lidar. For a small base: [linorobot2](../wiki/software/navigation/linorobot2.md). Else [make or buy a board](../wiki/guides/make-or-buy-a-controller-board.md).
10. [ ] **Write the list of parts and order.** Open each maker's page again: price, stock, voltage, shaft, plug. A list to fill in: [bom.md](../templates/project/bom.md).

    *With an AI agent:* it may fill the list and mark what it could not read. It does not order.

## Gate

- Each sum passes, with your own numbers, and says of each input: measured, the maker's figure, computed or assumed.
- Follow the plus wire on the drawing with a finger: battery, fuse, then everything else. Nothing sits before the fuse.
- Follow the stop: it works with the computer switched off, and letting the button out starts nothing.
- The sum of the list is within the budget, also with what has no price yet.

## The example robot

- **The motors, first try.** A wheelchair ramp: `python tools/calc/drive_motor.py --mass 1.2 --wheel-diameter 90 --speed 0.3` asks for **steady torque 0.0299 N·m**. The motor
  stalls at 0.12 N·m, so it gives 0.03 all day. Nothing is left.
- **Second try.** Back to stage 1: the flat has no such ramp, 3° are enough. `python tools/calc/drive_motor.py --mass 1.2 --wheel-diameter 90 --speed 0.3 --slope 3` asks for
  **steady torque 0.0218 N·m** at a **wheel speed 63.7 rpm**. A quarter stays free, and the motor can turn at 200 rpm.
- **Watts, planned:** computer with lidar and camera 11, lost in its converter 1, board 1, motors under 1, coil of the relay 2: 16 W. All at once, with both wheels blocked
  (2 × 1.1 A × 12 V) and the computer at its 25 W: 58 W.
- **The battery:** `python tools/calc/battery.py --average-power 16 --peak-power 58 --capacity 1.8 --nominal-voltage 11.1 --empty-voltage 9.9` gives **run time 1.06 h** and
  **peak current 5.86 A**. The pack may give 9 A.
- **Fuse and wire:** `python tools/calc/wire_and_fuse.py --current 5.9 --length 0.5 --voltage 9.9` gives **fuse 7.5 A** and **wire 18 AWG**. One fuse is enough here, because every
  power wire behind it is 18 AWG, also the wires to the two buttons and the coil. Take one thinner, and it needs a fuse of its own.
- **Voltages:** the pack has 12.6 V when full. The driver board takes 7 to 13 V, the motors are for 12 V, the converter takes 5.5 to 50 V.
- **Who does what:** the ESP32 holds the wheel speeds and stops them when no order comes. The Raspberry Pi maps, plans and sees obstacles. A laptop only shows it.
- **The parts:** [the list with its sum](README.md#parts-of-the-example-robot). It leaves little of the $500 for what has no price there; the camera can wait until stage 10. The drawing of the stop is in [stage 4](electronics.md#the-example-robot).

## What goes wrong most

- [The computer restarts when the motors move](../wiki/guides/find-a-fault.md#the-computer-or-board-restarts-when-the-motors-move): one converter for both.
- [A motor gets hot](../wiki/guides/find-a-fault.md#a-motor-or-servo-gets-hot): it was chosen by its stall torque.
- [The battery is empty much too soon](../wiki/guides/find-a-fault.md#the-battery-is-empty-much-too-soon): the computer was forgotten in the sum.

## If you go back

Motors too weak, pack too small or list too dear: open [stage 1](requirements.md) and change mass, ramp, speed or time. Do not make the rule softer.

Next: [Mechanics](mechanics.md) and [Electronics](electronics.md), side by side. Software and simulation can begin too.
