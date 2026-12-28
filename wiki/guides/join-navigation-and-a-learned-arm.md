---
type: guide
name: Join navigation and a learned arm
summary: How a small robot on wheels drives to a thing with Nav2 and then grasps it with a policy from LeRobot - who may command the wheels, how exactly it must arrive, the step in between that most projects miss, which recordings fit, and how an AI agent gives it tasks.
tags: [nav2, lerobot, so-101, action-policy, ai-agents, grasping]
keywords: [mobile-manipulator, mobile-manipulation, hand-off, twist-mux, docking, apriltag, arrival-error, footprint, x-vel, theta-vel, lekiwi-data, co-training, mcp, act, smolvla]
question: How do I join navigation and a learned grasp on one robot?
options: [innate-mars, lekiwi, ohho-omnibot, nav2, lerobot]
recommendation: "Four steps: Nav2 to a place half a metre away, a slow last approach by sight, a second of standing still, then the policy with the wheels at zero. Let ROS 2 own the wheels and LeRobot the arm, with one switch for who may drive."
evidence: researched
last_verified: 2026-12-28
---

# Join navigation and a learned arm

Nav2 brings a robot to within a decimetre or two. A policy that learned its grasp at one spot fails when the thing lies three centimetres beside it. Between the two there is a gap, and it is the reason why so few small robots do both.

## Short answer

1. **Nav2** to a place 0.5 to 0.7 m before the thing, goal tolerance 0.10 m and 0.15 rad.
2. **The last approach by sight,** at 0.10 m/s or less: a camera finds the thing or a printed tag, and the base parks so that it lies at one fixed place before the arm.
3. **Stand still** for a second or two. "Grasping while moving drops success to ∼10%", wrote one team whose policies had 83 to 95 % from standing still [1].
4. **The policy,** with the wheels at zero. Then look whether the gripper holds something; if not, fold the arm, drive up again, try again.

## How exactly does it arrive?

| What | Measured | By |
|---|---|---|
| Nav2 with AMCL, no last approach | "minor positional errors of around 10 cm were frequently observed" | the makers of a hospital robot [2] |
| LoCoBot, 2 m straight ahead, 2019 | 17 to 89 mm, by the controller | motion capture [3] |
| Last approach with lidar and an AprilTag, 111 times | 1.5 mm along, 5.9 mm across, 0.24°; 107 of 111 within 10 mm and 1° | against its own taught readings, no outside instrument [4] |

- **From above, by cameras,** a TurtleBot 2 with SLAM Toolbox came back to each of its goals within one robot diameter, every time [15].
- **Nav2's own tolerance is 0.25 m and 0.25 rad.** Builders with an arm set 0.03 to 0.15 m. A small number is a wish: it says what the robot believes about its place, not where it stands.
- **We found nobody who measured the arrival of a TurtleBot 4, a LeKiwi or a robot with an SO-101** against a mark on the floor. Do it: 20 arrivals at one goal, with two pens under the robot ([how](measure-a-robot-that-drives-and-grasps.md)).
- **Two wheels cannot shift sideways.** Correct the side error early, or back off and come again.

## What does the grasp forgive?

- **The arm reaches further than its policy.** An [SO-101](../robots/so-101.md) parked for the middle of its reach can still touch a thing after an error of 50 mm (standard deviation) in 97 % of the cases (computed). But ACT, trained with 14 recordings at one spot, took the thing
  9 of 9 times there and **0 of 3 times at 3 cm beside it** [5].
- **So vary the place while you record:** let the robot arrive as it really does, and scatter it by 50 mm and 5° (our estimate).
- **Parking by eye is worse than one thinks.** A person who knew the task put a wheeled humanoid in place by hand, and the policy then succeeded in 37 %; a small model that had learned from the recordings where the robot stands before a grasp brought 70 %. When only the base was aligned and not the arm, it was 30 % [16].
- **Or aim on the map:** a policy that says where the base should stand did better than one that says how fast it should drive, 84 against 38 % on one task ([MAVP](../papers/navigation.md#mavp)).

## Who may command the wheels?

| Way | How | Seen at |
|---|---|---|
| **A switch with ranks** | person before skill before Nav2; each has to speak every 0.5 s, then the wheels get zero | [Innate MARS](../robots/innate-mars.md) |
| **Base locked** while the arm works | the arm's program may ask for small corrections, at most 10 cm or 30° | SWEEPICK, a TurtleBot3 with two SO-101s [6] |
| **The policy drives** | wheel speeds are part of its action | [LeKiwi](../robots/lekiwi.md) |

- **Two buses make it easy:** when the wheels are not on the arm's servo bus, ROS 2 owns the one and LeRobot the other. On one bus only one program can run at a time.
- **Put the collision monitor behind the switch,** so that it sees every command, a policy's too. And limit the policy's speed yourself: LeRobot limits an arm's steps, not a base's speed.
- **Drive with the arm folded,** and make that a condition. Then one fixed footprint is enough. If it must drive with the arm out, publish the changing outline on each costmap's `footprint` topic [7].

## Data for a robot with two wheels

- **Action:** the arm's positions and `x.vel`, `theta.vel`, as MARS has it. LeKiwi has `y.vel` besides, and gives turning in degrees a second, MARS in radians.
- **What of LeKiwi's public recordings fits?** Of 516 datasets with usable statistics 49 % never drive, 17 % drive but never sideways, 34 % go sideways (computed on 2026-12-28 from the Hub). So what fits is mostly arm data.
- **Mixing in recordings from the table:** LeRobot refuses to join 6 and 8 numbers. Widen the table's data with zeros for the wheels, give both the same names and rate, then merge. Mobile ALOHA did that with 825 recordings of a standing robot, and five of seven tasks
  got better by 20 to 95 points ([paper](../papers/data-collection.md#mobile-aloha)). Never take the scaling from standing data alone: the wheels' spread is zero there.
- **Record what the base really did,** its odometry, beside what it was told. Under a name that does not begin with `observation` LeRobot stores it and keeps it from the policy.

## Record while it drives: one person, two jobs

One hand moves the leader arm. The other has to drive. What there is:

| Way | How | Known of it |
|---|---|---|
| **Gamepad in the other hand** | LeRobot joins it with the leader: `--teleop.type=composite`, base `gamepad` [10] | works from the first command. **It wants both sticks,** one to drive and one to turn: a one-hand mapping is yours to write |
| **A stick on the leader's handle** | JoyLo: Joy-Cons on two printed leader arms | ten people in a simulator: five times the success of VR controllers, all liked it best [11]. For an SO-101 we found nobody who published one; a small I2C stick costs $5 to $8 |
| Keyboard | LeRobot's default for LeKiwi | one person, one desk |
| Pedals | HOMIE, a fork for [XLeRobot](../robots/xlerobot.md) | both hands stay free, but you stand at one place. In the one test view and pedals changed together, so it does not tell what the pedals did |
| Phone for all | [TidyBot++](../robots/tidybot.md) | no leader arm |
| Push the robot with your body | [Mobile ALOHA](../robots/mobile-aloha.md) | needs a robot of a person's size |

- **Simplest of all: do not drive while you grasp.** Park first, record the grasp with the wheels at zero. Then the policy is one for an arm, and the wheels belong to Nav2.
- **A trap in LeRobot's corrections** (`--strategy.type=dagger`, read in the code of 2026-12-24): while the run is paused it sends the last action again and again, a wheel's speed too, unless the robot has a `hold()` of its own. A watchdog does not help, for commands keep coming.
- **Look at the pictures, not at the robot.** What you see and the cameras do not, the policy cannot learn. LeRobot's advice; we found no test of it.
- **Two wheels take longer to record than wheels that go sideways:** 65 s against 27 s for the same task on the same base, and the policy then succeeded in 4 against 9 of 10 (one task, [TidyBot++](../robots/tidybot.md)).

**How many?** For one pick on a standing [SO-101](../robots/so-101.md) 50 recordings gave [ACT](../robot-learning/policies/act.md) 18 of 40, 100 gave 37 of 40; pi0.5, tuned in the right way, had 28 of 40 with 25 [12]. **Cut the still beginning off:** with it a Diffusion Policy hardly ever started to move [12].
**Do recordings from the table help on wheels?** Yes, together with some mobile ones, when arm, camera places and names are the same: Mobile ALOHA gained 34 points on average, and 20 mobile with 100 standing ones took ACT from 12 to 36 % in another lab [13].

## An agent that gives it tasks

- **Few tools:** go to, look, pick, place, stop. Whoever hands the agent raw topics hands it the motors.
- **Limits stand in the driver** and are told to the agent. Telling them cut the breaches of one agent from 22 to 14 % of dangerous requests [8].
- **Never believe its own "done".** Check the gripper's opening or load, and a new picture. Innate's robot backs off 15 cm and looks whether the thing came along [9].
- **Success today:** 84 % of the orders to a TurtleBot3 with the best model; of those that need several steps 46 to 74 %, by the model [8]. We found nobody who measured it for an SO-101 on wheels.

## Who has done it?

**The plainest open example** is [Hiwonder's LanderPi](../robots/hiwonder-jetrover.md): Nav2 drives there; when it reports success, the camera steers the base, at no more than 0.15 m/s, until the thing lies at a taught place in the picture; then the arm plays a stored movement [14]. No learning and no planning, about two files
to read. We read the code and found no success rate. Its wheels go sideways.

[SWEEPICK](https://github.com/Alpenj/sweepick) (TurtleBot3, two SO-101s, Nav2, then ACT) shows one whole run without help and 7 to 8 of 10 in separate grasps [6]. AnywhereVLA (one SO-101, SmolVLA) reports 46 % of 50 whole runs. We found nobody with a success rate over many runs of Nav2 followed by a learned grasp on such a robot.

## Sources

1. [SEVO paper: ACT on an SO-101 on a car](https://arxiv.org/abs/2605.11114), accessed 2026-12-28
2. [ORB: Operating Room Bot, page 4](https://arxiv.org/abs/2509.15600), accessed 2026-12-28
3. [PyRobot paper, table 1](https://arxiv.org/abs/1906.08236), accessed 2026-12-18
4. [High-precision docking of differential-drive robots](https://arxiv.org/abs/2611.24191), accessed 2026-12-28
5. [ACT on an SO-101, 14 recordings at one spot: model card](https://huggingface.co/abraxas417/act-so101-pnp-blue-b-10k), accessed 2026-12-28
6. [SWEEPICK: README, in Korean](https://github.com/Alpenj/sweepick), accessed 2026-12-28
7. [Nav2: costmap, the footprint topic](https://docs.nav2.org/jazzy/configuration_and_development/configuration_guide/core_servers/costmap_2d/), accessed 2026-12-28
8. [ROSClaw paper](https://arxiv.org/abs/2603.26997), accessed 2026-12-28
9. [Innate OS: the skill that picks any object](https://github.com/innate-inc/innate-os/blob/main/workspace/innate_skills/pick_any_object.py), accessed 2026-12-28
10. [LeRobot documentation: LeKiwi, composite teleoperation](https://github.com/huggingface/lerobot/blob/main/docs/source/lekiwi.mdx), accessed 2026-12-28
11. [BEHAVIOR Robot Suite with JoyLo, page 7](https://arxiv.org/abs/2503.05652), accessed 2026-12-28
12. [From 12 to 200 demonstrations on a low-cost arm](https://arxiv.org/abs/2610.37170), accessed 2026-12-28
13. [TriPilot-FF: a pedal that pushes back, and co-training](https://arxiv.org/abs/2602.09888), accessed 2026-12-28
14. [LanderPi: navigation_transport, MIT](https://github.com/Hiwonder/LanderPi/tree/main/src/example/example/navigation_transport), accessed 2026-12-28
15. [TaskSLAM-Bench, section III-D](https://arxiv.org/abs/2409.16573), accessed 2026-12-28
16. [VLAlign, section 4.3](https://arxiv.org/abs/2612.20474), accessed 2026-12-28
