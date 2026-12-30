---
type: paper-topic
name: Sim-to-Real
summary: "How a policy from the simulator works on the robot: measure delay, friction and motors, fit the simulator to a short recording, and randomise only the rest."
tags: [sim-to-real, isaac-sim, mujoco, torque-control, calibration]
keywords: [system-identification, domain-randomization, latency, delay, friction, actuator-model, servo, armature, reinforcement-learning, reality-gap, residual, reward-design]
picks: [pace, servo-friction-models, delay-randomization]
evidence: researched
last_verified: 2026-12-30
---

# Sim-to-Real

A policy fails on the robot because the simulator is wrong about something. These papers say what it is most often: the motor, its friction and the
delay, and not the shape of the robot. The steps are in the skill [sim-to-real](../../skills/sim-to-real/SKILL.md).

## Try this first

1. **Measure the delay** from the policy to the motor and back, and the time to read all joints. On cheap servos this alone can decide what is possible: [work it out](../concepts/how-fast-a-bus-is.md).
2. **Fit the motors.** With torque control: PACE, 20 seconds of motion in the air and the encoders. With hobby servos: the servo friction models, a
   weight on an arm and an open program. Rhoban's BAM has ready values for the STS3215 with 7.4 and 12 V, the XL330 and others, and comes from PyPI as `better-actuator-models` [8].
3. **Then randomise,** a little around what you measured, and the delay well beyond it.

<!-- index:start -->
## The papers

### PACE

**Hang the robot up, let it move its legs for 20 seconds, and let a search fit inertia, damping, friction and delay to the encoder log.** Use it when your legged robot has torque control but no torque sensors. **Care:** The search takes 10 to 24 hours on one graphics card. Heat and wear change the values, and so does another mode of the motor driver.

Read first. *Towards bridging the gap: Systematic sim-to-real transfer for diverse legged robots*, Filip Bjelonic and others, ETH Zurich, 2025. [Paper](https://arxiv.org/abs/2509.06342), [code](https://github.com/leggedrobotics/pace-sim2real) (Apache-2.0). Shown in simulation and on a real robot. In this wiki: [ANYmal B, C, D and X](../robots/anymal.md). Checked on 2026-12-25.

### Servo friction models

**Swing a weight on your servo, record it, and fit a friction model that grows with the load in place of the simulator's simple one.** Use it when you simulate a robot with servos and it moves differently from the real one. **Care:** On an arm with two Dynamixel servos the error fell to less than half. Heat is left out, and the richest model did not help more.

Read first. *Extended Friction Models for the Physics Simulation of Servo Actuators*, Marc Duclusaud and others, University of Bordeaux, 2024. [Paper](https://arxiv.org/abs/2410.08650), [code](https://github.com/Rhoban/bam) (Apache-2.0). Shown in simulation and on a real robot. In this wiki: [Open Duck Mini v2](../robots/open-duck-mini.md). Checked on 2026-12-25.

### Delay randomization

**Measure the delay from policy to motor, then train with random delays well beyond it; the usual 0 to 20 ms add little.** Use it when a policy works in simulation and shakes or falls on the robot. **Care:** Tested in simulation only, on five motions of one humanoid. The hardest dance became weaker against pushes and loads.

Read first. *Delay Randomization Widens the Delay Margin of Learned Humanoid Motion Trackers*, Shaoqin Li and Yi Sun, City College of New York, 2026. [Paper](https://arxiv.org/abs/2610.32277). Shown only in simulation. In this wiki: [mjlab](../robot-learning/frameworks/mjlab.md). Checked on 2026-12-25.

### Latency of cheap servos

**Time one reading of a servo before you plan the control loop: on this robot dog, twelve joints took 240 ms and the loop had 50 ms.** Use it when you want to run a learned policy on a robot with bus servos. **Care:** The delay is that of a helper chip that asks one servo at a time. A better model halved the error on the bench, but 36 test walks were no better.

*Diagnosing and Characterizing Actuator Latency and Estimation Mismatch in Low-Cost Servo-Actuated Quadruped Locomotion*, Chaitanya Parate and others, MIT World Peace University, Pune, 2026. [Paper](https://arxiv.org/abs/2612.01882). Shown in simulation and on a real robot. Checked on 2026-12-25.

### Computed torque on any chain

**Let the arm move on its own for a while, learn which power each motion took, and send that power in advance beside the usual correction.** Use it when your cheap arm lags behind its path and the servos have a PWM or current mode. **Care:** Shown on an SO-101 with the gripper fixed. Each arm needs its own recordings, and PWM mode takes away the servo's own position loop.

*Computed Torque Controls Any Chain Through Implicit Force-Sensorless Actuation Models*, Da Long and others, University of British Columbia and MIT, 2026. [Paper](https://arxiv.org/abs/2612.23672). Shown on a real robot. In this wiki: [Why a servo arm sags](../concepts/why-a-servo-arm-sags.md), [SO-101](../robots/so-101.md). Checked on 2026-12-27.

### Static friction

**Compare the friction at rest of a joint with its strongest torque before you buy it, and put that friction into the training.** Use it when joints are sealed or highly geared, and the robot hardly moves its legs. **Care:** One six-legged robot of 32 kg. With this friction the training fails at first; the authors describe a trick against it.

*Impact of Static Friction on Sim2Real in Robotic Reinforcement Learning*, Xiaoyi Hu and others, Lenovo Research, 2025. [Paper](https://arxiv.org/abs/2503.01255). Shown in simulation and on a real robot. Checked on 2026-12-25.

### SPI-Active

**Let a search choose the motions that show mass and motor limits best, record those, and fit the simulator to them.** Use it when a bought robot does not tell you its true mass, inertia or motor limits. **Care:** Choosing the motions was shown on a four-legged robot. The humanoid got only the first, simpler step.

*Sampling-Based System Identification with Active Exploration for Legged Robot Sim2Real Learning*, Nikhil Sobanbabu and others, Carnegie Mellon University, 2025. [Paper](https://arxiv.org/abs/2505.14266), [code](https://github.com/LeCAR-Lab/SPI-Active) (MIT), [site](https://lecar-lab.github.io/spi-active_/). Shown in simulation and on a real robot. In this wiki: [Unitree Go1 and Go2](../robots/unitree-go2.md), [Unitree G1](../robots/unitree-g1.md). Checked on 2026-12-25.

### ASAP

**Replay real runs in the simulator, learn a small correction for the difference, and train the policy again with it.** Use it when one fast motion still goes wrong on the robot after the simulator is tuned. **Care:** It needs motion-capture cameras, and two robots broke while recording. On the real robot only the ankles were corrected.

*ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills*, Tairan He and others, Carnegie Mellon University and NVIDIA, 2025. [Paper](https://arxiv.org/abs/2502.01143), [code](https://github.com/LeCAR-Lab/ASAP) (MIT), [site](https://agile.human2humanoid.com). Shown in simulation and on a real robot. In this wiki: [Unitree G1](../robots/unitree-g1.md). Checked on 2026-12-25.

### DrEureka

**Give a language model the task, the simulator's code and a safety instruction, and let it write the reward and the ranges to randomise.** Use it when an AI agent sets up your training and you do not know good values. **Care:** Without the safety instruction the robot fell on its face at the start line. The policies use no camera.

*DrEureka: Language Model Guided Sim-To-Real Transfer*, Yecheng Jason Ma and others, University of Pennsylvania, 2024. [Paper](https://arxiv.org/abs/2406.01967), [code](https://github.com/eureka-research/DrEureka) (MIT), [site](https://eureka-research.github.io/dr-eureka). Shown in simulation and on a real robot. In this wiki: [LEAP Hand](../robots/leap-hand.md). Checked on 2026-12-25.

### IndustReal

**Do not trust a success in which parts sank into each other in the simulator, and on the robot add up small steps to beat friction.** Use it when you train plugging or gear assembly in simulation. **Care:** Parts still slipped in the gripper and got stuck. The code is for non-commercial use only.

*IndustReal: Transferring Contact-Rich Assembly Tasks from Simulation to Reality*, Bingjie Tang and others, NVIDIA and University of Southern California, 2023. [Paper](https://arxiv.org/abs/2305.17110), [code](https://github.com/NVlabs/industreallib) (NVIDIA License, non-commercial). Shown in simulation and on a real robot. In this wiki: [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md). Checked on 2026-12-25.

### Actuator network

**Record the commands and the torque of your motor, train a small network on them, and use it in the simulator as the motor.** Use it when the motor or its spring is too complex for a formula, and you can measure its torque. **Care:** You need torque sensors for the recording. In PACE, a later paper of the same lab, encoders alone did as well.

*Learning agile and dynamic motor skills for legged robots*, Jemin Hwangbo and others, ETH Zurich, 2019. [Paper](https://arxiv.org/abs/1901.08652), [code](https://github.com/junja94/anymal_science_robotics_supplementary) (no licence, so ask before you use it). Shown in simulation and on a real robot. In this wiki: [ANYmal B, C, D and X](../robots/anymal.md). Checked on 2026-12-25.

### Domain randomization

**Vary colours, textures, light and camera place in the simulator so widely that the real picture is only one more variant.** Use it when a camera network must find objects and you have no labelled real pictures. **Care:** Fewer than 1,000 textures made it clearly worse. Shown for simple shapes on a table, not for work with much contact.

*Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World*, Josh Tobin and others, OpenAI and UC Berkeley, 2017. [Paper](https://arxiv.org/abs/1703.06907). Shown in simulation and on a real robot. In this wiki: [Fetch Robotics Fetch and Freight](../robots/fetch.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **They agree that the motor matters most.** Five of the papers here model only the joints. Friction that grows with the load [1] and friction
  at rest [2] are the parts that simulators leave out.
- **Measure or randomise?** PACE carries policies over without varying the dynamics at all [3]. Domain randomization varies everything, but it was
  made for pictures, where nothing can be measured [4]. Use each for its own job.
- **How much delay is too much?** The team of [BeyondMimic](walking.md#beyondmimic) saw failures from 5 ms of extra delay [5]. Another team trained
  with the same recipe, and its policies stood 20 to 30 ms, in simulation only [6]. Other motions and another robot can explain part of it. So measure your own limit: it takes one buffer.
- **A network for the motor or a formula?** The actuator network made ANYmal walk. On a robot of another maker it worked on flat ground and failed on stairs [2], and
  PACE reached the same quality with a formula and less data [3].
- **A better model is not always a better walk.** On a cheap robot dog a model with half the error gave no gain in 36 walks [7]. There the
  servos were held at their own limits, so look for these first.
- **A joint that is better than the simulated one is a fault too.** On [mcdog](../robots/mcdog.md) a controller that followed its orders more closely made the robot shake, because the policy had learned on a slower joint. The controller that behaved like the simulator walked best [9]. Robot and simulator need the same joint, not the best one.
- **Small, cheap robots** have [a page of their own](small-walkers.md).

## Sources

1. [Extended Friction Models for the Physics Simulation of Servo Actuators](https://arxiv.org/html/2410.08650), sections III and VI, accessed 2026-12-25
2. [Impact of Static Friction on Sim2Real in Robotic Reinforcement Learning](https://arxiv.org/html/2503.01255), sections IV to VII, accessed 2026-12-25
3. [Towards bridging the gap: Systematic sim-to-real transfer for diverse legged robots](https://arxiv.org/html/2509.06342), abstract and sections 4 to 6, accessed 2026-12-25
4. [Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World](https://arxiv.org/html/1703.06907), sections III to V, accessed 2026-12-25
5. [BeyondMimic: From Motion Tracking to Versatile Humanoid Control via Guided Diffusion](https://arxiv.org/html/2508.08241), results, on delay, accessed 2026-12-25
6. [Delay Randomization Widens the Delay Margin of Learned Humanoid Motion Trackers](https://arxiv.org/html/2610.32277), sections 3 to 5, accessed 2026-12-25
7. [Diagnosing and Characterizing Actuator Latency and Estimation Mismatch in Low-Cost Servo-Actuated Quadruped Locomotion](https://arxiv.org/html/2612.01882), abstract and section IV, accessed 2026-12-25
8. [Rhoban: bam, the identified servos](https://bam.readthedocs.io/en/latest/usage/actuators.html) and [PyPI](https://pypi.org/project/better-actuator-models/), accessed 2026-12-30
9. [mcdog: three controllers measured](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/sim2real.md), accessed 2026-12-30
