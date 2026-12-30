---
type: paper-topic
name: Small Walkers
summary: "Whether a small, cheap robot can learn to walk, and what it takes: measure one servo, train with its delay, run the network on a microcontroller, or let the robot learn on the floor."
tags: [sim-to-real, low-cost, edge-ai, esp32]
keywords: [quadruped, robot-dog, small-robot, hobby-servo, bus-servo, reinforcement-learning, delay, lstm, on-robot-learning, crossq, drop-test, gears, xl330, ant, locomotion]
picks: [around-the-world, cheap-dog-delay, q8bot]
evidence: researched
last_verified: 2026-12-30
---

# Small Walkers

Robots of a few hundred grams with servos at $8 to $30. **Yes, they learn to walk,** in simulation or on the floor. What stands in the way is seldom the learning method: it is the servo, its delay, its gears and a plug that shakes loose.

## Try this first

1. **Measure one servo in a leg** before you train. Around the World did it on a stand, with steps and a sine: the error of the simulated joint fell from 0.49 rad to 0.03 [1]. With an STS3215 look at [its limit of acceleration](../components/motors/feetech-sts3215.md#in-a-walking-robot) first.
2. **Give the network its past.** Three past steps of joint angles did for one robot [1], a network with memory for another whose servos answer after 76 ms [2]. Leave out the speed of the joints when you only get it as a difference of angles.
3. **Build it so that it can be mended.** Q8bot's gears broke in falls, and a servo is changed in two minutes [3]. Buy spare gears with the servos.
4. **No simulator?** Let it learn on the floor, with a cable for the power, torque at half and a camera above [4].

The steps in order are in [Train a robot to walk or balance](../guides/train-a-robot-to-walk-or-balance.md), the parts in [Choose the joints of a small walking robot](../guides/choose-the-joints-of-a-small-walking-robot.md). Papers on larger robots stand under [Walking](walking.md), on measuring under
[Sim-to-Real](sim-to-real.md); there is also [the dog whose joints take 240 ms to read](sim-to-real.md#latency-of-cheap-servos).

<!-- index:start -->
## The papers

### Around the World

**Fit stiffness, damping, friction and rotor inertia on one leg in a stand, train with that, and run a network of 128 by 128 on an ESP32-S3: it takes 0.6 ms.** Use it when a walking policy must fit on a microcontroller, without a computer on board. **Care:** One robot, indoors, at 0.15 m/s. Six of 30 drops failed: servo cut-out, loose battery contact, a slipped belt.

Read first. *Around the World: Unified Learned Locomotion on a 270 g Continuous-Rotation Quadruped*, Arturo Flores Alvarez and others, UCLA, 2026. [Paper](https://arxiv.org/abs/2610.02728), [site](https://submissionreview.github.io/around-the-world/). Shown in simulation and on a real robot. In this wiki: [Q8bot and MiNI-Q](../robots/q8bot.md), [Espressif ESP32-S3](../components/microcontrollers/espressif-esp32-s3.md), [ROBOTIS Dynamixel X series](../components/motors/robotis-dynamixel-x.md), [Choose the brain of a small walking robot](../guides/choose-the-brain-of-a-small-walking-robot.md). Checked on 2026-12-30.

### Delay on a cheap dog

**When your servos answer late, train with that delay and a network that remembers; on the robot let a small model of each servo say where the joint is.** Use it when a small robot with slow position servos walks in simulation and stumbles on the floor. **Care:** One robot, with no table of speeds or falls. The plain network it was compared with saw one step only, not a history.

Read first. *Reinforcement Learning on Cost-Constrained Quadrupedal Hardware*, Javier C. Weddington and others, Stanford, 2026. [Paper](https://arxiv.org/abs/2607.26434), [code](https://github.com/baccuslab/SpotDMouse) (no licence, so ask before you use it). Shown in simulation and on a real robot. In this wiki: [Mini Pupper 2 and 4](../robots/mini-pupper.md), [Delay from the policy to the motor](../concepts/delay-from-policy-to-motor.md). Checked on 2026-12-30.

### Q8bot

**Plug the servos straight into one circuit board that is also the spine: no cable can break, and people built the robot from a PDF in under an hour.** Use it when many people shall build and mend the same small robot, in a class or a swarm. **Care:** Its walk is played back without feedback, so it does not answer a push. Gears broke in drops from 75 cm with the torque on.

Read first. *Design of Q8bot: A Miniature, Low-Cost, Dynamic Quadruped Built with Zero Wires*, Yufeng Wu and Dennis Hong, UCLA, 2025. [Paper](https://arxiv.org/abs/2508.01149), [code](https://github.com/EricYufengWu/q8bot) (MIT), [drawings and parts](https://github.com/EricYufengWu/q8bot) (MIT). Shown on a real robot. In this wiki: [Q8bot and MiNI-Q](../robots/q8bot.md). Checked on 2026-12-30.

### Actuator Reality Shaping

**Turn it round: give each servo a controller of your own that makes it move like the simple motor in the simulator, and train on that.** Use it when your servos let you set the current, and you swap them often or use several kinds. **Care:** Shown on large Dynamixels at 500 Hz: an arm, a wheeled-legged robot, a humanoid. On no small robot. A rough inertia and torque constant are needed.

*Actuator Reality Shaping for Zero-Shot Sim-to-Real Robot Learning*, Satoshi Yamamori and others, Kyoto University and ATR, 2026. [Paper](https://arxiv.org/abs/2607.02205), [site](https://syamamori.github.io/ActuatorRealityShaping.github.io/). Shown in simulation and on a real robot. In this wiki: [ROBOTIS Dynamixel Y and P series](../components/motors/robotis-dynamixel-y-p.md). Checked on 2026-12-30.

### The Open Ant

**Feed a robot that learns for hours from the mains through screwed terminals: a plug that shakes loose looks like a fault of the bus.** Use it when a robot shall learn on the floor for an hour or more. **Care:** $2,200 with metal gears. In the $500 version a motor that was held blocked shut down at 72 °C after 30 minutes.

*The Open Ant: A Robot Platform for Reinforcement Learning Research*, Elena Sorina Lupu and others, 2026. [Paper](https://arxiv.org/abs/2607.18488). Shown in simulation and on a real robot. In this wiki: [ROBOTIS Dynamixel X series](../components/motors/robotis-dynamixel-x.md), [RealAnt and The Open Ant](../robots/realant.md). Checked on 2026-12-30.

### Directional walking on hobby servos

**Learn on the floor without a simulator: give a new random heading at each restart, so the robot learns to turn and stays on its stage.** Use it when a cheap robot has no simulation and you can film it from above. **Care:** Motion-capture cameras gave place and heading. 300,000 steps for each run. It follows headings; no speed is given.

*Training Directional Locomotion for Quadrupedal Low-Cost Robotic Systems via Deep Reinforcement Learning*, Peter Böhm and others, University of Queensland, 2025. [Paper](https://arxiv.org/abs/2503.11059). Shown on a real robot. In this wiki: [Hobby PWM servos](../components/motors/pwm-servo.md). Checked on 2026-12-30.

### Gait in Eight

**Learn walking on the robot itself with CrossQ, which updates so little that a laptop without an NVIDIA card keeps up at 40 Hz.** Use it when you have a sturdy legged robot, a laptop and an hour, and no simulation that you trust. **Care:** Shown on a dog of 12 kg. Eight minutes of data took 17 to 33 on the clock, with 6 to 43 falls. The speed estimate limits it.

*Gait in Eight: Efficient On-Robot Learning for Omnidirectional Quadruped Locomotion*, Nico Bohlinger and others, TU Darmstadt, 2025. [Paper](https://arxiv.org/abs/2503.08375), [site](https://nico-bohlinger.github.io/gait_in_eight_website). Shown in simulation and on a real robot. Checked on 2026-12-30.

### RealAnt

**Build a robot that learns by trying from servos with a torque limit and a thermometer, halve their torque, and keep it light with short legs.** Use it when a robot shall learn by trying on the floor and you have a few hundred euros. **Care:** Walks at 4 to 6.5 cm/s after 10 minutes of data. Needs a camera above, a tag, and a hand to put it back.

*RealAnt: An Open-Source Low-Cost Quadruped for Education and Research in Real-World Reinforcement Learning*, Rinu Boney and others, Aalto University, 2020. [Paper](https://arxiv.org/abs/2011.03085), [code](https://github.com/AaltoVision/realant-rl) (MIT). Shown in simulation and on a real robot. In this wiki: [RealAnt and The Open Ant](../robots/realant.md), [Older Dynamixel servos: AX, MX and XL-320](../components/motors/robotis-dynamixel-ax-mx.md). Checked on 2026-12-30.
<!-- index:end -->

## Where they agree, and where not

- **They agree on the servo.** Each team that trained in simulation first measured its own, and none could use the data sheet alone [1][2]. The team of Actuator Reality Shaping turns it round and changes the real joint in place of the simulated one [5]. That needs servos that take a current.
- **Does the network need memory?** In one paper only the network with memory learned to walk without a trick, and a plain one needed more than six numbers tuned by hand on the robot [2]. But that plain network saw one moment only. Around the World's plain network sees three and walks [1]. How late its servos answer the authors do not say.
- **Angles that are read badly are worse than none.** Above a noise of about 0.2 rad the walk was better when the network got no angles at all, and joint speeds worked out from angles were far above that [2]. Around the World leaves the speeds out as well [1].
- **Simulation or floor?** From simulation came 0.15 m/s with a measured error of 0.04 [1]. On the floor small robots came to 0.02 to 0.065 m/s after ten minutes to an hour [4][6], and needed a person beside them. A strong dog of 12 kg reached 0.85 m/s on the floor in 25 minutes, with 15 falls [7]: a small one's gears would not bear that.
- **The best policy in simulation is not the best on the robot.** Of ten policies of the Open Ant the first in simulation was the sixth on the floor [6]. Try several.

## Sources

1. [Around the World: Unified Learned Locomotion on a 270 g Continuous-Rotation Quadruped](https://arxiv.org/html/2610.02728), sections III to VI and table V, accessed 2026-12-30
2. [Reinforcement Learning on Cost-Constrained Quadrupedal Hardware](https://arxiv.org/html/2607.26434), sections II and III, table I, accessed 2026-12-30
3. [Design of Q8bot](https://arxiv.org/html/2508.01149), section III, accessed 2026-12-30
4. [RealAnt](https://arxiv.org/html/2011.03085), sections III and V, accessed 2026-12-30
5. [Actuator Reality Shaping for Zero-Shot Sim-to-Real Robot Learning](https://arxiv.org/html/2607.02205), sections 4 to 7, accessed 2026-12-30
6. [The Open Ant](https://arxiv.org/html/2607.18488), sections 5 and 6, accessed 2026-12-30
7. [Gait in Eight](https://arxiv.org/html/2503.08375), section IV and table II, accessed 2026-12-30
