---
type: paper-topic
name: Collecting Data
summary: How a robot is taught by showing - a gripper in the hand, a small copy of the arm, a headset or a video of your hand - and how many rooms, objects and repeats are enough.
tags: [action-policy, leader-follower, low-cost]
keywords: [demonstrations, imitation-learning, teleoperation, data-collection, dataset, vr, exoskeleton, hand-held-gripper, leader-arm]
picks: [umi, gello, data-scaling-laws]
evidence: researched
last_verified: 2026-12-25
---

# Collecting Data

A policy copies what it was shown, so the way to record decides what a robot can learn. The papers here answer two questions: which
device to hold in your hand or wear, and where to spend the hours.

What each device costs and cannot do is in the guide [Choose a way to collect robot data](../guides/choose-a-way-to-collect-robot-data.md).

## Try this first

- **You have an arm:** build a leader arm for it, as in GELLO. An [SO-101](../robots/so-101.md) comes with one.
- **You have no arm, or need many places:** the hand-held gripper of UMI. For one home and one phone, the stick of Dobb-E.
- **You have several robots:** a headset, as in Open Teach. There is no leader arm to build for each.
- **In all cases:** plan rooms and objects first, and repeats last. The authors of the Data Scaling Laws reached about 90 % success in new
  rooms with 32 rooms, one object in each and 50 recordings for each [3].

<!-- index:start -->
## The papers

### UMI

**Let people record the task with a gripper in the hand and a camera on it, then put the same camera and fingers on the robot.** Use it when you need demonstrations from many places and have one robot, or none. **Care:** It finds its place by looking at the room, so white walls spoil the recording. The CAD files name no licence.

Read first. *Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots*, Cheng Chi and others, Stanford, 2024. [Paper](https://arxiv.org/abs/2402.10329), [code](https://github.com/real-stanford/universal_manipulation_interface) (MIT), [drawings and parts](https://docs.google.com/document/d/1TPYwV9sNVPAi0ZlAupDMkXZ4CA1hsZx7YDMSmcEy6EU/edit) (no licence, so ask before you use it), [site](https://umi-gripper.github.io/). Shown on a real robot. In this wiki: [UMI gripper](../robots/umi-gripper.md). Checked on 2026-12-25.

### GELLO

**Print a small copy of your arm with the same joints and cheap servos in it, and steer the real arm by moving the copy.** Use it when you own an arm and want to teach it by hand, without a second arm of the same price. **Care:** The hand feels no force from the robot. Without a spring or a rubber band the small arm sinks under its own weight.

Read first. *GELLO: A General, Low-Cost, and Intuitive Teleoperation Framework for Robot Manipulators*, Philipp Wu and others, UC Berkeley, 2023. [Paper](https://arxiv.org/abs/2309.13037), [code](https://github.com/wuphilipp/gello_software) (MIT), [drawings and parts](https://github.com/wuphilipp/gello_mechanical) (MIT), [site](https://wuphilipp.github.io/gello_site/). Shown on a real robot. In this wiki: [UFACTORY xArm and Lite 6](../robots/ufactory-xarm.md), [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md), [Universal Robots UR3, UR5, UR10 and e-Series](../robots/universal-robots.md), [Koch v1.1](../robots/koch-v1-1.md). Checked on 2026-12-25.

### Data Scaling Laws

**Record in many rooms (32 in the largest test), with another object in each, and about 50 times per room; more repeats in one room soon stop helping.** Use it when you plan a data collection and must decide where the hours go. **Care:** Shown for one task per policy, with the UMI gripper. The authors expect that fine work needs more than 50.

Read first. *Data Scaling Laws in Imitation Learning for Robotic Manipulation*, Fanqi Lin and others, Tsinghua University, 2024. [Paper](https://arxiv.org/abs/2410.18647), [code](https://github.com/Fanqi-Lin/Data-Scaling-Laws) (MIT), [site](https://data-scaling-laws.github.io/). Shown on a real robot. In this wiki: [UMI gripper](../robots/umi-gripper.md), [Diffusion Policy](../robot-learning/policies/diffusion-policy.md). Checked on 2026-12-25.

### Force feedback from motor current

**Read the current of the working arm's servos and let the leader arm resist above a threshold: a sense of touch without a sensor.** Use it when you steer a cheap arm and want to feel when it hits something. **Care:** The arm's own weight feels like contact: 20 % false alarms. Nobody was tested without the feedback, so its share is unknown.

*Sensorless Bilateral Force Feedback for Low-Cost Scaled Teleoperation*, Leonardo Camacho Peláez, University of Edinburgh, 2026. [Paper](https://arxiv.org/abs/2612.37569), [code](https://github.com/theCampel/sensorless-bilateral-teleop) (MIT), [site](https://leocamacho.co/teleop). Shown on a real robot. Checked on 2026-12-25.

### Fisheye wrist cameras

**Use a fisheye lens on the wrist, and scale the training pictures at random so that the policy also works with another lens.** Use it when the wrist camera is the only one, and the policy must work in new rooms. **Care:** It helps where the room has much to see; plain walls give little. Three real tasks on one arm.

*Rethinking Camera Choice: An Empirical Study on Fisheye Camera Properties in Robotic Manipulation*, Han Xue and others, Shanghai Jiao Tong University, 2026. [Paper](https://arxiv.org/abs/2603.02139), [site](https://robo-fisheye.github.io). Shown in simulation and on a real robot. Checked on 2026-12-25.

### AirExo-2

**Wear a copy of the robot's arms while you do the task, and paint the robot into the pictures before you train.** Use it when you want whole-arm recordings and the robot is busy or far away. **Care:** A little worse than recordings with the real robot. Code and drawings are not for commercial use.

*AirExo-2: Scaling up Generalizable Robotic Imitation Learning with Low-Cost Exoskeletons*, Hongjie Fang and others, Shanghai Jiao Tong University, 2025. [Paper](https://arxiv.org/abs/2503.03081), [code](https://github.com/AirExo/AirExo-2) (CC-BY-NC-SA-4.0), [drawings and parts](https://github.com/AirExo/AirExo-2/tree/main/assets/models/AirExo-2) (CC-BY-NC-SA-4.0), [site](https://airexo.tech/airexo2/). Shown on a real robot. In this wiki: [AirExo-2](../robots/airexo-2.md). Checked on 2026-12-25.

### FACTR

**Let the leader arm push back, and blur the camera pictures early in the training, so that the policy learns to use force.** Use it when a task has much contact and the policy ignores the force that you give it. **Care:** The working arms must measure the torque in each joint, as a Franka does. The authors name its precision as a limit.

*FACTR: Force-Attending Curriculum Training for Contact-Rich Policy Learning*, Jason Jingzhou Liu and others, Carnegie Mellon University, 2025. [Paper](https://arxiv.org/abs/2502.17432), [code](https://github.com/RaindragonD/factr) (Apache-2.0), [drawings and parts](https://github.com/JasonJZLiu/FACTR_Hardware) (Apache-2.0), [site](https://jasonjzliu.com/factr/). Shown on a real robot. In this wiki: [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md). Checked on 2026-12-25.

### Phantom

**Film your own hand, remove it from the video and draw the robot's arm in its place: no robot is needed to collect.** Use it when you have a depth camera and people, but little time on the robot. **Care:** The hand tracker fails when fingers are hidden. It is for pinching with two fingers and for slow tasks.

*Phantom: Training Robots Without Robots Using Only Human Videos*, Marion Lepert and others, Stanford, 2025. [Paper](https://arxiv.org/abs/2503.00779), [code](https://github.com/MarionLepert/phantom) (MIT), [site](https://phantom-human-videos.github.io). Shown on a real robot. Checked on 2026-12-25.

### Mobile ALOHA

**Mix your few new recordings half and half with old ones from a table, even of other tasks: you then need fewer new ones.** Use it when a robot with the same arms gets a new job and you have little data. **Care:** It clearly helped in five of seven tasks. The robot is 90 cm wide, and its arms hardly reach low cupboards.

*Mobile ALOHA: Learning Bimanual Mobile Manipulation with Low-Cost Whole-Body Teleoperation*, Zipeng Fu and others, Stanford, 2024. [Paper](https://arxiv.org/abs/2401.02117), [code](https://github.com/MarkFzp/mobile-aloha) (MIT), [site](https://mobile-aloha.github.io). Shown on a real robot. In this wiki: [Mobile ALOHA](../robots/mobile-aloha.md). Checked on 2026-12-25.

### Open Teach

**Steer the arm or hand with your bare hands in a $499 headset, through which you also see the robot itself.** Use it when you have several different robots and do not want to build a leader arm for each. **Care:** Hidden fingers confuse the tracking. New users did 76 % as well as an expert and took more than twice the time.

*OPEN TEACH: A Versatile Teleoperation System for Robotic Manipulation*, Aadhithya Iyer and others, New York University, 2024. [Paper](https://arxiv.org/abs/2403.07870), [code](https://github.com/aadhithya14/Open-Teach) (MIT), [site](https://open-teach.github.io). Shown on a real robot. In this wiki: [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md), [UFACTORY xArm and Lite 6](../robots/ufactory-xarm.md), [Allegro Hand](../robots/allegro-hand.md), [Hello Robot Stretch](../robots/hello-robot-stretch.md). Checked on 2026-12-25.

### ALOHA

**Pair each working arm with a smaller arm of the same joints, hold that in your hand, and copy the joint angles directly.** Use it when you want to teach fine work with two hands. **Care:** The whole set cost under $20,000. Threading a cable tie worked in only 20 % of the tries, a battery in 96 %.

*Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware*, Tony Z. Zhao and others, Stanford, 2023. [Paper](https://arxiv.org/abs/2304.13705), [code](https://github.com/tonyzhaozh/aloha) (MIT), [site](https://tonyzhaozh.github.io/aloha/). Shown on a real robot. In this wiki: [ALOHA and ALOHA 2](../robots/aloha.md), [ACT](../robot-learning/policies/act.md). Checked on 2026-12-25.

### Dobb-E

**Record a task for five minutes in the home itself, with a phone on a $25 grabber stick, and start from a model trained in other homes.** Use it when the robot must work in one certain home, and soon. **Care:** Mirrors and shiny things spoil the phone's depth picture. Simple tasks worked nearly always, placing with turns in all directions in 56 %.

*On Bringing Robots Home*, Nur Muhammad Mahi Shafiullah and others, New York University, 2023. [Paper](https://arxiv.org/abs/2311.16098), [code](https://github.com/notmahi/dobb-e) (MIT), [site](https://dobb-e.com). Shown on a real robot. In this wiki: [Hello Robot Stretch](../robots/hello-robot-stretch.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **Easy to use beats exact.** With 12 people who had never steered a robot, GELLO's authors counted 92 % success over five tasks, against 72 %
  with a VR controller and 63 % with a 3D mouse [2]. UMI's authors measured more than three times the speed of a 3D mouse, in one task with a cup [1].
- **With or without the robot?** A leader arm records only what the robot can really do. A hand-held gripper is free of the robot, so some
  recordings are out of its reach and must be sorted out [1].
- **Headset or leader arm?** Against older headset programs Open Teach was quicker and surer [4]. Its authors did not test it against a leader arm.
  In a small test with three people on a cheap robot, controllers in the hand beat bare hands: 48 against 68 seconds, with fewer failures [5].
- **Feeling the force** is missing in UMI, GELLO and ALOHA. GELLO's authors left it out to keep the device cheap [2]. Two later papers do it with cheap
  servos in the leader. FACTR takes the force from the torque sensors of an expensive arm [6]. The other uses nothing but the motor current, and there
  the arm's own weight feels like a touch [7]. Force must also be learned: with new objects a policy that simply got it reached 61 %, and with
  FACTR's blurred pictures 88 % [6].
- **People without a robot:** 50 videos of a hand gave Phantom 44 % in one task, 50 recordings with the robot 52 %, too close to call [8]. AirExo-2 lost a
  little too [9].
- **How many rooms?** The Data Scaling Laws ask for 32 [3]. The paper on fisheye lenses passed 95 % in new scenes after eight, in its own tasks and with a
  network that had seen many pictures before [10]. Both say: more rooms, not more repeats.
- **Practise before you record.** With two beginners the first task that each recorded taught the robot next to nothing, 10 % and 0 %, and the second
  one 70 % and 90 %, though they did the two tasks in opposite order [11].
- **Every number here is its authors' own,** from their robots and tasks.

## Sources

1. [Universal Manipulation Interface](https://arxiv.org/html/2402.10329), sections V, VII and VIII, accessed 2026-12-25
2. [GELLO](https://arxiv.org/html/2309.13037), table II and sections IV and V, accessed 2026-12-25
3. [Data Scaling Laws in Imitation Learning for Robotic Manipulation](https://arxiv.org/html/2410.18647), sections 1, 4 and 5, accessed 2026-12-25
4. [OPEN TEACH: A Versatile Teleoperation System for Robotic Manipulation](https://arxiv.org/html/2403.07870), section V, accessed 2026-12-25
5. [Cutting the Cord: System Architecture for Low-Cost, GPU-Accelerated Bimanual Mobile Manipulation](https://arxiv.org/html/2603.09051), section V, the test with three people, accessed 2026-12-25
6. [FACTR: Force-Attending Curriculum Training for Contact-Rich Policy Learning](https://arxiv.org/html/2502.17432), sections III and V, accessed 2026-12-25
7. [Sensorless Bilateral Force Feedback for Low-Cost Scaled Teleoperation](https://arxiv.org/html/2612.37569), sections II, IV and V, accessed 2026-12-25
8. [Phantom: Training Robots Without Robots Using Only Human Videos](https://arxiv.org/html/2503.00779), section 4, table 6, accessed 2026-12-25
9. [AirExo-2: Scaling up Generalizable Robotic Imitation Learning with Low-Cost Exoskeletons](https://arxiv.org/html/2503.03081), section 4, accessed 2026-12-25
10. [Rethinking Camera Choice: An Empirical Study on Fisheye Camera Properties in Robotic Manipulation](https://arxiv.org/html/2603.02139), section 4, accessed 2026-12-25
11. [On Bringing Robots Home](https://arxiv.org/html/2311.16098), section 3, accessed 2026-12-25
