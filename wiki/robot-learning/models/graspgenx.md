---
type: tool
name: GraspGenX
summary: "NVIDIA's network that proposes grasps for any gripper from its 3D model, without new training: give it the points of one object and it gives poses with a score. Code Apache-2.0 and weights that allow products, so it takes the place of Contact-GraspNet and GraspGen for most builders. Needs an NVIDIA card."
tags: [grasping, point-cloud, nvidia-gpu, jetson]
keywords: [graspgenx, graspgen-x, graspgen, grasp-generation, 6-dof-grasp, gripper, swept-volume, diffusion, nvidia, robotiq, franka, unitree-g1, inspire-hand, moveit, curobo, isaac-ros]
kind: model
area: manip
support:
license: Apache-2.0
weights_license: "commercial use allowed, with conditions (NVIDIA Open Model License)"
links: {repo: "https://github.com/NVlabs/GraspGenX", docs: "https://github.com/NVlabs/GraspGenX/blob/main/SKILL.md", site: }
version: {tested: , latest: , as_of: 2026-12-25}
platforms: [linux]
agent_access: script
registry:
evidence: researched
last_verified: 2026-12-25
---

# GraspGenX

Give it the 3D points of an object and the name of your gripper, and it proposes grasps in all directions, each with a score. One network serves all grippers: it is told the space that the fingers sweep when they close [1]. **Licences:** code
Apache-2.0 [1], weights NVIDIA Open Model License [2], which [allows products with conditions](gr00t.md#traps). Its forerunner GraspGen needs a network for each gripper and its code is under a stricter NVIDIA licence. **No releases;** last commit 2026-11-23 [1].

## When to use it

- **Use it** to pick up things that the robot has never seen, with [MoveIt 2](../../software/manipulation/moveit2.md) or cuRobo for the way there.
- **Shown on:** Robotiq, Franka, Barrett, Inspire and other grippers are ready to use, the hand of the Unitree G1 too, and its page shows films of a real G1 and a real AgileX [Piper](../../robots/agilex-piper.md) [1]. It learned from 32 computer-made grippers and
  billions of simulated grasps [1][3].
- **Take something else** when you know the object: a fixed grasp is surer. For one task with one object, [ACT](../policies/act.md) from recordings.

## Setup

| Need | By its makers |
|---|---|
| To run | an NVIDIA card with CUDA; memory not stated. The fast version took 3.2 ms for 150 proposals on an RTX 6000 Ada, without loading and copying [1]. It can be built on a Jetson [1]; speed there not stated |
| To train | Docker; computer not stated [1]. You need not train for a new gripper |

```bash
git clone https://github.com/NVlabs/GraspGenX.git && cd GraspGenX && uv sync       # Python 3.11 or 3.12
uv run python scripts/list_grippers.py
uv run python scripts/demo_object_pc.py --sample_data_dir assets/sample_data/real_world --gripper_name robotiq_2f_85
```

## How an agent works with it

- **Its repository has a `SKILL.md`** for coding agents, with the real robot's needs in one part [4].
- **ROS 2:** Isaac ROS 5.1.0 brings it as `isaac_ros_grasping`, for Lyrical only: see [Contact-GraspNet](contact-graspnet.md#alternatives).
- **Your own gripper** wants its URDF and a small file on the swept space; the README has the steps.

## Traps

Its makers name four things that spoil a grasp on a real robot, whatever the network says [4]:

- the camera's place against the arm is measured badly;
- the depth picture has holes: shiny, thin or see-through things;
- the object was not cut out of the scene first; [Segment Anything](segment-anything.md) does that;
- the arm or the fingers do not arrive where they were sent.

## Alternatives

[Contact-GraspNet](contact-graspnet.md), for research only. [Manipulation](../../papers/manipulation.md) compares the ideas; the skill [manip-grasping](../../../skills/manip-grasping/SKILL.md) has the steps on ROS 2.

<!-- papers:start -->
## Papers

- **[GraspGen](../../papers/manipulation.md#graspgen),** 2025: Let one network propose many grasps, and train a second one on the mistakes of the first to throw out the bad ones.
<!-- papers:end -->

## Sources

1. [GraspGenX repository: README, LICENSE, history](https://github.com/NVlabs/GraspGenX), accessed 2026-12-25
2. [Hugging Face: adithyamurali/GraspGenXModel, licence field](https://huggingface.co/adithyamurali/GraspGenXModel), accessed 2026-12-25
3. [GraspGen-X (arXiv 2606.00998)](https://arxiv.org/abs/2606.00998), accessed 2026-12-25
4. [GraspGenX: SKILL.md, real-world requirements and limitations](https://github.com/NVlabs/GraspGenX/blob/main/SKILL.md), accessed 2026-12-25
