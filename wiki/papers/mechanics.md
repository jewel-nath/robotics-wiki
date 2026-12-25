---
type: paper-topic
name: Mechanics
summary: "How to get strong, light and cheap joints and frames: printed gearboxes that last, arms that lie flat, belts, casters, and power rails that keep the computer awake."
tags: [torque-control, 3d-printed, low-cost, lift, bimanual, power-design]
keywords: [actuator, gearbox, cycloidal, planetary, quasi-direct-drive, backdrivable, timing-belt, scara, swerve, caster, sheet-metal, infill, walls, brownout, foot-contact, joint-torque]
picks: [berkeley-humanoid-lite, aharobot, printed-leg-actuators]
evidence: researched
last_verified: 2026-12-25
---

# Mechanics

A joint must be strong, light, cheap and soft enough to survive a bump, and nobody gets all four. These papers show which one their authors gave up,
and how they tested the rest.

## Try this first

- **You print your joints:** take a cycloidal gearbox as in Berkeley Humanoid Lite, and copy the test stand of the leg actuators before you build all of them.
- **You have cheap servos and need reach:** do not ask them to hold the arm up. Lay the arms flat (AhaRobot), or push them out on a telescope (Stretch).
- **You have a robot that restarts when it moves:** separate the power rails, and print the arm links with four walls (XLeRobot with onboard power).
  The walls cost only filament.

<!-- index:start -->
## The papers

### Berkeley Humanoid Lite

**Print a cycloidal gearbox around a drone motor, and build every joint of the robot from the same two sizes of it.** Use it when you want strong joints from a desktop printer, without machined gears. **Care:** One joint lifted 0.5 kg for 60 hours: about 90 % efficiency stayed, the play grew. Heat over a long time was not studied.

Read first. *Demonstrating Berkeley Humanoid Lite: An Open-source, Accessible, and Customizable 3D-printed Humanoid Robot*, Yufeng Chi and others, UC Berkeley, 2025. [Paper](https://arxiv.org/abs/2504.17249), [code](https://github.com/HybridRobotics/berkeley-humanoid-lite) (MIT), [site](https://lite.berkeley-humanoid.org). Shown on a real robot. In this wiki: [Berkeley Humanoid Lite](../robots/berkeley-humanoid-lite.md). Checked on 2026-12-25.

### AhaRobot

**Lay both arms flat, like a SCARA, and let a belt lift do the lifting; put two motors on a joint that push against each other to take out the play.** Use it when you want two arms with cheap servos that need not hold their own weight. **Care:** It weighs 51 kg and does not feel a collision. The authors say $1,000; another team could not confirm that price.

Read first. *AhaRobot: A Low-Cost Open-Source Bimanual Mobile Manipulator for Embodied AI*, Haiqin Cui and others, Tianjin University, 2025. [Paper](https://arxiv.org/abs/2503.10070), [code](https://github.com/hilookas/astra_ws) (GPL-3.0 with added terms that forbid commercial use), [drawings and parts](https://github.com/hilookas/Astra_Hardwares) (GPL-3.0 with added terms that forbid commercial use), [site](https://aha-robot.github.io). Shown on a real robot. In this wiki: [AhaRobot](../robots/aharobot.md). Checked on 2026-12-25.

### Printed leg actuators

**Print the gears and housing around a flat motor, blow air through it with two $5 fans, and test the joint on a stand before you build the robot.** Use it when you design a joint for a legged robot of about 8 to 15 kg and want to know what it really holds. **Care:** After 57 hours each joint had 13 mrad more play, with plastic dust inside. The paper gives no address for its files.

Read first. *Design and Characterization of 3D Printed, Open-Source Actuators for Legged Locomotion*, Karthik Urs and others, University of Michigan, 2022. [Paper](https://arxiv.org/abs/2202.12395). Shown on a real robot. Checked on 2026-12-25.

### XLeRobot with onboard power

**Give the motors and the computer separate power rails, cap the servo current in the firmware, and print the arm links with four walls.** Use it when the computer of a battery robot restarts when many servos start at once. **Care:** Four walls held 18.5 N before a motor stalled, two walls 11.1 N, in five tries. The bend was 2 mm for every print.

*Cutting the Cord: System Architecture for Low-Cost, GPU-Accelerated Bimanual Mobile Manipulation*, Artemis Shaw and others, 2026. [Paper](https://arxiv.org/abs/2603.09051), [code](https://github.com/Minko82/xlerobot-pro) (Apache-2.0). Shown on a real robot. In this wiki: [XLeRobot-Pro](../robots/xlerobot-pro.md), [XLeRobot](../robots/xlerobot.md). Checked on 2026-12-25.

### Olaf

**Show the controller how hot each motor is and punish it near the limit, so that a small joint protects itself.** Use it when a weak motor must hold something heavy for minutes, and you train the controller yourself. **Care:** Shown on the neck of one robot. You need a heat model of your motor. The paper links no code and no drawings.

*Olaf: Bringing an Animated Character to Life in the Physical World*, David Müller and others, Disney Research, 2025. [Paper](https://arxiv.org/abs/2512.16705). Shown on a real robot. Checked on 2026-12-25.

### MEVITA

**Order whole links as welded sheet metal from an online shop: a two-legged robot then needs only 18 different metal parts.** Use it when a leg becomes too big or too heavily loaded for printed parts. **Care:** The authors count parts and show the robot walking. They do not measure how strong the links are.

*MEVITA: Open-Source Bipedal Robot Assembled from E-Commerce Components via Sheet Metal Welding*, Kento Kawaharazuka and others, University of Tokyo, 2025. [Paper](https://arxiv.org/abs/2508.17684), [code](https://github.com/haraduka/mevita) (MIT). Shown on a real robot. Checked on 2026-12-25.

### TidyBot++

**Move the wheels of ready-made swerve modules a little off their steering axis: four such casters drive a base in any direction at once.** Use it when a base carries an arm and must step sideways at doors, drawers and tables. **Care:** One shaft must be machined. The base is hard to push by hand, because the steering has much friction.

*TidyBot++: An Open-Source Holonomic Mobile Manipulator for Robot Learning*, Jimmy Wu and others, Princeton and Stanford, 2024. [Paper](https://arxiv.org/abs/2412.10447), [code](https://github.com/jimmyyhwu/tidybot2) (MIT), [drawings and parts](https://github.com/jimmyyhwu/tidybot2-resources) (no licence, so ask before you use it), [site](https://tidybot2.github.io). Shown on a real robot. In this wiki: [Stanford TidyBot and TidyBot++](../robots/tidybot.md). Checked on 2026-12-25.

### Stretch

**Let the wheels move the hand sideways, a lift move it up, and a telescoping arm push it out: only the lift has to work against gravity.** Use it when a light and narrow robot must reach things in a home, from the floor to a shelf. **Care:** The wheels must drive for each sideways motion of the hand. A wrist and a gripper come on top of the four motors.

*The Design of Stretch: A Compact, Lightweight Mobile Manipulator for Indoor Human Environments*, Charles C. Kemp and others, Georgia Tech and Hello Robot, 2021. [Paper](https://arxiv.org/abs/2109.10892). Shown on a real robot. In this wiki: [Hello Robot Stretch](../robots/hello-robot-stretch.md). Checked on 2026-12-25.

### Blue

**Set the motors back towards the shoulder, use little gearing, and drive the joints through timing belts, so that the arm gives way when it is pushed.** Use it when you build an arm of human size that works close to people or learns by trying. **Care:** The parts of a prototype cost $3,328; a price of $5,000 needs 1,500 arms. The belts can skip, and the motors shed heat badly.

*Quasi-Direct Drive for Low-Cost Compliant Robotic Manipulation*, David V. Gealy and others, UC Berkeley, 2019. [Paper](https://arxiv.org/abs/1904.03815), [code](https://github.com/berkeleyopenarms/blue_core) (MIT), [site](https://berkeleyopenarms.github.io). Shown on a real robot. Checked on 2026-12-25.

### Stanford Doggo

**Take a cheaper motor with a 3:1 belt in place of a bigger motor without gears: more torque for nearly the same weight.** Use it when you choose the motors of a small robot that jumps or runs. **Care:** Compared with the motor of one other robot. The motor feels about three times as heavy to turn, and the belts must be tightened again.

*Stanford Doggo: An Open-Source, Quasi-Direct-Drive Quadruped*, Nathan Kau and others, Stanford, 2019. [Paper](https://arxiv.org/abs/1905.04254), [drawings and parts](https://github.com/Nate711/StanfordDoggoProject) (MIT). Shown on a real robot. In this wiki: [Stanford Doggo](../robots/stanford-doggo.md). Checked on 2026-12-25.

### ODRI Solo

**Put a small light gate behind a spring in the foot: it feels the ground after 3 ms, the motor currents alone only after 31 ms.** Use it when a leg must know at once that it has touched the ground. **Care:** Measured in drop tests of one leg. How early it switches depends on its springs, which you must choose yourself.

*An Open Torque-Controlled Modular Robot Architecture for Legged Locomotion Research*, Felix Grimminger and others, Max Planck Institute for Intelligent Systems, 2019. [Paper](https://arxiv.org/abs/1910.00093), [drawings and parts](https://github.com/open-dynamic-robot-initiative/open_robot_actuator_hardware) (BSD-3-Clause). Shown on a real robot. In this wiki: [ODRI Solo-8, Solo-12 and Bolt](../robots/odri-solo.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **Printed gears last longer than most people think.** Two teams ran them for 57 and 60 hours. Both saw the efficiency dip and come back, and the
  play grow [1][2]. Neither test was longer, and heat is still open [1].
- **How far printing goes** is disputed. The makers of MEVITA leave it for welded metal, because printed legs do not scale up [3]. The two teams
  above aim at robots of 8 to 16 kg [1][2].
- **Yield to the load, or avoid it?** Blue, Doggo and Solo choose strong motors with little gearing, so that a joint gives way. AhaRobot and
  Stretch turn the arm so that gravity does not pull on the motor at all. The second way is cheaper, but the reach comes from a lift or from the wheels [4][5].
- **Read their prices with care.** Blue costs under $5,000 only when 1,500 are made [6]. The team of the XLeRobot paper could not confirm AhaRobot's $1,000 [7].
- **Two results do not hold as the authors say it.** The abstract on the leg actuators gives 2 % less efficiency; its text says 3.5 % less for some
  hours, then almost back to the start [2]. The XLeRobot paper praises four walls for stiffness, but its table shows the same bend of 2 mm for all three
  prints. What its test does show is 67 % more load before a motor stalls [7].

## Sources

1. [Demonstrating Berkeley Humanoid Lite: An Open-source, Accessible, and Customizable 3D-printed Humanoid Robot](https://arxiv.org/html/2504.17249), sections III, IV and VI, accessed 2026-12-25
2. [Design and Characterization of 3D Printed, Open-Source Actuators for Legged Locomotion](https://arxiv.org/html/2202.12395), abstract and sections 4.5 and 5, accessed 2026-12-25
3. [MEVITA: Open-Source Bipedal Robot Assembled from E-Commerce Components via Sheet Metal Welding](https://arxiv.org/html/2508.17684), sections I and II, accessed 2026-12-25
4. [AhaRobot: A Low-Cost Open-Source Bimanual Mobile Manipulator for Embodied AI](https://arxiv.org/html/2503.10070), sections 3.1 and 7, accessed 2026-12-25
5. [The Design of Stretch: A Compact, Lightweight Mobile Manipulator for Indoor Human Environments](https://arxiv.org/html/2109.10892), section II, accessed 2026-12-25
6. [Quasi-Direct Drive for Low-Cost Compliant Robotic Manipulation](https://arxiv.org/html/1904.03815), sections I and VI, table III, accessed 2026-12-25
7. [Cutting the Cord: System Architecture for Low-Cost, GPU-Accelerated Bimanual Mobile Manipulation](https://arxiv.org/html/2603.09051), tables I and Fig. 7, section V-A, accessed 2026-12-25
