---
name: manip-measure-an-arm
description: Measure a small robot arm with cheap tools - repeatability, lost motion (backlash), accuracy, sag, bending, payload at a stated reach,
  servo heat, delay, success rate with its interval - in an order where each test takes one cause apart, with a script that turns the
  readings into numbers others can compare; for SO-101-class servo arms, also before and after a change, or for a paper.
license: Apache-2.0
metadata:
  sources: []
  evidence: researched
  last_verified: 2026-12-27
---

# Measure an arm

Lets an agent plan and evaluate the test of a small arm, so that "it is accurate" becomes four numbers with their conditions. The person moves the gauge; the agent writes the
motions, the table and the report. The script was run on its own test (2026-12-27); the tests themselves were not carried out here.

## When to use

- A new arm, or the same arm before and after a change: a servo, a gain, a spring, a print.
- A claim to check: "0.1 mm", "500 g".
- A policy's success rate that two people shall compare.

Elsewhere: the camera's place and the joint zeros in [hand-eye calibration](../manip-grasping/references/hand-eye.md); why the hand hangs low in
[why a servo arm sags](../../wiki/concepts/why-a-servo-arm-sags.md); a single servo's model in [system identification](../sim-to-real/references/system-identification.md).

## Quick start

```bash
python skills/manip-measure-an-arm/scripts/arm-numbers.py --self-test
python skills/manip-measure-an-arm/scripts/arm-numbers.py readings.csv   # columns: test,x or test,x,y,z in mm
python skills/manip-measure-an-arm/scripts/arm-numbers.py --tries 17 20
```

## Workflow

**Before anything:** clamp the arm to a heavy table; warm it up with ten minutes of motion; write down the supply's voltage at the last servo, the servo's P, I and D, the load, the room's temperature, the day. Without these a number cannot be repeated.

| # | Test | Tool | How | It shows |
|---|---|---|---|---|
| 1 | **Repeatability from one side** | dial gauge, 0.01 mm, on a magnetic foot; a steel ball or flat screwed to the hand | 30 visits (15 at least) to one place, always from the same side, from 5 cm away; read when it stands still | scatter alone |
| 2 | **Lost motion** | the same | the same place, 15 times from the left and 15 from the right, then from above and below | play, friction, weak P |
| 3 | **Sag** | ruler or height gauge | the hand at the same commanded height at 100, 200, 300 mm and stretched, empty and with 100 g; note encoder and ruler | gravity against gain: the encoder shows it. What only the ruler shows is bending |
| 4 | **Bending** | dial gauge, a known weight | servos holding, 100 g steps up and down again | stiffness of links, screws and play |
| 5 | **Accuracy** | a printed sheet with crosses, or the calibrated wrist camera | command 20 places on the table, measure each miss | zeros, lengths, all the rest |
| 6 | **Payload at a reach** | kitchen scale, weights, the servos' own temperature | hold at 200 mm, 300 mm and stretched for 10 minutes; the largest weight at which no servo passes 60 °C or lets go | the only honest form of "lifts 500 g" |
| 7 | **Heat** | the servos' register, a thermal camera from outside | an hour of the real task | whether it can work |
| 8 | **Delay** | a phone at 240 pictures a second | leader and follower, or a lamp and the hand, in one film; count pictures | reaction |
| 9 | **Success rate** | a list of start places, drawn before | at least 20 tries, better 50; the same places for both arms or policies, in turns, the judge not knowing which one runs | what it is all for |

**Numbers to give**

- **Repeatability** as ISO 9283 defines it: mean distance from the middle of all visits plus three standard deviations. With one gauge in one direction: three standard deviations, and say so. The standard's full test
  has five places in the diagonal of a cube and 30 visits each; [ARMADA](https://arxiv.org/abs/2502.16908) did it with cameras and got 2.6 mm for an arm that lifts 2.5 kg.
- **Lost motion** apart from it. On one SO-101 two visits from the same side lay 0.3 mm apart in the middle, two from opposite sides 7 mm.
- **A success rate with its interval.** 17 of 20 is "85 %, between 64 and 95 %". Two arms whose intervals overlap widely are not yet different.
- **Payload with reach, time and temperature.** Never the weight alone.

*Check:* repeat test 1 at the end of the day. If it has moved by more than its own size, the clamp, the gauge's foot or the temperature is the finding.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| The gauge pushes the arm away | its spring gives a newton or so (general; press yours on a kitchen scale) | a light gauge, always the same side; or a camera |
| The encoder says perfect | it sits behind the gears' play, before screws and links | measure at the hand |
| Results better than any other arm of the class | one side only, unloaded, at one place near the base | name the conditions, add the bad ones |
| Touching points with a limp arm in the hand | the hand bends the arm: 3.5 mm of scatter in [one attempt](https://github.com/hujunhan/so101-calib) | let the arm hold itself |
| Bending and sag mixed | the weight does both | encoder for the sag, gauge for the sum |
| P changed by another program | LeRobot writes P = 16 when it connects | read the register before each test |
| A drop when a servo gives up | overload or 70 °C | a soft pad below, nobody's hand |

## Checks

- Each figure stands with load, reach, speed, side of approach, P, voltage and number of visits.
- The script's `--self-test` ends with `0 wrong`.
- The raw readings are kept beside the report.

## Related

- Wiki: [why a servo arm sags](../../wiki/concepts/why-a-servo-arm-sags.md), [size an arm's joint](../../wiki/concepts/size-an-arm-joint.md), [measuring tools](../../wiki/lab-tools/measuring/README.md),
  [thermal cameras](../../wiki/lab-tools/testing/thermal-camera.md), [delay from policy to motor](../../wiki/concepts/delay-from-policy-to-motor.md).
- Skills: [manip-grasping](../manip-grasping/SKILL.md), [learn-robot-learning](../learn-robot-learning/SKILL.md) for the evaluation of policies, [sim-to-real](../sim-to-real/SKILL.md).
- Published tests of such arms: [AhaRobot](https://arxiv.org/abs/2503.10070) (dial gauge, 15 visits from one side, a band of 0.72 mm, which is ±0.36 mm), [SO-ARM 102](https://github.com/roboninecom/SO-ARM102/blob/main/docs/specifications.md)
  (bending, play, current, heat).
