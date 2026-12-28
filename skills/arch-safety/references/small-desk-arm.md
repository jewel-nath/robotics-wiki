# A small servo arm on a desk

Part of [arch-safety](../SKILL.md). For arms of the size of an [SO-101](../../../wiki/robots/so-101.md): half a metre, under a kilogram, bus servos at 12 V. They break no bones, and are treated like toys for that reason. What is
left is eyes, fingers, heat and a falling arm. **No risk assessment, and nothing here is certified:** the facts for one. Figures are computed unless a source stands beside them (2026-12-27).

## What it can do to a person

| Hazard | How much | Against it |
|---|---|---|
| **Eye:** the hand or a pen in it moves towards a face | tip up to 1.9 m/s with 45 rpm servos, 3.2 m/s with 75 rpm ones (no-load speed × 0.41 m). There is no safe contact for an eye; the limits for shared work spaces (ISO/TS 15066, now part of ISO 10218-2:2025) allow no moving hit on the head at all | glasses when the arm holds something pointed; face outside its reach; a speed limit |
| **Finger between two links,** 5 cm from the elbow's axis | 59 N (30 kg·cm servo at stall), 98 N (50 kg·cm) | torque limit; gaps wider than 25 mm or closed; round edges |
| Finger in the jaw, near its axis | about 74 N at half torque, 2 cm from the axis | torque limit on the gripper, soft pads |
| **The arm falls** when power or program ends | about 1.3 J and what it holds | rest pose, damped stop, soft mat. A spring at the shoulder holds up the upper arm only: the forearm still falls, and [a strong one may lift the limp arm](../../../wiki/concepts/size-an-arm-joint.md#let-a-spring-carry-the-arm) |
| Hot servo | the case may reach 60 to 70 °C before the servo stops itself | a cut-off at 59 °C by the program; do not touch after hard work |
| Mains supply | as every supply | a closed one with the marks of your country |

**For comparison:** when a blunt probe slowly squeezed volunteers, pain began at about 130 to 170 N on the forefinger and 140 to 160 N on the back of the hand; on a small edge at 80 to 180 N on each square centimetre (its ten people; an older study it shows has 190 to 300)
([Fraunhofer IFF, 2019](https://www.nist.gov/document/head-toe-biomechanical-thresholds-protect-robot-operators-against-injuries), preliminary, adults). So a blunt pinch by such an arm hurts little, and **the same force on a sharp printed edge of 2 mm²
hurts a lot.** Round every edge. **Pain is no safe limit:** the same slides warn that an injury can begin below it. Children's hands were not in the study.

## What the arm does to itself

Burned servos after a stall, stripped gears, broken jaws, a camera knocked off. The same limits protect both.

## Layers, from the one that always works

| Layer | On an STS servo | Works when the program hangs? |
|---|---|---|
| 1. **Button that cuts the 12 V,** normally closed, with a [relay](../../../wiki/components/power/emergency-stop.md) | everything goes limp | yes |
| 2. Limits stored in the servo | range (registers 9, 11), torque (16), overload (34 to 36), current (28), heat (13), all kept without power | yes |
| 3. **Damped stop:** register 40 = 2 | the servo brakes without holding: the arm sinks. Waveshare documents it in one line; try it on one servo first | only if it was sent before |
| 4. Limits in the program | goals inside the range, a largest step, a speed limit, current and heat watched | no |
| 5. The person | hold-to-run: the arm moves only while a key is pressed | |

- **What servos do when messages stop: they hold the last goal** and go on pushing. There is no time limit in them. Only layers 1 and 2 help then.
- **Which stop?** Pinched finger: cut the power, the fall is the smaller harm. Program gone wild in free air: damped, then cut. So a button (cut) and a key (damped) are two things; name them so.
- **LeRobot's stock SO follower** has the largest step off by default, does not clamp goals in degrees itself and watches neither current nor heat (its main branch, December 2026). Several open changes add parts of it.
- **A speed for people nearby:** 0.25 m/s at the hand is about 400 counts/s at an outstretched shoulder; its blow has a hundredth of a joule. It is the speed that industrial robots keep while they are taught by hand (general).

## Checks

1. Press the button while the arm swings with a load: limp in under half a second, no motion when it is let out again.
2. Pull the USB plug while it moves: it holds. Is that what you want?
3. Kill the program with the arm stretched out: the same question.
4. Hold a pencil in the elbow and in the jaw at the torque limit. It stays whole.
5. Command a goal beyond a stop: the arm stays inside, no servo passes 60 °C in ten minutes.

## Standards as guidance

- [ISO 12100](standards.md) for the way to think: find the hazards, make them small by design, then guard, then warn.
- ISO 10218:2025 for shared work spaces, with its limits by part of the body. It is for industry; its order of measures fits a desk too.
- **Selling one?** [What a robot must meet](../../../wiki/guides/what-a-robot-must-meet-before-it-is-sold.md): in the EU a machine, or a toy when it is made for children to play with.
