---
type: concept
name: Joining sensors with a Kalman filter
summary: How a robot joins wheels, gyro and camera into one place that is better than each of them, and what happens when it trusts one of them too much; with a simulated drive to try it on.
tags: [sensor-fusion, slam]
keywords: [kalman, kalman-filter, ekf, extended-kalman-filter, state-estimation, covariance, imu, gyro, odometry, localization, fusion, uncertainty, noise, calculator]
area: perception
calculator: tools/calc/position_filter.py
prerequisites: [wheels-and-odometry]
related: [robot-localization, choose-a-slam-system, imu, perception-slam]
evidence: built
last_verified: 2026-12-25
---

# Joining sensors with a Kalman filter

Wheels say quickly where you are and get worse with every metre. A camera that sees a marker says it seldom and roughly, but never drifts. A Kalman filter takes from each what it is good at.

## The idea

The filter keeps two things: **a guess** of the place, and **its doubt** about that guess. Then it goes round and round:

1. **Predict.** Move the guess by what wheels and gyro say. The doubt grows a little.
2. **Compare.** A camera gives a place. Guess and picture differ.
3. **Correct.** Go a part of the way to the picture. A doubtful guess goes far, a good guess hardly moves. The doubt shrinks.

The part of the way is not tuned by hand. It follows from how much each side errs, and those errors are what you must know.

## The math

| Symbol | Is |
|---|---|
| x, P | the guess (place and direction), and its doubt as variances |
| f, F | the motion of the robot, and how an error in x moves with it |
| Q, R | variance that each step adds, variance of the camera |
| z, H | what the camera saw, and which part of x that is |

```text
predict   x = f(x, wheels, gyro)        P = F · P · Fᵀ + Q
correct   K = P · Hᵀ / (H · P · Hᵀ + R)
          x = x + K · (z − H · x)       P = P − K · H · P
```

For one number it is easy to see: K = P / (P + R) [1]. Equal doubt on both sides means half way. A direction bends the motion, so F is worked out anew in each step; the filter is then called **extended** (EKF) [2].

A variance is the square of the typical error: 20 mm give 0.0004 m².

## Worked example

A made-up drive: figures of eight for two minutes at 0.5 m/s, wheels 300 mm apart. Each wheel errs by 3 % in each measurement, the gyro by 0.3° a second, and a camera sees a marker once a second, 20 mm wrong. The script knows the
true place; the filter does not:

```bash
python tools/calc/position_filter.py --wheel-error 3 --gyro-error 0.3 --camera-error 20
```

```text
wheel error      3 %
gyro error       0.3 °/s
camera error     20 mm
camera every     1 s  (assumed)
believed         1 ×  (assumed)
example          1  (assumed)

wheels only      37.6 cm
wheels and gyro  2.60 cm
camera alone     2.83 cm
filter           1.09 cm
filter believes  1.17 cm
```

**The gyro does the most:** direction is what wheels are worst at. **All three together are better than the best of them.** And the last line shows that the filter knows how good it is.

Now lie to it. `--believed 0.1` tells it that the camera errs by only 2 mm:

| The filter believes | Its true error | It claims |
|---|---|---|
| the truth | 1.1 cm | 1.2 cm |
| the camera is ten times better | 2.4 cm | 0.34 cm |
| the camera is ten times worse | 2.0 cm | 3.1 cm |

Too much trust is the worse mistake: the error doubles, and the filter claims to be better than ever.

## In practice

- **Do not write your own for a robot.** [robot_localization](../software/perception/robot-localization.md) is ready; the skill [perception-slam](../../skills/perception-slam/SKILL.md) has a working configuration.
- **Measure the errors.** Let the robot stand still and note the spread of each sensor. Drive a square and look at how far it is off.
- **Give it speeds from the wheels, not places,** and the turning from the gyro.
- **A camera's picture is old** when it arrives. Its time stamp must be that of the picture, or the filter corrects the wrong place.
- **Throw out what cannot be:** a marker that is suddenly two metres off is a wrong marker.

**What the simulation leaves out:** real faults are not only chance. A wheel that is 1 % too small, a gyro that slowly drifts, a camera that is mounted crooked: these push in one direction, and the filter believes them. Calibrate first.

## Common mistakes

- **A doubt of zero.** The filter then never listens to that sensor again, or to nothing else.
- **The same news twice.** Direction from the wheels, and again from an odometry that was made of the same wheels: the filter counts them as two witnesses.
- **Angles that jump** from 180° to −180° look like a full turn. Bring the difference back first.
- **Tuning until the line is smooth.** A smooth line can be wrong. Compare with a tape measure.

## Sources

1. [Roger Labbe: Kalman and Bayesian Filters in Python, chapter 6](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python/blob/master/06-Multivariate-Kalman-Filters.ipynb), accessed 2026-12-25
2. [The same, chapter 11 on the extended filter](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python/blob/master/11-Extended-Kalman-Filters.ipynb), accessed 2026-12-25
