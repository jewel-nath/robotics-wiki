---
type: concept
name: How fast a bus is
summary: How many times a second a servo bus or a CAN bus can read and command all joints of a robot, and why the waiting for answers and for USB costs more than the bits; with a calculator.
tags: [can-bus, torque-control]
keywords: [bus, can, serial, baud, dynamixel, feetech, sync-read, control-rate, latency, usb, ftdi, bus-load, bit-stuffing, update-rate, calculator]
area: firmware
calculator: tools/calc/bus_speed.py
prerequisites: []
related: [can, servo-adapter, fw-serial-can, feetech-sts3215, damiao-dm-j, delay-from-policy-to-motor]
evidence: researched
last_verified: 2026-12-30
---

# How fast a bus is

All servos of an arm share one wire. While one speaks, the others wait. That sets how many times a second the robot can feel and correct itself.

## The idea

A round has three parts:

- **Bits on the wire.** A faster bus makes this part shorter, and only this part.
- **Waiting for the motor.** Each one takes a moment before it answers.
- **Waiting for USB.** The adapter collects bytes before it hands them on. If the program asks one motor, waits, and asks the next, it pays this for every joint.

So the way of asking matters more than the baud rate: **one message for all motors** in place of one for each.

## The math

| Symbol | Is | Unit |
|---|---|---|
| J | joints on the bus | |
| r, w | bytes read from and written to each joint | |
| B | bit rate | bit/s |
| t₁, t₂ | time until a motor answers, delay of the USB adapter | s |

```text
serial servos, one message for all
  bytes = (A + J) + J · (E + r) + (A + J · (1 + w))
  round = 10 · bytes / B + J · t₁ + t₂
  Dynamixel, protocol 2.0:  A = 14, E = 11
  Feetech STS and SCS:      A = 8,  E = 6
CAN, 11-bit address, at worst
  bits  = J · ((55 + 10 · r) + (55 + 10 · w))
  round = bits / B + t₁ + t₂
use of the bus = round · rounds a second
```

A byte on a serial wire takes ten bits, with start and stop. The numbers A and E are counted from the packets of ROBOTIS [1] and from the program of Feetech [2]. On CAN, extra "stuff" bits are put in where five equal bits follow each other; 55 + 10 for
each byte is the longest that can happen [3].

## Worked example

The six [servos](../components/motors/feetech-sts3215.md) of an [SO-101](../robots/so-101.md) at 1 Mbaud, read and commanded together 50 times a second:

```bash
python tools/calc/bus_speed.py --bus feetech --joints 6 --bit-rate 1000 --rate 50
```

```text
bus            feetech
joints         6
bit rate       1000 kbit/s
rate           50 Hz
read bytes     8 bytes  (assumed)
write bytes    4 bytes  (assumed)
asked          together  (assumed)
answer delay   500 µs  (assumed)
usb delay      1 ms  (assumed)

round time     5.36 ms
highest rate   187 Hz
joint updates  1119 1/s
use            26.8 %
on the wire    25.4 %
```

**Plenty of room.** But look at the last line: three quarters of the round is waiting. Now the same arm, asked `one-by-one` through an adapter that waits 16 ms each time: a round takes 200 ms, five rounds a second. Nothing on the arm has changed.

**Under ros2_control** the open driver for these servos reads 4 bytes (place and speed) and writes 7 from each joint in every round [5]. That makes 2.3 ms with a
return delay of 0, and 5.3 ms with 500 µs: 435 or 189 rounds a second at best (computed). The open [ROS 2 packages of the SO-101](../robots/so-101.md#ros-2) stay at 50 to 200 a second; 200 fits only with a return delay of 0.

**CAN:** seven [Damiao](../components/motors/damiao-dm-j.md) joints, 8 bytes each way at 1 Mbit/s, need 1.9 ms on the wire. 200 rounds a second are comfortable; 500 leave no room for anything else.

## What others measured

Legged robots with twelve STS3215 on one bus at 1 Mbaud. Each round reads all twelve and commands all twelve, but for the second line:

| Who | Way | Time of a round | Rounds a second |
|---|---|---|---|
| [mcdog](../robots/mcdog.md), Raspberry Pi 5, CH343 chip | 8 bytes from each, power out | 3.8 ms on the bus, 4.5 with the program | **221** [6] |
| [OpenRoboticDog](../robots/openroboticdog.md), Raspberry Pi 5 | reading alone: positions, or 15 bytes from each | 3.0 or 4.0 ms; commanding 0.5 ms more [7] | — |
| mcdog | 15 bytes from each, with the current | 5.0 ms, 6.2 with the program | 161 [6] |
| [smalldog](../robots/smalldog.md), Orange Pi 5 Pro, CH340 chip | reading and commanding | 2.0 ms for each message, however short: about 5.5 ms | 165 [8] |

- **The sum above says 2.3 ms** for mcdog's 8 bytes (computed, with 2 bytes out and no waiting). The rest is USB, not the servos. A microcontroller that drives the bus from its own serial port has no USB in the way; we found nobody who has measured that with twelve of these servos.
- **More bytes, more damage.** With 15 bytes one servo of mcdog sent 1.4 % broken answers, with 8 bytes none [6].
- **The slowest round counts:** 511 ms on mcdog, until the loop got a real-time thread; then 6 to 13 ms [6].
- **Asked one at a time, the same kind of robot is blind.** On another dog [reading twelve servos took 240 ms](../papers/sim-to-real.md#latency-of-cheap-servos), 20 ms for each: its helper chip lets the computer ask only one at a time [9]. The servos are not to blame. Look at the board before you buy a kit for learning.

## In practice

- **Read together** (sync read), and write together.
- **Turn down the two delays.** A new Dynamixel XL430 waits 500 µs before it answers [4]; its setting `Return Delay Time` can go to 0. An FTDI adapter waits 16 ms until you set its latency timer to 1:
  [the skill for serial and CAN](../../skills/fw-serial-can/SKILL.md) shows how.
- **Use half of the bus.** On CAN, messages with a high number wait for all others, and an error sends a message again.
- **Split a large robot:** left arm and right arm on a bus each. CAN FD and EtherCAT are the next steps.
- **Measure it.** Time a thousand rounds and look at the slowest one, not the average.

**What the sum leaves out:** CAN FD, the time of your own program and of Linux, repeated messages, and bytes that a Dynamixel message gets when its data look like a header. It is the best that can happen; a real round is longer.

## Common mistakes

- **Baud taken for updates.** 1 Mbaud is 100,000 bytes a second, shared by all.
- **Temperature and voltage read in every round.** Once a second is enough.
- **A faster bus bought against a delay of USB.** It changes nothing.
- **RS485 adapters that are too slow.** Some stop at 115,200 baud: see [RS485](../components/communication/rs485.md).

## Sources

1. [ROBOTIS: Dynamixel protocol 2.0, with sample packets](https://github.com/ROBOTIS-GIT/emanual/blob/master/docs/en/dxl/protocol2.md), accessed 2026-12-25
2. [Feetech: Python library for its servos, the packets](https://github.com/ftservo/FTServo_Python/blob/main/scservo_sdk/protocol_packet_handler.py), accessed 2026-12-25
3. [Davis, Burns, Bril and Lukkien: CAN schedulability analysis, equations 1 to 3](http://profs.ic.uff.br/~julius/stre/CAN_Analysis.pdf), accessed 2026-12-25
4. [ROBOTIS: XL430-W250, return delay time](https://github.com/ROBOTIS-GIT/emanual/blob/master/docs/en/dxl/x/xl430-w250.md), accessed 2026-12-25
5. [feetech_ros2_driver: `read()` and `write()`](https://github.com/ros-physical-ai/feetech_ros2_driver/blob/main/src/feetech_ros2_driver.cpp), accessed 2026-12-27
6. [mcdog: sim-to-real, the PWM controller and its timing](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/sim2real.md), accessed 2026-12-30
7. [OpenRoboticDog-RL: servo data sheet, bus timing](https://github.com/jounw/OpenRoboticDog-RL/blob/675423972882234419d6efd05e1e7975901290e4/rl/sim/sysid/SERVO_DATASHEET.md), accessed 2026-12-30
8. [smalldog: fast servos](https://github.com/alarin/smalldog/blob/350e96cda6696a93522e073bab983266ed27a7aa/ideas/FAST_SERVOS.md), accessed 2026-12-30
9. [Parate and others: actuator latency on a low-cost robot dog, section on the platform](https://arxiv.org/html/2612.01882), accessed 2026-12-30
