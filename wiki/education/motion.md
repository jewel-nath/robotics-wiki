---
type: stage
name: Motion
summary: Why a motor does not do at once what the program says, and how an encoder and a PID loop make a wheel keep its speed and a joint its angle, first with a motor made of ten lines of Python.
tags: [kinematics, beginner-friendly, python]
keywords: [learn, course, pid, control, encoder, feedback, feedforward, gains, tuning, motor-control, speed-control, matrices, simulation]
picks: [wpilib-tuning, understanding-pid, beginners-pid]
build: Hold the speed of a wheel while you brake it by hand, first a simulated one and then a gear motor with encoder
build_with: [components/motors/dc-gear-motor, components/sensors/encoder, lab-tools/sets/test-a-motor, concepts/pid-control]
evidence: researched
last_verified: 2026-12-25
---

# Motion

Here the motor learns to obey. You need a little Python from [Computer](computer.md), and for the real motor [Electronics](electronics.md).

## What to know

- **Open loop:** you give power and hope. On carpet or with an empty battery the wheel turns more slowly, and nobody notices.
- **Encoder:** counts how far the shaft turned. Counts in a fixed time give the speed.
- **The loop:** measure, compare with the target, correct, and again, 50 to 100 times a second for a small wheel.
- **P, I and D:** P pushes in proportion to the error, I removes the error that stays, D brakes before the target.
- **Feedforward:** first give the power that you expect to need, then let the loop correct the rest. For the speed of a
  wheel that alone does fairly well [1].
- **Limits:** a motor cannot give more than full power, and [gets hot](../concepts/motor-heat.md) long before that hurts the program. If the I part goes on adding, the wheel shoots past the target.
- **[Rad, degrees and rpm](../concepts/frames-units-and-rotations.md):** write the unit into the name of each variable. Many wild motions are only a wrong unit.
- **Vectors and matrices:** you need them from the stage [Seeing](seeing.md) on; see what they do before you compute with them. [Which mathematics you need, and when](README.md#which-mathematics-you-need-and-when).

<!-- index:start -->
## Learn it from

- **Start with [Introduction to controls, with tuning exercises](https://docs.wpilib.org/en/stable/docs/software/advanced-controls/introduction/index.html)** by WPILib, the FIRST Robotics Competition. Hold the speed of a wheel and the angle of a turret by turning the gains of a simulated motor in the page. Take it when you want to feel what each gain does before you own a motor. *Interactive; beginner; free; a simulated robot; from 2026.* Runs in the browser. Go to the pages that begin with Tuning. The site is moving, so the address may change.
- **Then, or instead: [Understanding PID Control](https://www.youtube.com/playlist?list=PLn8PRpmsu08pQBgjxYFXSsODEF3Jqmm-y)** by Brian Douglas, for MATLAB. What the three parts of a PID loop do, why the integral runs away, and why noise harms, in seven videos. Take it when you want pictures instead of proofs. *Videos; beginner; free; no robot; from 2018.*
- **Then, or instead: [Improving the Beginner's PID](http://brettbeauregard.com/blog/2011/04/improving-the-beginners-pid-introduction/)** by Brett Beauregard. From a PID loop of ten lines to one that works on a real motor, one fault and its repair at a time. Take it when your own loop jumps, runs away or kicks when you change the target. *Tutorial; intermediate; free; no robot; from 2011.* By the author of the PID library for Arduino. Old, and still the same mathematics.

[10 more for this stage](courses/README.md#motion) in the list of courses.
<!-- index:end -->

## Build this

**First a motor of ten lines.** It needs Python and nothing else. This wheel reaches up to 200 rpm, takes a moment to follow, and after two seconds
somebody holds it back:

```python
speed, total, dt, target = 0.0, 0.0, 0.01, 100.0
Kp, Ki = 0.01, 0.0
for step in range(400):
    error = target - speed
    total += error * dt
    power = max(-1.0, min(1.0, Kp * error + Ki * total))
    brake = 40.0 if step >= 200 else 0.0
    speed += dt / 0.15 * (200.0 * power - brake - speed)
    if step % 20 == 19:
        print(f"{(step + 1) * dt:.1f} s  {speed:.0f} rpm")
```

With these gains the wheel stops at 67 rpm, and at 53 under the brake: P alone never gets there. Set `Ki` to 0.05, and it comes back to 100 rpm
about one second after the brake. We ran both on 2026-12-25. Now find gains that are quicker, and gains that make it swing: the page [PID control](../concepts/pid-control.md)
has the same wheel with fields to type in and a drawing.

**Then a real wheel.** Take a [gear motor with an encoder](../components/motors/dc-gear-motor.md), its driver and your microcontroller. Print target and
speed, start with P alone, and add I. The [set for testing a motor](../lab-tools/sets/test-a-motor/README.md) has supply and clamps. Clamp the motor, keep
hair, sleeves and gloves away from the shaft, and have a switch for the power within reach.

## Ready when

These marks are our own judgement, not a standard:

- The real wheel keeps its speed within 5 % while you brake it gently with a piece of wood.
- After a jump from 0 to the target it goes past it by less than a tenth and settles within one second.
- You pull the plug of the encoder, and your program stops the motor instead of giving full power.
- You turn a joint or a wheel by 90 degrees, ten times, and it ends within 2 degrees of the mark.

## Sources

1. [WPILib: tuning a flywheel velocity controller](https://docs.wpilib.org/en/stable/docs/software/advanced-controls/introduction/tuning-flywheel.html), accessed 2026-12-25
