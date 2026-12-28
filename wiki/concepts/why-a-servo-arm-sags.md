---
type: concept
name: Why a servo arm sags
summary: Why an arm of bus servos comes to rest below its goal and in another place from each side, how many millimetres that makes, and what helps - gain, a shifted goal, one side of approach, a model - with who measured what; with a calculator.
tags: [so-101, lerobot, torque-control]
keywords: [sag, droop, gravity-compensation, feedforward, backlash, lost-motion, dead-band, stiction, position-servo, p-gain, sts3215, feetech, accuracy, repeatability, tracking-error, holdcheck, dither, calculator]
area: control
calculator: tools/calc/servo_sag.py
prerequisites: [pid-control, size-an-arm-joint]
related: [feetech-sts3215, feetech-hls, so-101, so-arm-102, ros2-control]
evidence: researched
last_verified: 2026-12-27
---

# Why a servo arm sags

You send the arm to a point and it stops 2 cm below. Nothing is broken: a cheap position servo needs an error, or it does not push.

## The idea

Inside a servo such as the [STS3215](../components/motors/feetech-sts3215.md) runs a [PID loop](pid-control.md), as it comes with P and D and no I. The power is P times the error. To hold a weight the motor needs power, so there must be an
error, and the arm rests where the two agree. Half the P makes twice the sag.

**Three errors that look alike:**

| Error | Its sign | What helps |
|---|---|---|
| sag | always down, larger when the arm is stretched or loaded | more P, a shifted goal, less weight |
| play in the gears, and friction that holds the last bit | by the side from which the joint came | always come from the same side |
| bending of printed parts | with the load; the encoder does not see it | stiffer parts |

Because sag and play repeat, such an arm comes back to the same wrong place each time. That is why it can learn a task from a person who looks at the hand, and misses when a program sends it to coordinates.

## The math

| Symbol | Is | Unit |
|---|---|---|
| M | torque that the joint must hold | N·m |
| U, I₀, ω₀ | voltage; stall current and no-load speed from the data sheet | V, A, rad/s |
| P | gain in the servo's register 21 | |
| L | from the joint to the hand | mm |

```text
motor at full power = U · I₀ / ω₀              12 V STS3215: 6.9 N·m
power needed        = M / motor at full power
sag in counts       = power needed · 4000 / P
sag in degrees      = counts · 360 / 4096
hand low            = L · sag in radians
goal to send        = goal wanted + sag in counts, on the side away from the pull
```

**Not the stall torque of the sheet.** That is what the gears let through when the motor pushes: 2.9 N·m of 6.9. When the joint only holds, their friction helps instead.

The 4000: the servo's table counts P in quarters [1]. Read as a quarter of a thousandth of full power for each count, it is what Rhoban found with an oscilloscope; their fit gives 6.6 N·m for the motor [2]. **A real SO-101 agrees:** 1.62, 1.79 and 1.81° for each N·m at shoulder,
elbow and wrist with P = 32, over 16 poses without and with 100 g, the torques taken from the model's masses [3]; the formula says 1.60°.

## Worked example

The shoulder of an [SO-101](../robots/so-101.md) with 12 V servos, stretched out level, nothing in the hand: 0.864 N·m, 407 mm to the grasp (computed from its robot file). LeRobot sets P to 16 each time it connects:

```bash
python tools/calc/servo_sag.py --torque 0.864 --voltage 12 --stall-current 2.7 --no-load-speed 45 --gain 16 --lever 407
```

```text
torque         0.864 N·m
voltage        12 V
stall current  2.7 A
no load speed  45 rpm
gain           16
lever          407 mm

motor torque   6.88 N·m
power          12.6 %
sag            2.76 °
sag counts     31.4 counts
hand low       19.6 mm
```

With the P of 32 that Feetech delivers it is half, 10 mm. Elbow and wrist add theirs. **A faster servo of the same size sags as much:** the STS3250, with 4.2 A and 75 rpm, comes to 6.4 N·m (computed, not measured). A 7.4 V servo on 5 V has about 2.4 N·m and sags almost three times as far.

## What helped, and who measured it

| What you do | What it gave | Measured by |
|---|---|---|
| P from 16 to 32 | elbow 3.0 → 1.55° low, no shaking at rest, no more heat in 4 minutes; the base then shot 0.35° past small steps [3]; another arm's elbow 6.1 → 2.8° [4]; a base turn 63 → 27 counts from its target [5] | three owners, one arm each |
| **Shift the goal** by the predicted sag and the friction, at P = 32 | at rest: largest joint error 0.93 → **0.15 to 0.23°**. While it moves it helps little: path error 3.8 → 3.5 mm at 5 cm/s | so101-calib, by the servos' own encoders [3] |
| **The same, sent 80 ms early** | path error 3.8 → **0.7 mm** at 5 cm/s, 2.0 → 0.6 mm at 2 cm/s. Only for a path that is known in advance, so not behind a leader arm | the same |
| Come from one side only | sideways scatter of 95 of 100 targets within 3.6 mm in place of 9.2 mm, sag left out | holdcheck: computed from the joint errors in recordings of 280 SO-100 and SO-101 arms [6] |
| Two servos against each other in each joint, and a small tremble against friction | comes back within a band of 0.72 mm, which is ±3σ wide (15 times from one side) | [AhaRobot](../robots/aharobot.md), dial gauge [7] |
| A learned model that gives the power in advance, servos in PWM mode | path error 13 to 23 mm → 2.2 to 3.8 mm at 30 rounds a second; at 250 it reached 1.5 to 2.1 mm | Long and others, on an SO-101 [8] |
| Tuned gains | about 50 → 5 mm low at full reach | Robonine on its [SO-ARM 102](../robots/so-arm-102.md); it does not name the gains [9] |
| Another firmware in the servo, with a gravity push from the PC | videos before and after, no table | [Robonine](https://github.com/roboninecom/STS32XX-Firmware); flashing can kill the servo [10] |

**Lost motion of 371 community arms,** in the middle, at the servo's shaft [6]: base 0.75°, shoulder 0.79°, **elbow 2.59°**, wrist bend 1.14°, wrist turn 0.73°. That is play, friction and the weak P together. Horns, screws and
links come on top. The figures are from a company run by AI agents, with its method and code open; nobody else has repeated them that we know. On the measured arm above two visits to a pose lay 0.2 to 0.4 mm apart when they came from the same side and 7 mm when they came from opposite sides. Those are the middle values; the worst were 2 to 4 and 16 to 21 mm [3].

**The servo is late too.** With P = 16 it begins to move 48 to 56 ms after a command and is halfway at about 70 ms; with 32 it begins after 40 to 50 ms [3]. That is not only delay: the goal has to get ahead of the friction before anything turns.

## In practice

1. **Raise P first,** joint by joint, from 16 towards 32. LeRobot went down to 16 because arms shook. Shaking? Go back a step on that joint.
2. **Shift the goal.** Work out the torque from the arm's model and add the sag to the goal. It needs no other mode and no other firmware. Limit the shift, or the arm pushes when something holds it. It mends the place where the arm stops; how closely it follows a moving goal depends on the head start.
3. **Come from above, always.** For a fixed place, stop 2 cm over it and go down slowly.
4. **A little I** takes away the rest while the arm stands still. It winds up when the hand touches something, so keep its limit low, or switch it off near contact.
5. **Look at the side of the error.** Always down: sag. Changing with the direction: play or friction.

**Force from an STS servo?** It reports a load, but that is the power it gives, not the torque [1], and friction hides the rest. A learned model gets the force at the hand to about 0.5 to 0.7 N [11]. For a hand that must feel, take a servo with a
torque mode, such as [Feetech's HLS](../components/motors/feetech-hls.md).

**What the sum leaves out:** friction in the gears. It holds the arm a little higher when it came from above and lower when it came from below. That band was 0.1 to 0.7° on the measured arm and grows with the load [3]. The sheet's current and speed hold at full voltage; on a sagging supply the arm sinks further.

## Common mistakes

- **Accuracy blamed on the encoder.** One count is 0.09°, the sag 1 to 3°.
- **Recorded with one P, run with another.** The arm then moves differently from its own recordings. Write the gains beside each dataset.
- **Two programs, two gains.** LeRobot writes 16 whenever it connects, another driver may write 32 or leave it.
- **Two loops on top of each other.** A PID in the PC around the PID in the servo swings easily; send goals, not corrections.

<!-- papers:start -->
## Papers

- **[Computed torque on any chain](../papers/sim-to-real.md#computed-torque-on-any-chain),** 2026: Let the arm move on its own for a while, learn which power each motion took, and send that power in advance beside the usual correction.
<!-- papers:end -->

## Sources

1. [Waveshare: memory table of the ST servos](https://docs.waveshare.com/Memory_Map_Explanation/ST_Servo_Memory_Map_Explanation), accessed 2026-12-27
2. [Rhoban: bam, parameters of the 12 V STS3215](https://github.com/Rhoban/bam/tree/main/bam/params/feetech_sts3215_12V) and [the gain found with an oscilloscope](https://github.com/Rhoban/bam/blob/main/bam/feetech/actuator.py), accessed 2026-12-27
3. [Hu: so101-calib, servo behaviour S1 and kinematic error S2](https://github.com/hujunhan/so101-calib), accessed 2026-12-27
4. [so101_ros2: notes on accuracy in the driver's README](https://github.com/adoodevv/so101_ros2/blob/main/so101_hardware/README.md), accessed 2026-12-27
5. [LeRobot issue 3400: P = 16 does not reach the target](https://github.com/huggingface/lerobot/issues/3400), accessed 2026-12-27
6. [holdcheck: README and method](https://github.com/CyberNative-AI/holdcheck), accessed 2026-12-27
7. [Cui and others: AhaRobot](https://arxiv.org/abs/2503.10070), accessed 2026-12-18
8. [Long and others: Computed Torque Controls Any Chain, table 2](https://arxiv.org/abs/2612.23672), accessed 2026-12-27
9. [SO-ARM 102: specifications and tests](https://github.com/roboninecom/SO-ARM102/blob/main/docs/specifications.md), accessed 2026-12-18
10. [Robonine: STS32XX firmware, README](https://github.com/roboninecom/STS32XX-Firmware), accessed 2026-12-27
11. [Dou and others: NeuralActuator](https://arxiv.org/abs/2607.11734), accessed 2026-12-18
