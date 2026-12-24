---
type: robot
name: Auxivo EduExo Pro
summary: Auxivo's teaching kit for an arm exoskeleton, with a spring at the shoulder, a motor at the elbow, muscle and force sensors, an Arduino and a handbook of over 180 pages; the easiest real start with exoskeletons, but its design is closed.
tags: [arduino, beginner-friendly]
keywords: [exoskeleton, wearable, arm, elbow, shoulder, auxivo, eduexo, eduexo-lite, arduino-nano-33-iot, emg, electromyography, haptics, education, kit]
types: [exoskeleton]
tier: B
drive: []
openness: closed-reference
maker: Auxivo
year:
license: {hardware: , software: , docs: }
links: {repo: , docs: , cad: , paper: , site: "https://www.auxivo.com/eduexo-pro", shop: "https://www.auxivo.com/eduexo-pro"}
specs: {arms: , dof: 3, payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "one elbow motor, about 5 Nm; a spring with adjustable tension lifts at the shoulder", mcu: "Arduino Nano 33 IoT", compute: , sensors: ["force sensor in the forearm cuff", "angle sensor at the elbow", "IMU on the Arduino", "electromyography (muscle) sensor"], sim_models: [], ros2: }
cost: {type: , usd: , as_of: , source: }
build: {difficulty: 2, hours: 4, print_hours: }
maturity: {last_commit: , stars: , active: }
use_cases: [education, research]
evidence: vendor-claim
last_verified: 2026-12-25
---

# Auxivo EduExo Pro

A box with all parts of an exoskeleton for one arm, and a handbook that explains anatomy, mechanics, electronics, control and tests on people
step by step [1]. The Swiss maker Auxivo sells it to universities. You learn here what [OpenExo](openexo.md) takes for granted.

## Specs

All figures are the maker's claims [1].

| Item | Value |
|---|---|
| Joints | Shoulder with two directions, no motor; elbow with one, driven: `dof: 3` counts them all |
| Elbow motor | About 5 Nm |
| Shoulder | A spring holds the arm against its weight; its tension is adjustable |
| Sensors | Force in the cuff, angle at the elbow, motion, muscle signals with 50 electrodes |
| Controller | Arduino Nano 33 IoT on a board made for it |
| Assembly | 3 to 4 hours the first time, with experience in soldering |
| Handbook | Over 180 pages, ten chapters |

## How it works

The spring carries the arm and the motor bends the elbow. The force sensor in the cuff feels whether the person pushes against the machine, so a
simple controller can give way or help. The muscle sensor goes one step further: the motor helps as soon as the muscle tenses. One chapter turns it round
and uses the arm as a game controller that pushes back [1].

## What it is used for

Courses in engineering, health science and medicine, and first experiments [1].

## Cost and BOM

**1,790 Swiss francs** in the maker's shop on 2026-12-25 [1]. No price in US dollars was found on a page that opened, so the frontmatter has none.
The smaller **EduExo Lite**, an exoskeleton for the elbow alone, costs 340 francs [2].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| Sample of the handbook: first chapter and parts of others | PDF | Product page [1] | None stated |
| Hardware and code | Not found as a download | | |

## Safety

- It is for lessons, not a medical device and no help for daily life. The kit teaches on healthy people.
- A motor moves a person's elbow: before anybody puts it on, check in the program and with a mechanical stop that it cannot stretch the arm too far.
  Begin with low torque, and keep the off switch in the free hand. This is our own advice.

## Strengths and limits

- **Strengths:** everything in one box [1]; explains the why and not only the how; an exoskeleton in an afternoon.
- **Limits:** closed design; one arm; the price; 5 Nm is for learning, not for lifting.

## Related robots

- [OpenExo](openexo.md): open files, legs and arms, real torque, and far more work.
- [AirExo-2](airexo-2.md): worn-arm hardware for teaching robots.

## Sources

1. [Auxivo: EduExo Pro](https://www.auxivo.com/eduexo-pro), accessed 2026-12-25
2. [Auxivo: EduExo Lite](https://www.auxivo.com/eduexo-lite), accessed 2026-12-25
