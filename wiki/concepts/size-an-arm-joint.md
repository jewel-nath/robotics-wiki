---
type: concept
name: Size the joint of an arm
summary: The torque that a shoulder, elbow or wrist must hold with the arm stretched out, in N·m and kg·cm, how much of the motor's all-day torque that is, and the heaviest load that leaves a reserve; with a calculator.
tags: [kinematics, so-101]
keywords: [torque, arm, joint, shoulder, elbow, payload, reach, holding-torque, stall-torque, rated-torque, kg-cm, servo, motor-sizing, calculator]
area: manip
calculator: tools/calc/arm_joint.py
prerequisites: []
related: [choose-a-joint-motor, choose-a-low-cost-arm, motor-heat, feetech-sts3215, so-101]
evidence: researched
last_verified: 2026-12-25
---

# Size the joint of an arm

An arm works hardest when it does nothing: stretched out level and holding still. A joint that is too weak sags, gets hot, and lets the arm fall.

## The idea

A weight pulls on a joint with its force times its distance, measured level. Twice as far out is twice as hard. The arm itself counts like a load that sits in
its centre of mass, and in a small arm it is often the larger part. Starting upwards takes a little more, for a moment.

## The math

| Symbol | Is | Unit |
|---|---|---|
| m, M | mass of the load, and of everything of the arm beyond the joint | kg |
| r | from the joint to the load, level | m |
| c | from the joint to the arm's centre of mass, level | m |
| g | gravity, 9.80665 | m/s² |
| ω' | how fast the joint starts | rad/s² |

```text
holding torque (N·m)  = m · g · r + M · g · c
in kg·cm              = N·m / 0.0980665
inertia (kg·m²)       = m · r² + 4/3 · M · c²
moving torque (N·m)   = holding torque + inertia · ω'
```

This is force times lever, one row of the statics of an open chain [1]. The 4/3 takes the arm for an even rod.

## Worked example

The shoulder of an [SO-101](../robots/so-101.md) with a [12 V STS3215](../components/motors/feetech-sts3215.md): the servo holds 0.98 N·m all day. Its robot file puts
385 g beyond the shoulder, with the middle at 56 % of the 410 mm to the fingertips (added up from [2]). It shall carry 100 g:

```bash
python tools/calc/arm_joint.py --load 0.1 --reach 410 --arm-mass 0.385 --arm-middle 56 --rated-torque 0.98
```

```text
load                  0.1 kg
reach                 410 mm
arm mass              0.385 kg
rated torque          0.98 N·m
arm middle            56 %
acceleration          180 °/s²  (assumed)

holding torque        1.27 N·m
holding torque kg cm  12.9 kg·cm
moving torque         1.41 N·m
share of rated        129 %
heaviest load         0.00 kg
```

**More than the servo bears all day.** The bare arm alone takes 88 %. It still lifts 100 g, since stall torque is three times as high, but only for a while:
[motor heat](motor-heat.md) says how long. Do not park it stretched out.

## In practice

- **Compare the holding torque with the rated torque,** and plan with two thirds of it at most. No rated figure? Take a third of stall, as in
  [Choose a joint motor](../guides/choose-a-joint-motor.md).
- **Compare the moving torque with the peak torque.**
- **From the hand inwards.** Do the sum for the wrist, then the elbow, then the shoulder: each motor is a load for the next one.
- **The weakest number is the arm's mass.** Take the arm off, weigh it, and balance it on a finger to find its middle.
- **What the sum leaves out:** friction, stiff cables, a knock, and a hand that pushes. A hand that presses 10 N down at 0.4 m adds 4 N·m.
- **When the power goes, the arm falls,** whatever the reserve. Plan [a rest pose, a brake or a spring](../guides/choose-a-joint-motor.md#when-the-power-goes).

## Common mistakes

- **Stall torque taken for rated torque.** Shops print the stall torque in large letters.
- **The gripper forgotten.** It sits at the far end, where it counts most.
- **A payload without a reach.** "Lifts 500 g" says nothing before you know at what distance.
- **kg·cm read as N·m.** 10 kg·cm are 0.98 N·m, about a tenth.

## Sources

1. [Lynch and Park: Modern Robotics, preprint of 2017, chapter 5 on statics](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf), accessed 2026-12-25
2. [SO-101 robot description, masses and joint positions](https://github.com/TheRobotStudio/SO-ARM100/blob/main/Simulation/SO101/so101_new_calib.urdf), accessed 2026-12-25
