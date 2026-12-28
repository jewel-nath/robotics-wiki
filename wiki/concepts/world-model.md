---
type: concept
name: World model
summary: "A network that foresees what a motion will do. What it is good for today - fewer real tries, planning to a goal picture, dropping bad policies early - and which ones you can run on a card with 8 GB, 24 GB or only in a data centre."
tags: [nvidia-gpu, sim-to-real, vla]
keywords: [world-model, world-foundation-model, world-action-model, latent, prediction, planning, model-predictive-control, imagination, video-model, simulator, dreamer, jepa, cosmos]
area: learning
prerequisites: []
related: [td-mpc2, v-jepa-2, cosmos, dreamzero, newton, mjlab]
evidence: researched
last_verified: 2026-12-25
---

# World model

A policy answers "what do I do now?". A world model answers "what happens if I do this?". A robot can then try a motion in its head before it moves. A simulator does the same with written laws of physics; a world model learned it from
recordings.

## The idea

There are four kinds, and most quarrels about world models come from mixing them up:

| Kind | It foresees | The robot uses it to | Examples |
|---|---|---|---|
| Small, for one task | its own features and the reward | plan each step, or practise inside it | [TD-MPC2](../robot-learning/policies/td-mpc2.md), DreamerV3 |
| Learned simulator of one robot | joints, body, contacts | train a walking policy | [Robotic World Model](../papers/world-models.md#robotic-world-model) |
| Features of video | what a camera's encoder will see | move until the view is like a goal picture | [V-JEPA 2](../robot-learning/models/v-jepa-2.md) |
| Video | the picture itself, often with the motion | make training pictures, judge a policy, or act | [Cosmos](../robot-learning/models/cosmos.md), [DreamZero](../robot-learning/models/dreamzero.md) |

## The math

```text
z  = encode(camera, joints)          the state in a few numbers
z' = predict(z, a)                   the state after motion a
best motions = argmax over a1..aH of  sum of reward(z_t, a_t)       with a reward
             = argmin over a1..aH of  distance(z_H, encode(goal))   with a goal picture
do a1, look again, repeat
```

`H` is how many steps it looks ahead. Each step adds its error to the last, so a short look with a new picture after each motion beats a long one.

## Worked example

**Is it quick enough?** Divide the time that the robot moves on one answer by the time the answer takes; below 1 the robot must stop and wait.

- Cosmos 3 Edge on a Jetson AGX Thor gives 32 motions in 1.53 s. At 15 motions a second they last 2.13 s, so 2.13 / 1.53 = 1.4: it keeps up. On the Thor module with 16 GB, announced for 2027, it takes 5.20 s: 0.41, and the arm stops between answers [1].
- V-JEPA 2-AC takes 16 s for one move on an RTX 4090. The arm waits every time: good for research, not for work.

## In practice

**Good for today:**

- **The robot is real, sturdy, and has no good simulator.** Few tries must do: see [DayDreamer](../papers/world-models.md#daydreamer).
- **Many policies, one robot.** Let a video model drop the worst, then test the others for real. It [ranks them and does not measure them](../papers/world-models.md).
- **More pictures from few recordings,** with another light or background.

**Not good for today:** a first project, exact contact, and any promise of safety. When a simulator of your robot exists, [train there](../guides/train-a-robot-to-walk-or-balance.md); the papers themselves found no gain over it.

**Which one can you run?**

| Your card | Runs | Licence for a product |
|---|---|---|
| 8 GB | TD-MPC2, one task, training too, by its makers | yes, MIT |
| 24 GB | V-JEPA 2-AC, slowly; TD-MPC2's largest model, training too | yes |
| Jetson Thor, or a card with 96 GB | Cosmos 3 Edge | yes, OpenMDW-1.1 |
| A data centre | Cosmos 3 Super; DreamZero on two H100 | Cosmos yes; DreamZero's DROID weights no |

What each needs, with its source, stands on its page.

## Common mistakes

- **Believing a beautiful film.** A model paints a grasp that slips in reality. Compare it with a recording of your own robot that the model has not seen.
- **Testing on the makers' robot in mind.** "Works in new rooms" mostly means the same Franka arm with the same cameras.
- **Forgetting the weights' licence,** which can forbid business although the code is free.

## Sources

1. [Hugging Face: nvidia/Cosmos3-Edge-Policy-DROID model card, NVIDIA's timings](https://huggingface.co/nvidia/Cosmos3-Edge-Policy-DROID), accessed 2026-12-25
