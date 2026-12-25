---
type: tool
name: CasADi
summary: A free library in which you write a robot's motion as an optimisation problem - a model, limits and a goal - and solve it again at every step, from Python, C++ or MATLAB; with a tried example and a table that says when to take OSQP, Ipopt, Ceres or Crocoddyl instead.
tags: [python, motion-planning, kinematics]
keywords: [casadi, mpc, model-predictive-control, optimal-control, trajectory-optimization, optimization, solver, qp, quadratic-program, nonlinear-programming, least-squares, automatic-differentiation, opti, osqp, ipopt, ceres, ceres-solver, crocoddyl, pyceres, fatrop, curve-fitting]
kind: library
area: control
license: LGPL-3.0-or-later
links: {repo: "https://github.com/casadi/casadi", docs: "https://web.casadi.org/docs/", site: "https://web.casadi.org/"}
version: {tested: 3.8.2, latest: 3.8.2, as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: script
registry:
evidence: built
last_verified: 2026-12-25
---

# CasADi

A [PID loop](../../concepts/pid-control.md) looks at the error of now. **Model predictive control (MPC)** looks ahead: it plans the next second with a model of the robot,
keeps to the limits of its motors, does the first step, and plans anew. CasADi is where you write such a plan down. It finds the derivatives by itself and hands the problem to a solver [1].

## When to use it

- **A robot that must respect limits while it moves:** a base that brakes before a wall, two wheels that balance, an arm's path with bounded torque.
- **Not for the speed of one wheel.** PID does it, on a microcontroller.
- **Not when somebody has built it:** [Nav2](../../guides/choose-a-nav2-planner-and-controller.md) has a predictive controller for driving, [MoveIt 2](moveit2.md) plans arms.
- **No model of your robot?** Then no solver helps. Measure mass, delay and friction first.

## Which solver

CasADi brings the first two along; the others are libraries of their own.

| Your problem | Take | Licence | What came out here, on 2026-12-25 |
|---|---|---|---|
| straight-line model, squared cost, limits (a "QP"): most MPC | [OSQP](https://github.com/osqp/osqp) 1.0.0; alone in Python 1.1.3 | Apache-2.0 | the example below in 0.05 ms a step, 0.3 ms at the slowest |
| anything curved: turning wheels, arms, obstacles | [Ipopt](https://github.com/coin-or/Ipopt) 3.14.19 | EPL-2.0 | the same example, the same result: 1.3 ms a step, 5 ms at the slowest |
| **fit numbers to measurements:** calibration, friction, a map | [Ceres](https://github.com/ceres-solver/ceres-solver) 2.2.0, for C++; from Python [pyceres](https://github.com/cvg/pyceres) 2.6 (Apache-2.0) | BSD-3-Clause | a curve through 60 points: both numbers found exactly |
| legs or an arm that touch the ground or a thing | [Crocoddyl](https://github.com/loco-3d/crocoddyl) 3.2.1, on [Pinocchio](pinocchio.md) | BSD-3-Clause | a sample arm of six joints reached its goal within 0.04 mm, planned in 21 ms. Linux and macOS only; ours was a container, which also needed `libgomp1` |

Ceres is already inside [SLAM Toolbox](../perception/slam-toolbox.md), [Cartographer](../perception/cartographer.md) and [VINS-Fusion](../perception/vins-fusion.md): to use those you need not touch it. Its last release is of
October 2023 [4], but it is worked on every week. [Drake](drake.md) has solvers and robot models in one.

## Setup

`pip install casadi`, with its solvers inside [2]: 60 MB to fetch on Windows, 93 MB on a Linux PC, 58 MB on a Raspberry Pi [5]. Nothing else to install.

## An example to start from

A cart of 1 kg must stop at zero, pushed with at most 1 N. Without that limit the plan would push with 1.7 N. Run it with `uv run --with casadi python cart.py`:

```python
import casadi as ca

steps, dt, limit = 20, 0.05, 1.0
problem = ca.Opti("conic")
state = problem.variable(2, steps + 1)   # place in m, speed in m/s
force = problem.variable(1, steps)
start = problem.parameter(2)
problem.minimize(ca.sumsqr(state) + 0.1 * ca.sumsqr(force))
problem.subject_to(state[:, 0] == start)
for k in range(steps):
    problem.subject_to(state[:, k + 1] == state[:, k] + dt * ca.vertcat(state[1, k], force[k]))
problem.subject_to(problem.bounded(-limit, ca.vec(force), limit))
problem.solver("osqp", {"print_time": False, "osqp": {"verbose": False}})
control = problem.to_function("control", [start], [force[0]])

place, speed, hardest = 1.0, 0.0, 0.0
for _ in range(200):                     # ten seconds, planned anew at each step
    push = float(control([place, speed]))
    hardest = max(hardest, abs(push))
    place, speed = place + dt * speed, speed + dt * push
print(f"{place:.4f} m, {speed:.4f} m/s, hardest push {hardest:.2f} N")
# 0.0025 m, -0.0015 m/s, hardest push 1.00 N
```

For a curved model write `ca.Opti()` and `problem.solver("ipopt")`. The times above are from a PC with a Core i7-13700K; a Raspberry Pi is slower, so measure there. **It was never run on a robot here.**

## Traps

- **An impossible problem can still give a number.** We asked for a value of at least 2 and at most 1. OSQP stopped with an error; with that error
  switched off it answered 2,143,290,000. Ipopt, called as a function, answered 1.0086 without a word. Leave or set `"error_on_fail": True`, and clip every command before a motor gets it.
- **Hard limits on the state make problems impossible** as soon as the robot is pushed over one. Limit the force hard, and let the state cost more instead.
- **OSQP stops when it is near enough,** and may pass a limit by a little: with 0.5 N in the example it pushed with 0.5017 N. Set `eps_abs` and `eps_rel` smaller where that matters.
- **The slowest step counts, not the usual one.** While other programs ran on the same PC, one step of the example took 1.4 ms with OSQP and one 14 ms with Ipopt. Set an end, and decide what the robot does when no answer comes: `max_wall_time` for Ipopt, `max_iter` for OSQP,
  whose own `time_limit` CasADi 3.8.2 does not know.
- **Faster parts for Ipopt from HSL (`ma27`, `ma57`) are not in the package,** and have a licence of their own [3]. Asked for `ma27`, ours refused.
- **LGPL:** a closed product may use CasADi without a fee [6], but the user must be able to swap the library. The C code that it writes from your problem is yours; what CasADi adds to it is under MIT-0 [1].

## Alternatives

[acados](https://github.com/acados/acados) for MPC on small computers, which takes models from CasADi; [Drake](drake.md); [cuRobo](curobo.md) for arms on an NVIDIA card. Learning in place of a model:
[Train a robot to walk or balance](../../guides/train-a-robot-to-walk-or-balance.md).

## Sources

1. [CasADi documentation](https://web.casadi.org/docs/), accessed 2026-12-25
2. [CasADi: install](https://web.casadi.org/get/), accessed 2026-12-25; 3.8.2 was run here on Windows
3. [Ipopt: installation, linear solvers](https://coin-or.github.io/Ipopt/INSTALL.html), accessed 2026-12-25
4. [Ceres Solver repository](https://github.com/ceres-solver/ceres-solver), licence and tag 2.2.0 of 2023-10-12, accessed 2026-12-25
5. [CasADi 3.8.2 on PyPI, the files](https://pypi.org/project/casadi/#files), accessed 2026-12-25
6. [CasADi: website](https://web.casadi.org/), accessed 2026-12-25
