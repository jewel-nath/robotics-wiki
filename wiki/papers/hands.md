---
type: paper-topic
name: Hands
summary: "How to build a robot hand or gripper that lasts: joints that pop out, tendons or linkages, calibration without a glove, and a gripper that closes to a force."
tags: [grasping, 3d-printed, low-cost, torque-control, calibration]
keywords: [dexterous-hand, gripper, tendon, linkage, underactuated, humanoid-hand, fingers, wrist, parallel-wrist, force-control, dynamixel, durability]
picks: [orca-hand, leap-hand, ruka-v2]
evidence: researched
last_verified: 2026-12-25
---

# Hands

A hand has many small joints that bump into things all day. The papers here differ in what moves the fingers: servos inside them, tendons from the
forearm, or printed linkages.

## Try this first

- **You want to grasp and nothing more:** take a gripper that closes to a force. It has one motor to repair.
- **You need fingers and want few surprises:** servos in the joints, as in the [LEAP Hand](../robots/leap-hand.md). It is large, and simple to control.
- **You need the size of a human hand:** tendons, with ORCA's joints that pop out and RUKA-v2's strings that tie two joints together.

<!-- index:start -->
## The papers

### ORCA hand

**Hold the bearings of a finger joint in open grooves, so that the joint pops out under too much force and is pressed back in.** Use it when a printed hand will bump into things and must work for hours. **Care:** Tendons go slack and must be tightened by hand; a ratchet on each spool makes that quick. Parts cost just under 2,000 CHF.

Read first. *ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning*, Clemens C. Christoph and others, ETH Zurich, 2025. [Paper](https://arxiv.org/abs/2504.04259), [code](https://github.com/orcahand/orca_core) (MIT), [site](https://www.orcahand.com). Shown on a real robot. Checked on 2026-12-25.

### LEAP Hand

**Fix the sideways joint of a finger to the finger and not to the palm: it then works in every pose, bent or straight.** Use it when you want a strong hand from bought servos, without tendons. **Care:** It is about 30 % larger than a human hand. Its software may not be used commercially.

Read first. *LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning*, Kenneth Shaw and others, Carnegie Mellon University, 2023. [Paper](https://arxiv.org/abs/2309.06440), [code](https://github.com/leap-hand/LEAP_Hand_API) (CC-BY-NC-4.0), [site](https://leap-hand.github.io). Shown on a real robot. In this wiki: [LEAP Hand](../robots/leap-hand.md). Checked on 2026-12-25.

### RUKA-v2

**Tie the two outer joints of a finger together with strings of fixed length, and clip on magnetic encoders to calibrate: no glove needed.** Use it when the fingers of a tendon hand curl differently from one time to the next. **Care:** The joints were still 8 degrees off on average. The ten people who compared it with the first hand came from the authors' own lab.

Read first. *Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning*, Xinqi Lucas Liu and others, New York University, 2026. [Paper](https://arxiv.org/abs/2603.26660), [code](https://github.com/ruka-hand-v2/RUKA-v2) (MIT), [drawings and parts](https://cad.onshape.com/documents/59040ba514e65eea2b4930b4/w/888a0bf0536dace5ae45ae11/e/e63b444e9d421004a621f462) (no licence, so ask before you use it), [site](https://ruka-hand-v2.github.io). Shown on a real robot. In this wiki: [RUKA](../robots/ruka.md). Checked on 2026-12-25.

### Aero Hand Open

**Build each cable of the hand into the simulator with its real path, and give the policy only the signals that the motors report.** Use it when you want to train a tendon hand in simulation and run the result without more sensors. **Care:** Seven motors move sixteen joints, so not every joint moves alone. One task was carried over: turning a cube in the hand.

*Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning*, Nan Wang and others, Chestnut Robotics, 2026. [Paper](https://arxiv.org/abs/2608.28578), [code](https://github.com/Chestnut-Robotics/aero-hand-open) (Apache-2.0), [site](https://chestnut-robotics.github.io/aero-hand-open). Shown in simulation and on a real robot. In this wiki: [Aero Hand Open](../robots/aero-hand-open.md). Checked on 2026-12-25.

### PHD-Hand

**Print a bending hinge and springy rods in place of tendons: fewer parts, nothing to tighten, and the fingers also push outwards.** Use it when you want a hand of nearly human size from a cheap printer and little upkeep. **Care:** Two rods broke early in about 200 hours of tests on one hand. The paper gives no address for its files.

*PHD-Hand: A Printable Humanoid Dexterous Hand with Linkage-Driven 3-DOA Digits*, Neel Adwani and others, New Jersey Institute of Technology, 2026. [Paper](https://arxiv.org/abs/2610.29030). Shown on a real robot. Checked on 2026-12-25.

### Force-controlled gripper

**Close the gripper to a chosen force and not to a chosen width, and let a small fast policy set that force from touch.** Use it when a gripper crushes soft things or drops them. **Care:** At a fifth of its current the force drifted by 9 % in 20 minutes. The drawings name no licence.

*Learning Force-Regulated Robotic Manipulation with a Low-Cost Tactile-Force-Controlled Gripper*, Xuhui Kang and others, University of Virginia, 2026. [Paper](https://arxiv.org/abs/2602.10013), [drawings and parts](https://github.com/Shua-Kang/force_gripper_hardware) (no licence, so ask before you use it), [site](https://force-gripper.github.io). Shown on a real robot. Checked on 2026-12-25.

### RUKA

**Do not calculate how the tendons move the fingers: put a motion-capture glove on the hand, record it, and let a small network learn it.** Use it when a tendon hand is cheap and simple, but its joints have no sensors. **Care:** The glove costs extra. Plastic gears in the servos wear out, and bumps damage the knuckles; a repair takes under 20 minutes.

*RUKA: Rethinking the Design of Humanoid Hands with Learning*, Anya Zorin and others, New York University, 2025. [Paper](https://arxiv.org/abs/2504.13165), [code](https://github.com/ruka-hand/RUKA) (MIT), [site](https://ruka-hand.github.io). Shown on a real robot. In this wiki: [RUKA](../robots/ruka.md). Checked on 2026-12-25.

### DexWrist

**Let both bending joints of the wrist meet in one point close to the gripper: the arm then moves less in tight places.** Use it when an arm fails inside cupboards, boxes or a fridge because its wrist is long. **Care:** Success rose by 50 to 76 % over the arms' own wrists, as a ratio. The project page offers no drawings.

*DexWrist: A Robotic Wrist for Constrained and Dynamic Manipulation*, Martin Peticco and others, MIT, 2025. [Paper](https://arxiv.org/abs/2507.01008), [site](https://martinpeticco.com/dexwrist/). Shown on a real robot. In this wiki: [AgileX PiPER](../robots/agilex-piper.md), [Universal Robots UR3, UR5, UR10 and e-Series](../robots/universal-robots.md). Checked on 2026-12-25.

### TriFinger

**Fix three simple fingers to a frame and check speed, torque and timing in the driver, so that a program may learn on it without a guard.** Use it when you want to learn handling on the real robot, day and night. **Care:** It stands on a table and no arm can carry it. The authors call their own wear test too small to prove much.

*TriFinger: An Open-Source Robot for Learning Dexterity*, Manuel Wüthrich and others, Max Planck Institute for Intelligent Systems, 2020. [Paper](https://arxiv.org/abs/2008.03596), [code](https://github.com/open-dynamic-robot-initiative/robot_fingers) (BSD-3-Clause), [drawings and parts](https://github.com/open-dynamic-robot-initiative/open_robot_actuator_hardware) (BSD-3-Clause). Shown on a real robot. In this wiki: [TriFinger](../robots/trifinger.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **Every team says that its hand lasts, and no two tests are alike.** ORCA's abstract names 10,000 cycles in about 20 hours,
  but the test in its text ran 2.5 hours and a learned task 7 [1]. RUKA ran 20 hours [2], Aero Hand
  Open 400,000 cycles in over 90 hours [3], PHD-Hand about 200 hours in short tests [4]. Each chose its own motion, mostly in free air. So these
  numbers do not say which hand is the strongest.
- **Tendons need care.** ORCA must be tightened again [1]. PHD-Hand drops tendons for that reason, and broke two of its rods instead [4].
- **Learn the hand or calibrate it?** RUKA's idea was a learned model, because tendons are hard to calculate [2]. A year later its own lab went back
  to a straight line between motor and joint, after strings made the finger curl the same way each time [5]. Better mechanics replaced a network.
- **Closing to a force beats closing to a width** on soft things: 59 % stable grasps against 36 % over the tasks of one paper. Touch added to an
  ordinary policy gave only 30 % [6].

## Sources

1. [ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning](https://arxiv.org/html/2504.04259), abstract and sections II, III and V, accessed 2026-12-25
2. [RUKA: Rethinking the Design of Humanoid Hands with Learning](https://arxiv.org/html/2504.13165), sections IV and VII, accessed 2026-12-25
3. [Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning](https://arxiv.org/html/2608.28578), section 2.4, accessed 2026-12-25
4. [PHD-Hand: A Printable Humanoid Dexterous Hand with Linkage-Driven 3-DOA Digits](https://arxiv.org/html/2610.29030), section VI, accessed 2026-12-25
5. [Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning](https://arxiv.org/html/2603.26660), sections 2.4 and 5, accessed 2026-12-25
6. [Learning Force-Regulated Robotic Manipulation with a Low-Cost Tactile-Force-Controlled Gripper](https://arxiv.org/html/2602.10013), section VI, accessed 2026-12-25
