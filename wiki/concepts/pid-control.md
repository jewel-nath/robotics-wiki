---
type: concept
name: PID control
summary: What the three gains P, I and D do to the speed of a wheel, how to find them, and why delay and full power make a loop swing; with a simulated motor to try your gains on.
tags: [beginner-friendly]
keywords: [pid, controller, gain, kp, ki, kd, tuning, overshoot, settling-time, integral-windup, feedforward, speed-control, encoder, loop, calculator]
area: control
calculator: tools/calc/pid.py
prerequisites: []
related: [motion, dc-gear-motor, ros2-control, encoder, casadi]
evidence: built
last_verified: 2026-12-25
---

# PID control

You want 100 rpm and the wheel does 80. A PID loop measures this, corrects the power, and does it again, a hundred times a second.

## The idea

- **P** pushes in proportion to the error. Alone it never quite arrives: at the target the error is zero, and so is the push.
- **I** adds up the error that stays, and pushes until it is gone. Too much of it shoots past the target.
- **D** pushes against fast changes, like a damper. It also makes noise of the encoder louder. The speed of a wheel seldom needs it.

Delay is the enemy. A loop that acts on old news corrects what is already right, and begins to swing.

## The math

| Symbol | Is | Unit |
|---|---|---|
| e | target minus measured speed | rpm |
| P, I, D | the three gains | 1/rpm, 1/(rpm·s), s/rpm |
| dt | time of one round | s |
| T | time in which the motor alone gets 63 % of the way to a new speed | s |

```text
power (−1 … 1)    = P · e + I · sum of (e · dt)
                    − D · (speed − last speed) / dt
speed after dt    = end + (speed − end) · e^(−dt / T)
                    with end = top speed · power − brake
P alone ends at   = target · K / (1 + K),  with K = P · top speed
```

The three terms are the textbook ones [1]. Two small changes keep real robots calm: D looks at the speed and not at the error, so a new target gives no kick; and the sum waits while the
power is at its limit, or it "winds up" and lets go too late.

## Worked example

The wheel of the stage [Motion](../education/motion.md#build-this): 200 rpm at full power, 0.15 s to follow, a brake of 40 rpm after two seconds. The loop runs at 100 Hz and is 10 ms late:

```bash
python tools/calc/pid.py --p 0.01 --i 0.05 --d 0 --target 100
```

```text
p                   0.01 1/rpm
i                   0.05 1/(rpm·s)
d                   0 s/rpm
target              100 rpm
top speed           200 rpm  (assumed)
time constant       0.15 s  (assumed)
brake               40 rpm  (assumed)
loop rate           100 Hz  (assumed)
delay               10 ms  (assumed)
seconds             4 s  (assumed)

speed before brake  100.0 rpm
overshoot           0.00 %
settling time       0.430 s
speed after brake   100.0 rpm
highest power       100 %
```

It gets there in half a second and stays there under the brake. Now try it yourself, one change at a time:

| Change | What happens |
|---|---|
| `--i 0` | it stops at 66.7 rpm, and at 53.3 under the brake |
| `--i 0.2` | it shoots 10 % past the target |
| `--i 0 --p 0.08` | near the target at 90, but not there |
| `--i 0.2 --delay 50` | the same gains with an older measurement: it swings, 18 % past the target, and needs 1.5 s to settle |

## In practice

1. **Look first.** Print target and speed. Give a fixed power, and check the direction and the unit.
2. **Feed forward:** power = target / top speed, plus what the loop adds. For the speed of a flywheel that alone does fairly well [2].
3. **Raise P** from almost nothing until the wheel gets quick. When it buzzes or swings, take half.
4. **Raise I** until the rest of the error goes within the time that you want.
5. **Load it:** brake by hand, change the target, try an empty battery.

**The simulated motor is too kind.** It knows no friction that holds it at the start, no play in the gears, no noise and no sagging battery. So begin on the robot with half the gains found
here, wheels off the ground, one hand at the switch. The angle of a joint is another loop: an arm needs D, and a push against gravity.

In ROS 2 the loop often runs in the motor or in [ros2_control](../../skills/ros2-control/SKILL.md). Do not put a second one round it before you know what the first one does.

## Common mistakes

- **Turned sign.** With an encoder wired the wrong way the loop runs to full power. Test with a low limit.
- **Uneven rounds.** If `dt` jumps, I and D jump with it. Use a timer.
- **Too much smoothing.** A filter that calms the measured speed also makes it late. The gains of the example do not pass the target; with the speed smoothed
  over 0.1 s they go 22 % past it (computed with the same motor and a filter of the first order).
- **No stop when the encoder is silent.** The loop sees zero speed and gives all it has.
- **Motor power gone, loop still running.** After an emergency stop the wheel stands while a program still asks for speed, so the sum winds up. When the power comes back, the wheel races until the sum has run
  down: for about stop time · target / (top speed − target), which is 5 s after a stop of ten at a third of the top speed (computed). Limit the sum, and clear it while the motors have no power.
  [A firmware that did not](../software/navigation/linorobot2.md#traps).
- **Gains copied from another robot.** They carry its units, its motor and its loop time.

## Sources

1. [WPILib: introduction to PID](https://docs.wpilib.org/en/stable/docs/software/advanced-controls/introduction/introduction-to-pid.html), accessed 2026-12-25
2. [WPILib: tuning a flywheel velocity controller](https://docs.wpilib.org/en/stable/docs/software/advanced-controls/introduction/tuning-flywheel.html), accessed 2026-12-25
