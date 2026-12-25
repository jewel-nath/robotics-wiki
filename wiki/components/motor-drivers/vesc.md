---
type: part
name: VESC (VESC 6 MkVI and boards of others)
summary: An open brushless controller from electric skateboards that drives a model car's or a wheel's motor with up to 80 A, set up with a free program and read by ROS 2 over USB; what to set before the first drive, and what a clone may lack.
tags: [can-bus, ros2]
keywords: [vesc, vesc-6, vesc-tool, vedder, trampa, flipsky, makerbase, foc, bldc, sensorless, esc, motor-controller, electric-skateboard, hub-motor, f1tenth, roboracer, ackermann]
kind: bldc-driver
alternatives: [odrive, mjbots-moteus, zltech-zlac8015d]
evidence: researched
last_verified: 2026-12-25
---

# VESC (VESC 6 MkVI and boards of others)

A controller for one strong brushless motor that runs at speed: a model car, a cart, a skateboard. It drives a motor without any encoder too. Benjamin Vedder writes its program, which is open under GPL-3.0; 7.00 is of
2026-05-15 [1]. Many firms build boards for it.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Supply (V) | Channels | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| VESC 6 MkVI | 11.1-60 | 1 | 80 | 120 | 225 | 75 × 70 × 18 | CAN, USB, UART, SPI, I2C, PPM, analog | [$249.75](https://trampaboards.com/vesc-6-mkvi--12s-c-1630.html), 2026-12-25 | [2026-12-25](https://trampaboards.com/vesc-6-mkvi--12s-c-1630.html) | The dollars are the maker's own conversion of its £185. For 3 to 12 lithium cells; the currents depend on cooling. Its advertisement says 150 A at most, its data sheet 120 A |
<!-- models:end -->

## When to use it

- **For a driving robot that is fast or heavy:** [F1TENTH](../../robots/f1tenth.md) drives a race car with it, and takes its wheel speed for the odometry.
- **Not for a joint.** A [moteus](mjbots-moteus.md) or an [ODrive](odrive.md) is made for holding.
- **Not for slow turning without a sensor:** most motors stutter there. Take one with Hall sensors, or add an encoder. Only for motors that it calls salient does the maker promise full force from a standstill without one [4].

## Using it

- **Set up over USB** with the free VESC Tool: it measures the motor. Then set the current of motor and battery and the lowest voltage of your cells, before the first drive.
- **ROS 2:** the [driver of F1TENTH](https://github.com/f1tenth/vesc) speaks to it over USB. Other computers use CAN with 29-bit addresses [2].
- **Several on one robot** share a CAN bus, and one USB cable reaches them all [2].

## Traps

- **When the computer falls silent, the robot rolls on.** The motor is let go after a pause, but not braked: the brake current is 0 until you set it. The document says 0.5 seconds [2], the program itself has 1 second [3]. Set both in VESC Tool, and try it with the wheels in the air.
- **60 V is the end, and braking adds to it.** The maker allows 12 cells and warns against 13 [4]; the program for this board takes at most 57 V [3].
- **80 A needs air.** The maker says that the figure depends on temperature and airflow. Its advertisement speaks of 150 A at most, its data sheet of 120 A [4], and so does the program [3].
- **"VESC" on a cheap board says only which program it runs.** VESC is a trade mark, and Trampa warns of clones [4]. Ask which hardware version it is, or VESC Tool cannot give it the right program, and measure its temperature under load.

## Alternatives

- [ODrive](odrive.md): for turning slowly and exactly, with an encoder.
- [ZLTECH ZLAC8015D](zltech-zlac8015d.md): two wheels from one box.
- A [hub motor with its driver inside](../motors/waveshare-ddsm115.md) for small robots.

## Sources

1. [VESC firmware: README and CHANGELOG](https://github.com/vedderb/bldc), accessed 2026-12-25
2. [VESC firmware: CAN](https://github.com/vedderb/bldc/blob/master/documentation/comm_can.md), accessed 2026-12-25
3. [VESC firmware at 87253a9](https://github.com/vedderb/bldc/tree/87253a9): `applications/appconf_default.h` and `hwconf/trampa/vesc6/hw_60_core.h`, accessed 2026-12-25; read, not compiled
4. [Trampa: VESC 6 MkVI](https://trampaboards.com/vesc-6-mkvi--12s-c-1630.html), accessed 2026-12-25
