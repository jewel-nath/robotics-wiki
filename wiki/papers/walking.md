---
type: paper-topic
name: Walking
summary: "How legged robots learn to walk: fast training in simulation or on the robot itself, rewards or recorded motion, limits for the motors, and what to get right on a robot of your own."
tags: [sim-to-real, whole-body-control, isaac-sim, torque-control]
keywords: [locomotion, legged, quadruped, humanoid, biped, reinforcement-learning, reward, gait, motion-tracking, retargeting, curriculum, terrain, balance, mpc]
picks: [learning-to-walk-in-minutes, newly-built-humanoid, cat]
evidence: researched
last_verified: 2026-12-30
---

# Walking

Nearly all of these robots learn in simulation and then walk without further training. The papers differ in what tells them how to walk, and in how
much of the real robot they put into the simulator.

## Try this first

- **Your first walking robot:** train in the way of Learning to Walk in Minutes. Its code is for the older Isaac Gym; the guide
  [Train a robot to walk or balance](../guides/train-a-robot-to-walk-or-balance.md) says where to begin today.
- **The robot is your own design:** read Newly built humanoid first. Most of its advice is about wires, delay and the IMU, not about learning.
- **The motors get too hot or too loaded:** make the limit end the run (CaT) before you tune a tenth penalty. Against heat that builds up over minutes, reward the temperature that the motors are heading for (battery-limited walking).
- **The robot is small and cheap:** its papers have a page of their own, [Small Walkers](small-walkers.md).
- **It should move like a person:** clean the recording with GMR, then track it with BeyondMimic.

<!-- index:start -->
## The papers

### Learning to Walk in Minutes

**Train on thousands of simulated robots at once, with short runs of each, and give a robot harder ground as soon as it copes.** Use it when you train a first walking policy and want to try many settings in a day. **Care:** Its 20 minutes for rough ground are from a strong graphics card, an RTX A6000. The aim was speed, not the most robust walk.

Read first. *Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning*, Nikita Rudin and others, ETH Zurich and NVIDIA, 2021. [Paper](https://arxiv.org/abs/2109.11978), [code](https://github.com/leggedrobotics/legged_gym) (BSD-3-Clause), [site](https://leggedrobotics.github.io/legged_gym). Shown in simulation and on a real robot. In this wiki: [ANYmal B, C, D and X](../robots/anymal.md), [RSL-RL](../robot-learning/frameworks/rsl-rl.md). Checked on 2026-12-25.

### Newly built humanoid

**Make delay, sensors and ankle linkage predictable in the hardware and copy them in the simulator; randomise only what you cannot measure.** Use it when you built the walking robot yourself and nobody has a ready simulation of it. **Care:** Shown on three copies of one robot. In simulation, wide randomising cost little: a speed error of 0.187 in place of 0.170 m/s.

Read first. *What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid*, Ariel Bowen Hu and others, Menlo Research, 2026. [Paper](https://arxiv.org/abs/2612.03747), [code](https://github.com/asimovinc/cyclotron) (BSD-3-Clause). Shown in simulation and on a real robot. Checked on 2026-12-25.

### CaT

**Turn each hard limit, such as torque, into a chance that the training run ends, in place of one more penalty to tune.** Use it when your policy walks but overloads its motors, and tuning the penalties takes days. **Care:** Limits are kept nearly always, not always. On the real course, motion-capture cameras told the robot where the ground was.

Read first. *CaT: Constraints as Terminations for Legged Locomotion Reinforcement Learning*, Elliot Chane-Sane and others, LAAS-CNRS, 2024. [Paper](https://arxiv.org/abs/2403.18765), [code](https://github.com/Gepetto/constraints-as-terminations) (MIT), [site](https://constraints-as-terminations.github.io). Shown in simulation and on a real robot. In this wiki: [ODRI Solo-8, Solo-12 and Bolt](../robots/odri-solo.md). Checked on 2026-12-25.

### Battery-limited walking

**Punish the temperature that each motor is heading for, worked out from torque and speed, and the walk lowers and spreads its heat by itself.** Use it when a legged robot stops because one motor is hot while the battery is still half full. **Care:** Shown on one type, a Unitree Go2: 174 minutes in place of 19 with 5 kg. Needs a heat model, fitted here from two runs of over four hours.

*From Temperature-Limited to Battery-Limited Legged Locomotion*, Raphaël Ségas and others, Woven by Toyota, 2026. [Paper](https://arxiv.org/abs/2611.22231). Shown in simulation and on a real robot. In this wiki: [Unitree Go1 and Go2](../robots/unitree-go2.md), [Motor heat](../concepts/motor-heat.md). Checked on 2026-12-30.

### BeyondMimic

**Follow recorded human motion with one small set of rewards, and get motor inertia and delay right before you randomise anything.** Use it when a humanoid should dance, run or jump like a person. **Care:** An added delay of 10 ms made it fail in two of three tries. Its own code is retired; mjlab carries it on.

*BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion*, Qiayuan Liao and others, UC Berkeley, 2025. [Paper](https://arxiv.org/abs/2508.08241), [code](https://github.com/HybridRobotics/whole_body_tracking) (MIT), [site](https://beyondmimic.github.io). Shown in simulation and on a real robot. In this wiki: [Unitree G1](../robots/unitree-g1.md), [mjlab](../robot-learning/frameworks/mjlab.md). Checked on 2026-12-25.

### GMR

**Clean the recorded motion before you train: no foot under the floor, no body part inside another, no sudden jumps.** Use it when a policy fails on one motion again and again, while others work. **Care:** Compared in two simulators for one robot, the Unitree G1. Many easy motions worked with every tool.

*Retargeting Matters: General Motion Retargeting for Humanoid Motion Tracking*, João Pedro Araújo and others, Stanford, 2025. [Paper](https://arxiv.org/abs/2510.02252), [code](https://github.com/YanjieZe/GMR) (MIT), [site](https://jaraujo98.github.io/retargeting_matters). Shown only in simulation. In this wiki: [Unitree G1](../robots/unitree-g1.md), [mjlab](../robot-learning/frameworks/mjlab.md). Checked on 2026-12-25.

### Robot soccer

**Train getting up and playing apart, merge both into one policy, and punish torque in the knees so that the gears survive.** Use it when a small humanoid with servos must do several things without a program that switches between them. **Care:** Motion-capture cameras found robot and ball. The robot behaved differently as its battery ran down, after 5 to 10 minutes.

*Learning Agile Soccer Skills for a Bipedal Robot with Deep Reinforcement Learning*, Tuomas Haarnoja and others, Google DeepMind, 2023. [Paper](https://arxiv.org/abs/2304.13653), [site](https://sites.google.com/view/op3-soccer). Shown in simulation and on a real robot. In this wiki: [ROBOTIS OP3](../robots/robotis-op3.md). Checked on 2026-12-25.

### Walk These Ways

**Train one policy with knobs for step rate, body height and gait, and turn them on the real robot until it copes with new ground.** Use it when the ground outside differs from the one you trained on, and you do not want to train again. **Care:** A person must turn the knobs. The robot sprints a little slower on flat ground than one trained only for that.

*Walk These Ways: Tuning Robot Control for Generalization with Multiplicity of Behavior*, Gabriel B. Margolis and Pulkit Agrawal, MIT, 2022. [Paper](https://arxiv.org/abs/2212.03238), [code](https://github.com/Improbable-AI/walk-these-ways) (MIT), [site](https://gmargo11.github.io/walk-these-ways). Shown in simulation and on a real robot. Checked on 2026-12-25.

### A Walk in the Park

**Let the real robot learn by itself: keep its joints in a small range around standing, and train after every step on a laptop beside it.** Use it when you have a sturdy robot and no simulation that you trust. **Care:** It learned in about 20 minutes, but needs a ready policy that stands it up after a fall. A low-pass filter slowed learning down.

*A Walk in the Park: Learning to Walk in 20 Minutes With Model-Free Reinforcement Learning*, Laura Smith and others, UC Berkeley, 2022. [Paper](https://arxiv.org/abs/2208.07860), [code](https://github.com/ikostrikov/walk_in_the_park) (MIT). Shown in simulation and on a real robot. In this wiki: [Unitree A1, Aliengo and Laikago](../robots/unitree-a1.md). Checked on 2026-12-25.

### RMA

**Train a second small network to guess load, friction and ground from the last motions, and run it beside the walking policy.** Use it when the robot meets loads and floors that you cannot measure beforehand. **Care:** The robot sees nothing: it sometimes fell on stairs downwards and when rocks blocked several legs.

*RMA: Rapid Motor Adaptation for Legged Robots*, Ashish Kumar and others, UC Berkeley, 2021. [Paper](https://arxiv.org/abs/2107.04034), [code](https://github.com/antonilo/rl_locomotion) (GPL-3.0), [site](https://ashish-kmr.github.io/rma-legged-robots). Shown in simulation and on a real robot. In this wiki: [Unitree A1, Aliengo and Laikago](../robots/unitree-a1.md). Checked on 2026-12-25.

### Periodic gait rewards

**Give each foot a clock and reward it for being in the air or on the ground at its time: walking, hopping and skipping come out.** Use it when you want a certain gait on two legs and have no recorded motion. **Care:** One policy took 24 to 36 hours to train. A policy for all gaits at once tended to stutter where it should hop.

*Sim-to-Real Learning of All Common Bipedal Gaits via Periodic Reward Composition*, Jonah Siekmann and others, Oregon State University, 2020. [Paper](https://arxiv.org/abs/2011.01387). Shown in simulation and on a real robot. In this wiki: [Agility Robotics Cassie](../robots/cassie.md). Checked on 2026-12-25.

### Mini Cheetah control

**Plan the foot forces with a simple model of the body, and let a fast controller for all joints follow the forces, not the positions.** Use it when you want fast running that you can calculate and explain, without learning. **Care:** It ran at up to 3.7 m/s and fell just above that. The legs must be able to set torque.

*Highly Dynamic Quadruped Locomotion via Whole-Body Impulse Control and Model Predictive Control*, Donghyun Kim and others, MIT, 2019. [Paper](https://arxiv.org/abs/1909.06586), [code](https://github.com/mit-biomimetics/Cheetah-Software) (MIT). Shown on a real robot. In this wiki: [MIT Mini Cheetah](../robots/mini-cheetah.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **Rewards by hand or recorded motion?** Learning to Walk in Minutes and the periodic rewards need no recording. The team of Newly built humanoid
  found that a short recording saves the tuning [1]. For running or dancing the recording wins [2].
- **Twenty minutes, twice.** One paper needs about 20 minutes on a graphics card for thousands of robots [3], another 20 minutes on one real robot with a
  laptop beside it [4]. The second needs no simulator at all, but the robot learned each kind of ground anew.
- **How much to randomise?** RMA varies much and lets the robot find out [5]. The two newest say: measure, copy, and vary only the rest [1][2].
  The price of varying too much was small in the one test that measured it, 0.017 m/s [1]. More on this under [Sim-to-Real](sim-to-real.md).
- **A filter is not free.** Smoothing the commands is common, and it slowed down learning on the real robot [4].
- **Learning is not the only way.** The Mini Cheetah ran at 3.7 m/s with calculated forces in 2019 [6]. You need a good model and motors that can set torque.

## Sources

1. [What Matters for Sim-to-Real Locomotion on Your Newly Built Humanoid](https://arxiv.org/html/2612.03747), sections IV and V, accessed 2026-12-25
2. [BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion](https://arxiv.org/html/2508.08241), results, discussion and methods, accessed 2026-12-25
3. [Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning](https://arxiv.org/html/2109.11978), abstract and section 4, accessed 2026-12-25
4. [A Walk in the Park: Learning to Walk in 20 Minutes With Model-Free Reinforcement Learning](https://arxiv.org/html/2208.07860), sections V and VI, accessed 2026-12-25
5. [RMA: Rapid Motor Adaptation for Legged Robots](https://arxiv.org/html/2107.04034), sections IV and V, accessed 2026-12-25
6. [Highly Dynamic Quadruped Locomotion via Whole-Body Impulse Control and Model Predictive Control](https://arxiv.org/html/1909.06586), section VI, accessed 2026-12-25
