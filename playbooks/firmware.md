---
type: playbook
name: Firmware
summary: How to get from a table of pins to a wheel that holds its speed, and that stops by itself when nobody commands it, with the first motor test on the bench and the four tests of the stop.
tags: [esp32, safety, micro-ros, ai-agents]
keywords: [playbook, checklist, firmware, microcontroller, flashing, encoder, pid, watchdog, command-timeout, platformio, first-motor]
done: Each wheel holds its speed, counts the right way, and stops by itself within half a second when no command comes
evidence: researched
last_verified: 2026-12-25
---

# Firmware

**Stage 5 of 12.** A wired table goes in. A board comes out that turns a wheel as told, and stops it when nobody tells it anything.

**In your hand at the end:** the program in Git, its build number on the board, and the measured times of four stop tests.

**Who can do it:** you and an AI agent. The agent writes and flashes, you hold the switch. Never ran a program on a board? First [Electronics](../wiki/education/electronics.md) and [Motion](../wiki/education/motion.md) in Education.

## Before you start

- The gate of [stage 4](electronics.md) is passed, with its table of pins.
- If your program speaks ROS 2, as linorobot2 does, do steps 1 and 2 of [stage 6](software.md) first: the tests need somebody who sends orders.
- [Supply with a current limit, clamps and glasses](../wiki/lab-tools/sets/test-a-motor/README.md). The battery stays in its box.

## Checklist

1. [ ] **Write the brief:** exact board, pins, voltages, largest current, and what "stopped" means for each motor. [Nine steps with AI](../wiki/build-with-ai/firmware/steps.md).
2. [ ] **Take a program that exists,** and change its settings only. For a small base: [linorobot2](../wiki/software/navigation/linorobot2.md), whose list of boards you checked in stage 2.
3. [ ] **Fix all versions, and build with one command** from a fresh copy. [Build and flash](../skills/fw-mcu/references/build-flash.md).
4. [ ] **Stop first, before anything moves:** outputs off at the start, a time limit for commands, a speed control that starts from zero after each stop, a watchdog. Look for all four in the program that you took. [Command watchdog](../skills/fw-mcu/references/command-watchdog.md).

   *With an AI agent:* it shows you the lines, or adds them. It may not make a limit wider so that a test passes.
5. [ ] **Switch the motor supply off, then flash.** The board answers with the new build number. [The skill for boards](../skills/fw-mcu/SKILL.md).
6. [ ] **Give the port a fixed name,** so that it is the same after a restart. [Names for devices](../skills/ops-bringup/references/udev.md).
7. [ ] **Turn each wheel once by hand, forwards.** The counter goes up, by the counts of one turn. No counts on USB power alone? Then the encoder is fed by the motor supply: switch it on, with the outputs still off.
8. [ ] **First motor:** clamped, nothing on its shaft, low current limit, hand on the switch. It turns the right way, slowly. [The first power-on of a motor](../wiki/build-with-ai/firmware/steps.md#the-first-power-on).

   *With an AI agent:* it asks before every command that can move something, and waits for your yes.
9. [ ] **Find the gains** in the calculator, then turn them down for the real wheel. [PID control](../wiki/concepts/pid-control.md).
10. [ ] **Do the four tests of the stop** and write the times down: program stopped, cable pulled, loop hung, board reset. [Four tests](../wiki/build-with-ai/firmware/steps.md#four-tests-of-the-stop).

## Gate

- All four tests pass three times in a row. The motor stops within 0.5 s and does not start again by itself. Less is better: 0.2 s is the example in the skill.
- The wheel stays within 5 % of its speed while you brake it gently with a piece of wood, and settles within one second. The marks of [Motion](../wiki/education/motion.md#ready-when), our own judgement.
- With the encoder unplugged the motor stops, and does not run away.

The time limit is no emergency stop: it sits in the same chip that may fail.

## The example robot

- **Program:** the firmware of linorobot2 for the driver board (`gendrv`), in its state of 2026-12-20 or later: the older one can [race off after a stop](../wiki/software/navigation/linorobot2.md#traps). Settings: two wheels, 90 mm, 160 mm apart, 4,200 counts a turn (computed: 7 × 4 × 150). Its test programs `test_motors` and `test_sensors` turn one wheel and read the sensors.
- **Straight on with a turn:** `python tools/calc/wheel_speeds.py --drive two-wheels --forward 0.3 --turn 60 --wheel-diameter 90 --width 160` gives **wheel 1 45.9 rpm** on the left and **wheel 2 81.4 rpm** on the right.
- **First gains:** `python tools/calc/pid.py --p 0.01 --i 0.05 --d 0 --target 64` gives **overshoot 0.00 %** and **settling time 0.320 s**, for a simulated wheel of 200 rpm. The real one will differ.
- **On the bench:** the supply stands in for the battery, at 12 V and 1 A, with the red button in the circuit. The converter of the Pi is unplugged, and your laptop sits on the USB plug.

## What goes wrong most

- [A wheel goes to full speed by itself](../wiki/guides/find-a-fault.md#a-wheel-goes-to-full-speed-by-itself): it counts the wrong way.
- [The motor hums and does not turn](../wiki/guides/find-a-fault.md#the-motor-hums-or-twitches-but-does-not-turn)
- [It keeps moving when the program stops](../wiki/guides/find-a-fault.md#the-robot-keeps-moving-after-the-program-or-connection-stops)
- [The computer does not find the board](../wiki/guides/find-a-fault.md#the-computer-does-not-find-the-board)

## If you go back

No signal, or two signals on one pin: [stage 4](electronics.md). The motor is hot or too weak without a load: the choice of [stage 2](architecture.md) was wrong.

Next: [Software](software.md).
