---
type: concept
name: Tipping and braking
summary: The ramp, the braking and the curve at which a robot falls over, from the height of its centre of mass and the way to its wheels, and how much reserve your own braking leaves; with a calculator.
tags: [safety, kinematics]
keywords: [tipping, tip-over, rollover, stability, centre-of-mass, center-of-gravity, support-polygon, braking, deceleration, stopping-distance, ramp, slope, tilt, wheelbase, lift, calculator]
area: nav
calculator: tools/calc/tipping.py
prerequisites: []
related: [choose-a-base-and-its-motors, choose-a-lift, sim-mujoco, size-the-power-and-the-emergency-stop]
evidence: researched
last_verified: 2026-12-25
---

# Tipping and braking

A tall robot on a small base stands well until it brakes. Then its mass wants to go on, and it falls over its front wheels, onto whatever was the reason to brake.

## The idea

Look from the side, and draw a line straight down from the centre of mass. As long as it meets the floor between the wheels, the robot stands. A ramp moves that point towards the lower wheels. Braking does the same as a ramp.
So one proportion decides: **how far the mass is from the edge, divided by how high it is.** The mass itself does not matter.

## The math

| Symbol | Is | Unit |
|---|---|---|
| h | height of the centre of mass above the floor | m |
| d | level from the centre of mass to the line between the wheels over which it tips | m |
| α | slope down which it drives | ° |
| a, v | braking, speed | m/s², m/s |
| g | gravity, 9.80665 | m/s² |

```text
tips at slope                = atan(d / h)
tips at braking, level       = g · d / h
tips at braking, on a slope  = g · (d / h · cos α − sin α)
stopping way                 = v² / (2 · a)
tightest curve, level        = v² / (g · d / h)          with d to the side
grip that it needs           = a / (g · cos α) + tan α
```

For cars the same proportion, half the track divided by the height, is called the static stability factor. It is the sideways push, in g, at which a stiff car tips [1].

## Worked example

[Haller](../robots/haller.md)'s maker computed its base with the arms out: the centre of mass is 104 mm behind the drive axle, and it tips at 17.7°. So the mass is 326 mm high. The motors can brake with 2.18 m/s² (computed from his figures), and
the ramp has 5°:

```bash
python tools/calc/tipping.py --height 326 --edge 104 --speed 0.8 --braking 2.18 --slope 5
```

```text
height                326 mm
edge                  104 mm
speed                 0.8 m/s
braking               2.18 m/s²
slope                 5 °

tips at slope         17.7 °
tips at braking       3.13 m/s²
tips on the slope at  2.26 m/s²
margin                1.04 ×
stopping way          0.147 m
tightest curve        0.205 m
grip                  0.311
```

**A margin of 1.04 is none.** The maker says himself that almost nothing is left. With the arms stowed (275 mm high, 167 mm to the edge) the same braking has a margin of 2.3.

## In practice

- **Which wheels brake?** If the braking wheels are the front ones, the robot tips at `g · d / h`. If they stand behind and casters in front, braking takes the load off them, so they slide first, from `g · µ · d / (L + µ · h)` with L between
  the axles and d from the centre of mass to the casters (computed, and the same in a MuJoCo run of 2026-12-28). Such a robot stops later, and falls forward only when something holds the casters. Starting, or braking in reverse, lifts the casters instead: `g · d / h` to the drive axle.
- **Do the sum for the worst pose:** arm out over the front, load in the hand, lift up. And for each side: front, back, left, right.
- **Find the height of the mass.** Add up the parts from the CAD. Or tilt the robot carefully, held by two people, until it balances: h = d / tan(angle).
- **A caster counts where its wheel touches,** and that point moves when it swings round. Three wheels make a triangle: the edge runs slantwise and is nearer than it looks.
- **Make the software brake gently,** and slower still with the lift up. [MABEL](../robots/mabel.md) allows less speed the higher its lift is.
- **An emergency stop does not ask the software.** Find out how hard your motors stop when the power goes, and use that number.
- **Test it** with weights in place of the arms, a rope to catch it, and nobody in front. [The skill for MuJoCo](../../skills/sim-mujoco/SKILL.md) tries it in simulation first.

**What the sum leaves out:** soft tyres and floors, a body or arm that swings, a wheel that hits a sill, a push by a person, and the robot's turning. All of them tip it earlier. Plan with a margin of two or more, and treat the
result as an upper limit, never as a promise.

**A sliding robot does not tip.** If the floor grips less than the last line says, the wheels slip first, and the way to a stop gets longer. Do not count on it: rubber on a clean floor grips well.

## Common mistakes

- **The outside of the body taken for the edge.** It tips over the wheels.
- **Weight added on top "to make it stable".** Low down it helps, high up it harms.
- **Only the ramp up checked.** Going down and braking is worse for a robot with its mass in front.
- **The stopping way without the time to react.** At 0.8 m/s, half a second of [delay](delay-from-policy-to-motor.md) adds 40 cm.

## Sources

1. [Grzebieta and others, University of New South Wales: static stability of quad bikes, section 3.3](https://www.unsw.edu.au/content/dam/pdfs/science/aviation/research-reports/2022-02-research/2022-02-Quad_Project_Final_Report1_Static_Stabilty_Test_Results_Jan-2015.pdf), accessed 2026-12-25
