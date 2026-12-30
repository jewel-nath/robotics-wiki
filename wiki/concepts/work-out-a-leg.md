---
type: concept
name: Work out a leg
summary: The torque that the knee of a walking robot must hold standing, in a trot and in a crouch, and how fast and how sharply its joints must turn at a walking speed, from the robot's mass and the length of its links; with a calculator.
tags: [kinematics]
keywords: [leg, knee, hip, quadruped, robot-dog, walking, trot, crouch, torque, joint-speed, acceleration, servo-sizing, motor-sizing, rotor-inertia, half-sine, calculator]
area: control
calculator: tools/calc/leg.py
prerequisites: [size-an-arm-joint]
related: [choose-the-joints-of-a-small-walking-robot, gears-and-quasi-direct-drive, motor-heat, feetech-sts3215, mcdog]
evidence: researched
last_verified: 2026-12-30
---

# Work out a leg

A leg that stands works all the time, and mostly in the knee. A leg that walks must also fold and stretch in a few hundredths of a second. Small servos are strong enough for the first and often too slow for the second.

## The idea

**Standing.** When the foot is under the hip, the ground pushes straight up through both. The hip has nothing to hold. The knee sticks out sideways from that line, and the force turns it with the distance between the two as its lever. A straight leg has a short lever, a crouched one a long lever.

**Trotting.** Two legs carry the robot in place of four, so the force doubles. It also does not come all at once: it rises when the foot lands and falls when it leaves. Taken as half a wave, its highest point is π/2 times its middle value.

**Stepping.** In the air the hip brings the leg forward, and the knee folds to lift the foot and stretches again. The knee has only half of that time for each way. So it is the knee that must be quick.

## The math

| Symbol | Is | Unit |
|---|---|---|
| m | mass of the whole robot | kg |
| a, b | thigh and shank, from axis to axis and to the ground | m |
| h, l | height of the hip over the ground, and how high the foot lifts | m |
| v, f | walking speed, and steps of each foot in a second | m/s, 1/s |
| g | gravity, 9.80665 | m/s² |

```text
lever (m)               = 2 · area of the triangle a, b, h / h      for two equal links: √(a² − (h/2)²)
knee, standing (N·m)    = m · g / 4 · lever
knee, trot (N·m)        = m · g / 2 · lever
knee, peak (N·m)        = knee, trot · π / 2
bend of the knee (rad)  = acos((h² − a² − b²) / (2 · a · b))
time in the air (s)     = 0.5 / f
fold (rad)              = bend at h − l, less bend at h
knee speed (rad/s)      = π · fold / time in the air
knee acceleration       = 2 · π² · fold / time in the air²
hip speed (rad/s)       = π · 2 · atan(v · time / (2 · h)) / (2 · time in the air)
```

Force times lever is the same statics as for [an arm](size-an-arm-joint.md). For the motion in the air each joint goes there and back like a wave, which is the gentlest way to do it.

## Worked example

[mcdog](../robots/mcdog.md): 1.55 kg, thigh 100 mm, shank 94 mm to the middle of its round foot, and the hip 148 mm above that [1]. It takes about 1.9 steps a second and lifts its feet by 20 to 32 mm [2]. At 0.2 m/s:

```bash
python tools/calc/leg.py --mass 1.55 --thigh 100 --shank 94 --hip-height 148 --speed 0.2 --stride-rate 1.9 --foot-lift 25
```

```text
mass               1.55 kg
thigh              100 mm
shank              94 mm
hip height         148 mm
speed              0.2 m/s
stride rate        1.9 1/s
foot lift          25 mm
crouch             70 %  (assumed)

knee standing      0.238 N·m
knee trot          0.476 N·m
knee peak          0.748 N·m
knee crouch        0.311 N·m
knee speed         4.33 rad/s
hip speed          2.10 rad/s
fastest joint      41.3 rpm
knee acceleration  103 rad/s²
```

**Strong enough, and only just quick enough.** Its [servo](../components/motors/feetech-sts3215.md) holds 0.98 N·m all day and 2.9 for a moment. But it turns 45 rpm with nothing to move, and the knee wants 41. And the knee wants 103 rad/s², while the servo as delivered gives its own goal 7.7: that is why the robot needs
[another way to drive it](../components/motors/feetech-sts3215.md#in-a-walking-robot).

**Is the sum right?** mcdog's maker computed the four knees with a full model of the robot and compared it with MuJoCo: 0.19 to 0.23 N·m standing [1]. Ours says 0.24, because his feet push inwards a little, which spares the knees.

**By hand,** for a robot of 1 kg with two links of 80 mm and the hip at 136 mm: the lever is √(80² − 68²) = 42 mm, a quarter of the weight 2.45 N, together 0.103 N·m standing. In a trot 0.207, at the peak 0.325.

## In practice

- **Compare the standing torque with the rated torque,** and the peak with what the motor still gives at that speed: torque falls to nothing at the no-load speed. Ask for half as much again; this reserve is our rule, not a measurement.
- **A tall stance is cheap.** With the hip at 85 % of the full leg the knee holds two thirds of what it holds at 60 % (computed).
- **Long legs step more slowly and load the knee more.** They suit a strong, slow servo. Short legs suit a weak, quick one.
- **The rotor is the hidden load.** Behind high gears it feels heavier than the leg: on mcdog 6 to 8 times as heavy as the leg about its hip joints, and 73 times as heavy as the shank about the knee (computed by its maker [1]). The torque for it is its inertia times the acceleration: 0.0165 kg·m² x 103 rad/s² = 1.7 N·m for
  one STS3215 (computed, with [measured inertia](../components/motors/feetech-sts3215.md#in-a-walking-robot)). That is more than the load. [Why the ratio counts squared](gears-and-quasi-direct-drive.md).
- **A joint that is a little too slow only lags.** mcdog's legs reach 75 to 86 % of the way that they are told, and it walks [3]. But the simulation must know it.
- **The weakest numbers are the steps a second and the lift of the foot.** Film the robot from the side and count.
- **What the sum leaves out:** gear friction, which helps to stand and costs when moving; the joint for sideways steps; feet that are not under the hip; pushes; and landings from a hop, which can ask for two to three times as much (our guess).

## Common mistakes

- **Only the torque compared.** The strongest servo for the money is often the slowest.
- **The mass of the dream robot.** Put in battery, computer, screws and cables. One small dog weighed 960 g where its CAD said 913 [4].
- **No-load speed taken for usable speed.** Under load a motor is slower.
- **A crouch forgotten.** Getting up from a deep crouch asks more of the knee than standing, on every try.

## Sources

1. [mcdog: kinematics and dynamics, with the comparison to MuJoCo](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/kinematics-dynamics.md), accessed 2026-12-30
2. [mcdog: history of its walking policies](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/policy-history.md), accessed 2026-12-30
3. [mcdog: sim-to-real, three controllers measured](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/sim2real.md), accessed 2026-12-30
4. [Micro Dog: specifications, 912.6 g by CAD and 960 g weighed](https://github.com/moieboy9999/Micro_Dog/blob/main/docs/specs.md), accessed 2026-12-30
