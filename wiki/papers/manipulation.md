---
type: paper-topic
name: Manipulation
summary: "Where to grasp and how to move there: ready models joined in a home, grasps for unknown objects, tasks said as points and distances, and an arm that chooses its own stiffness."
tags: [grasping, motion-planning, depth-vision, computer-vision, point-cloud, non-commercial]
keywords: [pick-and-place, grasp-pose, keypoints, impedance, stiffness, mobile-manipulation, open-vocabulary, clutter, closed-loop, vision-language-model, dex-net, anygrasp]
picks: [ok-robot, gg-cnn, graspgen]
evidence: researched
last_verified: 2026-12-25
---

# Manipulation

To pick something up, a robot must find it, choose a grasp and get there without hitting anything. These papers need no recordings of your task.
The steps on ROS 2 are in the skill [manip-grasping](../../skills/manip-grasping/SKILL.md).

## Try this first

- **A robot that fetches things:** build it as OK-Robot does, from ready models and a list of states, and log which part failed each time.
- **A small computer, a table and grasps from above:** GG-CNN. It is tiny, open for business too, and it corrects itself on the way down.
- **Grasps from any side, for research:** GraspGen. For a product, read the licence first.
- **One kind of thing, always put down the same way:** mark points on it, as kPAM does.

<!-- index:start -->
## The papers

### OK-Robot

**Join ready models with a plain list of states: scan the home with a phone, ask the map for the thing, drive there, grip, drop.** Use it when a robot must fetch things in a home without any training there. **Care:** 58 % of 171 tries in ten homes worked, 82 % after tidying up. The map does not change, and the grasp model needs its own licence.

Read first. *OK-Robot: What Really Matters in Integrating Open-Knowledge Models for Robotics*, Peiqi Liu and others, New York University and Meta, 2024. [Paper](https://arxiv.org/abs/2401.12202), [code](https://github.com/ok-robot/ok-robot) (MIT). Shown on a real robot. In this wiki: [Hello Robot Stretch](../robots/hello-robot-stretch.md). Checked on 2026-12-25.

### GG-CNN

**Let a tiny network give a grasp for every pixel of the depth picture, so that the arm can correct itself on the way down.** Use it when things move while the arm reaches, or the arm and its camera are not exact. **Care:** Only grasps straight from above. No answer closer than 15 cm, and black or shiny things give no depth.

Read first. *Closing the Loop for Robotic Grasping: A Real-time, Generative Grasp Synthesis Approach*, Douglas Morrison and others, Queensland University of Technology, 2018. [Paper](https://arxiv.org/abs/1804.05172), [code](https://github.com/dougsm/ggcnn) (BSD-3-Clause). Shown on a real robot. Checked on 2026-12-25.

### GraspGen

**Let one network propose many grasps, and train a second one on the mistakes of the first to throw out the bad ones.** Use it when an arm must grip things it has never seen, from any side, with a common gripper. **Care:** It needs the object cut out of a good depth picture, and is weak with boxes. The licence allows research only.

Read first. *GraspGen: A Diffusion-based Framework for 6-DOF Grasping with On-Generator Training*, Adithyavairavan Murali and others, NVIDIA, 2025. [Paper](https://arxiv.org/abs/2507.13097), [code](https://github.com/NVlabs/GraspGen) (NVIDIA License, non-commercial), weights: none named on the model page. Shown in simulation and on a real robot. In this wiki: [cuRobo](../software/manipulation/curobo.md), [Universal Robots UR3, UR5, UR10 and e-Series](../robots/universal-robots.md), [GraspGenX](../robot-learning/models/graspgenx.md). Checked on 2026-12-25.

### ReKep

**Let a vision model mark points on things and write the task as distances between them, and solve for the motion ten times a second.** Use it when a task can be said as "keep the spout above the cup", and you have no recordings. **Care:** With points chosen by the model 44 % of the tries worked, with points set by a person 69 %. Most faults come from losing a point.

*ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation*, Wenlong Huang and others, Stanford, 2024. [Paper](https://arxiv.org/abs/2409.01652), [code](https://github.com/huangwl18/ReKep) (no licence, so ask before you use it). Shown on a real robot. Checked on 2026-12-25.

### kPAM

**Mark three or so points on a kind of thing, such as handle, top and bottom of a mug, and say where they must go; the shape does not matter.** Use it when many things of one kind, all a little different, must be put down in a certain way. **Care:** Marking took about four hours for 117 scenes. Small mugs went on their hook in half of the tries. Not for soft things.

*kPAM: KeyPoint Affordances for Category-Level Robotic Manipulation*, Lucas Manuelli and others, MIT, 2019. [Paper](https://arxiv.org/abs/1903.06684), [code](https://github.com/weigao95/kPAM) (MIT). Shown on a real robot. Checked on 2026-12-25.

### Variable stiffness

**Let the policy choose how stiff the hand is, besides where it goes, and let the arm controller do the rest.** Use it when you train an arm to wipe, open a door or press, and the arm takes torque commands. **Care:** The arm needs torque control. On the real robot one task was tried, wiping a board: 8 of 10 worked.

*Variable Impedance Control in End-Effector Space: An Action Space for Reinforcement Learning in Contact-Rich Tasks*, Roberto Martín-Martín and others, Stanford, 2019. [Paper](https://arxiv.org/abs/1906.08880). Shown in simulation and on a real robot. In this wiki: [Franka Emika Panda and Franka Research 3](../robots/franka-panda.md). Checked on 2026-12-25.
<!-- index:end -->

## Where they agree, and where not

- **They agree that parts fail together.** With modules that each work in 80 % of the cases, OK-Robot ended below 60 % [1]. ReKep lost most tries to its tracker and to
  points badly chosen [2]. So measure each part before you change one.
- **The home decides more than the model.** OK-Robot's 82 % come from homes that were tidied and rid of hard things. In homes as they were it was 58 % [1].
- **A method looks weaker in the next paper.** [VoxPoser](https://arxiv.org/abs/2307.05973) did 88 % of its own five tasks [3], and 10 % of the seven tasks of ReKep, by the same first author [2]. AnyGrasp
  reports 93 % [4], and 64 % in the test of GraspGen, which reached 81 % there [5]. Different things on the table explain much of it. Trust a number only for things like yours.
- **Points chosen by a machine are not yet as good.** With points set by a person ReKep rose from 44 to 69 % [2], and kPAM, whose points people marked for the
  training, put 98 of 100 shoes on their rack [6].
- **Look once or keep looking?** On things that lay still, looking once was as good for GG-CNN. When the arm was made inexact, looking once fell to 38 % at worst and looking
  all the way stayed at 68 % or more [7].

## Sources

1. [OK-Robot: What Really Matters in Integrating Open-Knowledge Models for Robotics](https://arxiv.org/html/2401.12202), sections III and V, accessed 2026-12-25
2. [ReKep: Spatio-Temporal Reasoning of Relational Keypoint Constraints for Robotic Manipulation](https://arxiv.org/html/2409.01652), sections 4.1 and 4.3, table 1, accessed 2026-12-25
3. [VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models](https://arxiv.org/html/2307.05973), section 4.1, table 1, accessed 2026-12-25
4. [AnyGrasp: Robust and Efficient Grasp Perception in Spatial and Temporal Domains](https://arxiv.org/html/2212.08333), results on single objects and conclusion, accessed 2026-12-25
5. [GraspGen: A Diffusion-based Framework for 6-DOF Grasping with On-Generator Training](https://arxiv.org/html/2507.13097), section 4.5, table 1, accessed 2026-12-25
6. [kPAM: KeyPoint Affordances for Category-Level Robotic Manipulation](https://arxiv.org/html/1903.06684), section 5.1, accessed 2026-12-25
7. [Closing the Loop for Robotic Grasping: A Real-time, Generative Grasp Synthesis Approach](https://arxiv.org/html/1804.05172), section VI, accessed 2026-12-25
