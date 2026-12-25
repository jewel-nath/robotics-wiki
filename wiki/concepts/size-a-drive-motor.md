---
type: concept
name: Size a drive motor
summary: How much torque, speed and power the wheels of a robot need, from its mass, its wheels, the steepest ramp and how fast it starts; with a calculator.
tags: [kinematics]
keywords: [torque, wheel, hub-motor, gear-motor, motor-sizing, slope, ramp, carpet, rolling-resistance, rpm, power, mobile-base, calculator]
area: control
calculator: tools/calc/drive_motor.py
prerequisites: []
related: [motor-heat, tipping-and-braking, choose-a-base-and-its-motors, waveshare-ddsm115, dc-gear-motor]
evidence: researched
last_verified: 2026-12-25
---

# Size a drive motor

A wheel pushes the robot with its torque. Too little, and the robot stands still on the ramp or its motor gets hot. This page gives the
torque, speed and power that each driven wheel needs, before you buy.

## The idea

Three things hold a robot back:

- **Rolling:** soft tyres and carpet take a share of the weight at any speed.
- **The ramp:** a part of the weight pulls downhill.
- **Starting:** mass wants to stay where it is.

The first two last as long as the robot drives, so the motor must give that torque **all day**. The third comes on top for a second or two,
so for the sum the motor's short-time torque counts.

## The math

| Symbol | Is | Unit |
|---|---|---|
| m | mass of the robot with battery and load | kg |
| g | gravity, 9.80665 | m/s² |
| α | angle of the ramp | ° |
| c | rolling resistance, as a share of the weight | 1 (3 % is 0.03) |
| a | acceleration | m/s² |
| r | radius of the driven wheel | m |
| n | number of driven wheels | |
| v | speed | m/s |

```text
steady push F1 (N)            = m · g · sin α + m · g · cos α · c
starting push F2 (N)          = F1 + m · a
torque for each wheel (N·m)   = F1 · r / n, and F2 · r / n
wheel speed (rpm)             = v / (2 · π · r) · 60
power for each wheel (W)      = F2 · v / n
```

A bigger wheel needs more torque for the same push, and turns more slowly for the same speed.

## Worked example

A robot of 12 kg shall drive at 0.5 m/s on thick carpet, on two [DDSM115](../components/motors/waveshare-ddsm115.md) wheels of 101 mm. The
calculator takes a wheelchair ramp of 1:12 and a start of 0.5 m/s² when nobody says otherwise:

```bash
python tools/calc/drive_motor.py --mass 12 --wheel-diameter 101 --speed 0.5 --rolling-resistance 18
```

```text
mass                12 kg
wheel diameter      101 mm
speed               0.5 m/s
driven wheels       2  (assumed)
slope               4.76 °  (assumed)
acceleration        0.5 m/s²  (assumed)
rolling resistance  18 %

push                36.9 N
steady torque       0.780 N·m
start torque        0.931 N·m
wheel speed         94.5 rpm
power               9.22 W
```

**It fits.** The maker rates the wheel at 0.96 N·m and 115 rpm [1]. The robot needs 0.78 N·m of it all the time, and 0.93 N·m to start.
The steady torque reaches the rated one at about 15 kg, so leave some of that room for what you add later.

## In practice

- **Compare the steady torque with the rated one, never with the stall torque.** A motor held at its stall torque burns:
  [motor heat](motor-heat.md).
- **The rolling resistance is the weakest number here.** 3 % for hard floors and 18 % for thick carpet are planning figures on the safe side,
  from our [guide on bases](../guides/choose-a-base-and-its-motors.md), and nobody measured them for your robot. Measure yours: pull the
  robot with a luggage scale at a steady speed, and divide the kilograms shown by its mass.
- **[A gearbox](gears-and-quasi-direct-drive.md)** turns slower and stronger: torque times the ratio and its efficiency, speed divided by the ratio.
- **Then choose the motor:** the guide on [bases and their motors](../guides/choose-a-base-and-its-motors.md) has nine pairs of wheels with what they carry.

## Common mistakes

- **The radius is half the diameter.** With the diameter in its place the motor seems to need twice the torque.
- **The load forgotten:** battery, arm and what the robot carries count.
- **Torque that the floor does not take:** light on its driven wheels, a robot spins them. Put the weight over the wheels with motors.
- **A torque in kg·cm:** 1 kg·cm is 0.098 N·m.

## Sources

1. [Waveshare DDSM115](https://www.waveshare.com/ddsm115.htm), rated torque and speed, accessed 2026-12-23
