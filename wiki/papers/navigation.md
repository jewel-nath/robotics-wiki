---
type: paper-topic
name: Navigation
summary: "Driving and flying: the classic stack Nav2 and learned models compared honestly, robots that search for a thing or follow words, rough ground, and a drone that learns to fly in seconds."
tags: [nav2, ros2, motion-planning, outdoor, flight-control, benchmark]
keywords: [navigation, path-following, planner, controller, visual-navigation, foundation-model, frontier, exploration, traversability, legged, drone, goal-image, vision-language-model, pure-pursuit, behavior-tree]
picks: [choices-inside-nav2, driving-model-against-nav2, vlfm]
evidence: researched
last_verified: 2026-12-25
---

# Navigation

The classic way makes a map, plans a path and follows it. The learned way goes straight from the camera to the motion. They solve different problems,
and the one paper that lets them race on a mapped route has a clear winner. Bring-up is in the skill [nav-nav2](../../skills/nav-nav2/SKILL.md).

## Try this first

1. **You can map the place:** [Nav2](../software/navigation/nav2.md). Choose planner and controller by the robot's shape and drive.
2. **The robot must search for something:** keep the map and the obstacle check, and add VLFM's rule for where to look next.
3. **It has a camera and no lidar:** NoMaD, on a slow robot, with somebody beside it.
4. **Grass and bushes:** teach it the ground by driving, as in Wild Visual Navigation.

<!-- index:start -->
## The papers

### From the desks of ROS maintainers

**Choose by the shape and drive of your robot: a round one takes a simple planner, a long or car-like one a planner that knows its turns.** Use it when you set up Nav2 and must choose among its planners and controllers. **Care:** From 2023, by the people who write Nav2. Speeds were measured on random maps in a computer, not on robots.

Read first. *From the Desks of ROS Maintainers: A Survey of Modern & Capable Mobile Robotics Algorithms in the Robot Operating System 2*, Steve Macenski and others, Samsung Research, 2023. [Paper](https://arxiv.org/abs/2307.15236), [code](https://github.com/ros-navigation/navigation2) (Apache-2.0, with parts under BSD-3-Clause and LGPL-2.1). Shown only in simulation. In this wiki: [Nav2](../software/navigation/nav2.md), [Choose a Nav2 planner and controller](../guides/choose-a-nav2-planner-and-controller.md). Checked on 2026-12-25.

### A driving model against Nav2

**Where you have a map, keep Nav2: it reached the goal untouched in 77 % of 120 runs, a ready-made driving model in 7 %.** Use it when somebody proposes one large model in place of map, planner and controller. **Care:** Simulation only, and the model was not trained for the task. A camera placed as in its training raised it from 8 to 43 % on one robot.

Read first. *Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation*, Pablo Valle and others, Mondragon University, 2026. [Paper](https://arxiv.org/abs/2612.31680). Shown only in simulation. In this wiki: [Nav2](../software/navigation/nav2.md), [Unitree G1](../robots/unitree-g1.md), [Unitree Go1 and Go2](../robots/unitree-go2.md). Checked on 2026-12-25.

### VLFM

**When you look for a thing, drive first to that edge of the unknown whose picture fits the word best.** Use it when a robot must find an object in a building that it has never seen. **Care:** It ran on a laptop with an RTX 4090. The office test shows examples, no rate. Things in drawers or on another floor are not found.

Read first. *VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation*, Naoki Yokoyama and others, Boston Dynamics AI Institute and Georgia Tech, 2023. [Paper](https://arxiv.org/abs/2312.03275), [code](https://github.com/bdaiinstitute/vlfm) (MIT). Shown in simulation and on a real robot. In this wiki: [Boston Dynamics Spot](../robots/boston-dynamics-spot.md). Checked on 2026-12-25.

### MAVP

**Let a policy for wheels and arm say where on the map the base should stand, not how fast it should drive, and let a small controller bring it there.** Use it when a learned policy drives the base too, and the hand misses because small errors of the wheels add up. **Care:** Two tasks, 50 tries each: speed 38 and 44 %, place on the map 84 and 76 %. Places counted from the start of each run: 16 %. One robot, a map from cameras.

*MAVP: Map-Aware Visuomotor Policies for Mobile Manipulation*, Jinhe Tang and others, University of Sydney, 2026. [Paper](https://arxiv.org/abs/2609.26378), [site](https://123qwedsa123.github.io/mavp/). Shown on a real robot. In this wiki: [LeRobot](../robot-learning/frameworks/lerobot.md), [Nav2](../software/navigation/nav2.md). Checked on 2026-12-28.

### VLAlign

**Learn from the recordings you already have where the robot and its arm stand just before a grasp, and bring them there before the policy starts.** Use it when the robot arrives, and a policy that worked at the desk misses because it stands a little wrong. **Care:** Real robot, seen room: 70 % against 37 % when a person parks it by eye; unseen rooms 40 %. Base alone, without the arm: 30 %. A wheeled humanoid.

*VLAlign: Bridging Navigation and Manipulation through a Learned Alignment Model*, Xinyu He and others, Shanghai Jiao Tong University, 2026. [Paper](https://arxiv.org/abs/2612.20474). Shown in simulation and on a real robot. In this wiki: [Nav2](../software/navigation/nav2.md). Checked on 2026-12-28.

### NaVILA

**Let the large model say only short orders, such as turn left 30 degrees, and let a fast walking policy with lidar keep clear of things.** Use it when a legged robot must follow directions in plain words. **Care:** The model answers about once a second on an RTX 4090. It did 88 % of 25 orders, and does not find back after a wrong turn.

*NaVILA: Legged Robot Vision-Language-Action Model for Navigation*, An-Chieh Cheng and others, UC San Diego and NVIDIA, 2024. [Paper](https://arxiv.org/abs/2412.04453), [code](https://github.com/AnjieCheng/NaVILA) (Apache-2.0), weights: none named on the model page. Shown in simulation and on a real robot. In this wiki: [Unitree Go1 and Go2](../robots/unitree-go2.md), [Unitree H1 and H1-2](../robots/unitree-h1.md), [Booster T1](../robots/booster-t1.md). Checked on 2026-12-25.

### TaskSLAM-Bench

**Judge a map by how exactly the robot comes back to the same places, seen by cheap cameras from above, not by the error of a replayed path.** Use it when you want to know which SLAM brings your robot back to its goal, without a motion-capture hall. **Care:** One TurtleBot 2 in an office, five rounds. SLAM Toolbox and a stereo method reached every goal. The figure is in robot diameters, not in millimetres.

*Task-driven SLAM Benchmarking for Robot Navigation*, Yanwei Du and others, Georgia Tech, 2024. [Paper](https://arxiv.org/abs/2409.16573). Shown in simulation and on a real robot. In this wiki: [SLAM Toolbox](../software/perception/slam-toolbox.md), [Nav2](../software/navigation/nav2.md). Checked on 2026-12-28.

### Regulated Pure Pursuit

**Follow a point ahead on the path, and slow down in curves and close to walls.** Use it when a robot with two driven wheels must follow its path in shops, halls or corridors. **Care:** It does not drive around obstacles and still cuts sharp corners. It stopped 24 cm before a hidden obstacle, not 16.

*Regulated Pure Pursuit for Robot Path Tracking*, Steve Macenski and others, Samsung Research, 2023. [Paper](https://arxiv.org/abs/2305.20026), [code](https://github.com/ros-navigation/navigation2) (Apache-2.0, with parts under BSD-3-Clause and LGPL-2.1). Shown on a real robot. In this wiki: [Nav2](../software/navigation/nav2.md), [PAL Robotics TIAGo, TIAGo++ and TIAGo Pro](../robots/tiago.md), [Choose a Nav2 planner and controller](../guides/choose-a-nav2-planner-and-controller.md). Checked on 2026-12-25.

### NoMaD

**Train one small driving model with the goal picture hidden half of the time, so that it can both explore and go to a goal.** Use it when a robot has only a camera, no map, and somebody can show it a picture of the goal. **Care:** It does not know words or coordinates. It needs a map of pictures for long ways, and failed in the hardest place.

*NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration*, Ajay Sridhar and others, UC Berkeley, 2023. [Paper](https://arxiv.org/abs/2310.07896), [code](https://github.com/robodhruv/visualnav-transformer) (MIT). Shown on a real robot. In this wiki: [Interbotix LoCoBot](../robots/locobot.md). Checked on 2026-12-25.

### Wild Visual Navigation

**Drive the robot by hand for a few minutes where it may go, and let it learn on board which ground looks passable.** Use it when high grass or bushes look like walls to the depth sensor, but the robot can pass. **Care:** It runs 2.5 times a second on a Jetson Orin, with one camera. It learns what looks alike, so show it each new place.

*Fast Traversability Estimation for Wild Visual Navigation*, Jonas Frey and others, ETH Zurich and University of Oxford, 2023. [Paper](https://arxiv.org/abs/2305.08510), [code](https://github.com/leggedrobotics/wild_visual_navigation) (MIT). Shown on a real robot. In this wiki: [ANYmal B, C, D and X](../robots/anymal.md). Checked on 2026-12-25.

### Learning to Fly in Seconds

**Train a flight controller that commands the motors, in a simulator so fast that a laptop needs 18 seconds, and copy it into the drone.** Use it when you want a first learned controller on a real robot, with a small drone. **Care:** One type of drone of 27 g, indoors. On slow paths a classic controller was more exact. Wind and a weak battery are left open.

*Learning to Fly in Seconds*, Jonas Eschmann and others, New York University, 2023. [Paper](https://arxiv.org/abs/2311.13081), [code](https://github.com/arplaboratory/learning-to-fly) (MIT). Shown in simulation and on a real robot. In this wiki: [Bitcraze Crazyflie 2.x](../robots/crazyflie.md). Checked on 2026-12-25.

### The Marathon 2

**Write the order of planning, driving and recovery as a behavior tree in a file, so that each kind of failure gets its own answer.** Use it when a robot must drive for hours among people and get itself out of trouble. **Care:** Two industrial robots drove 37 miles on one campus. The controller that they used is no longer the first choice.

*The Marathon 2: A Navigation System*, Steve Macenski and others, Samsung Research, 2020. [Paper](https://arxiv.org/abs/2003.00368), [code](https://github.com/ros-navigation/navigation2) (Apache-2.0, with parts under BSD-3-Clause and LGPL-2.1). Shown on a real robot. In this wiki: [Nav2](../software/navigation/nav2.md), [PAL Robotics TIAGo, TIAGo++ and TIAGo Pro](../robots/tiago.md), [BehaviorTree.CPP](../software/navigation/behaviortree-cpp.md). Checked on 2026-12-25.
<!-- index:end -->

## Classic or learned?

| Question | Classic: map, plan, follow | Learned: from camera to motion |
|---|---|---|
| Needs | a map, and lidar or depth | one camera, training data, a graphics card |
| Shown | 37 miles on a campus without a person stepping in [1] | short ways to a goal picture, 90 % in known places [2] |
| Same routes | 77 % reached without contact | 7 %; on one robot 43 % with the camera of its training, where Nav2 had 70 % [3] |
| Computer | a processor, 10 to 20 times a second [3] | one answer a second for the large model of NaVILA on an RTX 4090 [4]; NoMaD is small enough for a Jetson Orin, its authors say [2] |
| Good for | known buildings, exact stops | words, pictures, things without a place on the map |

The race was in simulation, and the learned model was used as it came. It says little about a model trained for that building.

## Where they agree, and where not

- **The best learned systems keep classic parts.** VLFM builds a map of free space, and looks for the thing with a vision model [5]. NaVILA leaves obstacles to a fast
  policy with lidar, because its language model does not see them well enough [4]. Wild Visual Navigation feeds its result into an ordinary local planner [6].
- **A stop in front of obstacles does not repair a bad driver.** With Nav2's collision monitor added, the learned model touched things in 76 % of the runs, not 71 % [3]. It
  stopped, but nobody planned a way out. So a filter needs a plan behind it.
- **Slowing down is cheap.** Regulated Pure Pursuit stopped 24 cm before a hidden obstacle where the plain version stopped at 16, with ten tries each. Over the whole trip
  it was about as fast [7]. None of the versions hit anything, so the gain is margin, not proof of safety.
- **Which controller?** The maintainers call MPPI the best choice among moving things, and Regulated Pure Pursuit the one for a robot that must stay on its path [8].
  They write both, so test on your floor. The guide [Choose a Nav2 planner and controller](../guides/choose-a-nav2-planner-and-controller.md) is newer than the paper.
- **Learned control is not always finer.** The drone that learned in 18 seconds flew, but on slow paths a classic controller kept closer to the line [9].

## Sources

1. [The Marathon 2: A Navigation System](https://arxiv.org/pdf/2003.00368), abstract, experiments and conclusion, accessed 2026-12-25
2. [NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration](https://arxiv.org/html/2310.07896), section V, tables I and II, accessed 2026-12-25
3. [Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation](https://arxiv.org/html/2612.31680), sections 4 and 5, accessed 2026-12-25
4. [NaVILA: Legged Robot Vision-Language-Action Model for Navigation](https://arxiv.org/html/2412.04453), sections II, III-D and V and appendix, accessed 2026-12-25
5. [VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation](https://arxiv.org/html/2312.03275), sections IV and VI-C, accessed 2026-12-25
6. [Fast Traversability Estimation for Wild Visual Navigation](https://arxiv.org/html/2305.08510), sections IV and V-D, accessed 2026-12-25
7. [Regulated Pure Pursuit for Robot Path Tracking](https://arxiv.org/html/2305.20026), sections 5.2 and 5.4, tables 1 and 3, accessed 2026-12-25
8. [From the Desks of ROS Maintainers: A Survey of Modern & Capable Mobile Robotics Algorithms in the Robot Operating System 2](https://arxiv.org/html/2307.15236), table II and appendix A, accessed 2026-12-25
9. [Learning to Fly in Seconds](https://arxiv.org/html/2311.13081), sections VI and VII, accessed 2026-12-25
