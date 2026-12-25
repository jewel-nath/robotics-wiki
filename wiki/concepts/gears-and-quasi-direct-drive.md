---
type: concept
name: Gears and quasi-direct drive
summary: What a gear ratio does to torque and speed, and why the rotor feels heavier by the square of the ratio, which decides whether an arm or leg yields to a push or breaks its teeth; with a calculator.
tags: [torque-control, kinematics]
keywords: [gear, gearbox, ratio, reduction, reflected-inertia, rotor-inertia, armature, backdrivable, backdrive, qdd, planetary, efficiency, inertia-matching, calculator]
area: control
calculator: tools/calc/gears.py
prerequisites: []
related: [choose-a-joint-motor, bearing-belt-gearbox, damiao-dm-j, mechanics]
evidence: researched
last_verified: 2026-12-25
---

# Gears and quasi-direct drive

Small motors are quick and weak. A gearbox trades the speed for strength. The price is hidden: the joint becomes stiff to push from outside.

## The idea

With a ratio of 10 the joint turns ten times slower and nearly ten times stronger. Push the joint by hand, and you must spin the rotor ten times faster than your hand
moves, through the same lever of ten. So the rotor feels **100 times** as heavy, not ten.

- **High ratio** (100 to 350): cheap, strong, holds well. A knock goes into the teeth, and the motor current says little about the force at the hand.
- **Quasi-direct drive** (about 6 to 10): a wide, flat, strong motor with a low ratio. It yields to a push and feels a touch. It costs more, and heats while it holds.

## The math

| Symbol | Is | Unit |
|---|---|---|
| T, n | torque and speed of the motor | N·m, rpm |
| N | gear ratio | |
| η | efficiency of the gearbox | 1 (90 % is 0.9) |
| J, L | inertia of the rotor, and of what the joint turns | kg·m² |

```text
torque at the joint     = T · N · η
speed at the joint      = n / N
inertia that is felt    = N² · J
quickest ratio          = √(L / J)
```

All but the last line stand in *Modern Robotics*, section 8.9 [1]; the last one is an exercise there. The inertia of a small weight is mass times distance².

## Worked example

A maxon RE 26 of 18 W gives 27.7 mN·m at 9,100 rpm, and its rotor has 11.2 g·cm² [2]. It turns a forearm of 0.02 kg·m², about 0.5 kg at 20 cm, through
100:1. For the gearbox we assume 75 %:

```bash
python tools/calc/gears.py --motor-torque 0.0277 --motor-speed 9100 --ratio 100 --efficiency 75 --rotor-inertia 11.2 --load-inertia 0.02
```

```text
motor torque    0.0277 N·m
motor speed     9100 rpm
ratio           100 : 1
efficiency      75 %
rotor inertia   11.2 g·cm²
load inertia    0.02 kg·m²

torque          2.08 N·m
speed           91.0 rpm
felt inertia    0.0112 kg·m²
rotor share     35.9 %
quickest ratio  134 : 1
```

**The small rotor makes a third of all the inertia.** Now a motor made for the job: the CubeMars AK70-10 has 10:1, 8.3 N·m at the joint and 753 g·cm²
[3]. If that is the rotor alone, it feels like 100 × 0.0000753 = 0.0075 kg·m² (computed): four times the torque with less to push along.

## In practice

- **Pick the ratio by torque first,** then look at the speed, then at the felt inertia.
- **The robot meets people or hard ground?** Keep the rotor's share low. [Choose a joint motor](../guides/choose-a-joint-motor.md) sets the low and high ratios side by side.
- **In a simulator** the felt inertia is a number of the joint, `armature` in [MuJoCo](../software/simulation/mujoco.md): N² · J. Left out, a policy trains on a joint that is far too light.
- **The weakest number is the efficiency.** Take the one of the data sheet at your torque; it falls at low load and in the cold.
- **What the sum leaves out:** friction that must be overcome before anything moves, play between the teeth, the inertia of the gears, and what the teeth bear. Compare the
  torque with the gearbox's own limit.

## Common mistakes

- **The ratio turned round.** 60 teeth driven by 20 make 3:1, slower and stronger.
- **Two stages added.** They multiply: 5:1 and 4:1 make 20:1, and 90 % twice makes 81 %.
- **A motor figure that is behind the gears already.** Joint motors are sold with the torque at the joint; do not multiply again.
- **"Can be pushed back" taken for "holds nothing".** And the other way: a high ratio does not replace a brake.

## Sources

1. [Lynch and Park: Modern Robotics, preprint of 2017, section 8.9 and its exercises](https://hades.mech.northwestern.edu/images/7/7f/MR.pdf), accessed 2026-12-25
2. [maxon: data sheet of the RE 26, the 24 V version, at Stanford](http://bdml.stanford.edu/twiki/pub/HSR/ArmRebuild/MaxonRE26Datasheet.pdf), accessed 2026-12-25
3. [CubeMars: AK70-10](https://www.cubemars.com/product/ak70-10-kv100-robotic-actuator.html), accessed 2026-12-25
