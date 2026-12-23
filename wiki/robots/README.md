# Robot Atlas

One research profile per notable robot: specs, how it works, what it is used for, cost, how hard it
is to build, and what is worth reusing. Template: [templates/robot.md](../../templates/robot.md).

| Tier | Which robots | What they get |
|---|---|---|
| A | Open hardware with files and a BOM, still active | A full profile here |
| B | Partly open, older but important, or commercial references | A short card here |
| C | Everything else found in a source | A row in that source's triage note in [sources/](../../sources/) |

- Name a file after the robot's common name: `so-101.md`, `mobile-aloha.md`.
- Robots known only from vendor datasheets share one note per group, `reference-<group>.md`, with
  `evidence: vendor-claim`.
- In `stack`, name a part by its slug when it has a page in [parts/](../parts/), so the part page
  can list the robots that use it.
- Your own robot gets a profile here once its project is public, with `evidence: built`.

## Index

<!-- index:start -->
### All robots

| Robot | Category | Arms | DOF | Payload (kg) | Cost (USD) | Openness | Tier | Evidence | Verified |
|---|---|---|---|---|---|---|---|---|---|
| [AgileX PiPER](agilex-piper.md) | arm | 1 | 7 | 1.5 | 3500 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |
| [ALOHA and ALOHA 2](aloha.md) | arm | 2 | 14 | — | 27067.41 bom (2024-01-01) | partial | B | researched | 2026-12-18 |
| [AM-ARM200](am-arm200.md) | arm | 1 | 7 | 1 | 387.77 bom (2026-12-18) | full | B | researched | 2026-12-18 |
| [Baxter](baxter.md) | arm | 2 | 15 | 2.2 | 22000 retail (2012-09-18) | software-only | B | researched | 2026-11-18 |
| [BCN3D Moveo](bcn3d-moveo.md) | arm | 1 | 6 | — | — | full | B | researched | 2026-11-18 |
| [Franka Emika Panda and Franka Research 3](franka-panda.md) | arm | 1 | 7 | 3 | — | software-only | B | researched | 2026-11-18 |
| [Interbotix X-Series arms (ViperX 300 S, WidowX 250 S)](interbotix-x-series-arms.md) | arm | 1 | 7 | 0.75 | — | software-only | B | researched | 2026-11-18 |
| [Kinova Gen3, Gen3 lite and Gen2](kinova-gen3.md) | arm | 1 | 7 | 2 | — | software-only | B | researched | 2026-11-18 |
| [Koch v1.1](koch-v1-1.md) | arm | 1 | 6 | — | 477 bom (2024-09-17) | full | B | researched | 2026-11-18 |
| [KUKA LBR iiwa and LBR Med](kuka-lbr-iiwa.md) | arm | 1 | 7 | 14 | — | closed-reference | B | researched | 2026-11-18 |
| [OpenManipulator-X](openmanipulator-x.md) | arm | 1 | 5 | 0.5 | 1629.09 retail (2026-11-18) | partial | B | researched | 2026-11-18 |
| [Sawyer](sawyer.md) | arm | 1 | 8 | 4 | 29000 retail (2015-03-19) | software-only | B | researched | 2026-11-18 |
| [SO-101](so-101.md) | arm | 1 | 6 | — | 229.88 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [SO-ARM 102](so-arm-102.md) | arm | 1 | 6 | 0.3 | 388.4 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [Thor (AngelLM)](angellm-thor.md) | arm | 1 | 7 | 0.75 | — | full | B | researched | 2026-11-18 |
| [UFACTORY xArm and Lite 6](ufactory-xarm.md) | arm | 1 | 6 | 5 | 9175.86 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |
| [Universal Robots UR3, UR5, UR10 and e-Series](universal-robots.md) | arm | 1 | 6 | 5 | — | software-only | B | researched | 2026-11-18 |
| [Aero Hand Open](aero-hand-open.md) | gripper | — | 7 | — | 316.48 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [Allegro Hand](allegro-hand.md) | gripper | — | 16 | 5 | — | software-only | B | vendor-claim | 2026-11-18 |
| [LEAP Hand](leap-hand.md) | gripper | — | 16 | — | 1771.74 bom (2023-08-01) | full | B | researched | 2026-11-18 |
| [Robonine parallel gripper for SO-ARM100 and SO-ARM101](robonine-parallel-gripper.md) | gripper | — | 1 | 0.3 | 50 bom (2026-01-01) | full | B | researched | 2026-12-18 |
| [Robotiq 2F-85](robotiq-2f-85.md) | gripper | — | 1 | 5 | 9271.41 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |
| [RUKA](ruka.md) | gripper | — | 11 | 6 | 1307.11 bom (2025-02-19) | partial | B | researched | 2026-11-18 |
| [Shadow Dexterous Hand](shadow-dexterous-hand.md) | gripper | — | 20 | — | — | software-only | B | vendor-claim | 2026-11-18 |
| [UMI gripper (Universal Manipulation Interface)](umi-gripper.md) | gripper | — | 1 | — | 371 bom (2024-03-06) | partial | B | researched | 2026-11-18 |
| [AgiBot X1 (Lingxi X1)](agibot-x1.md) | humanoid | 2 | 31 | 0.5 | — | partial | B | researched | 2026-11-18 |
| [Agility Digit](agility-digit.md) | humanoid | 2 | 20 | 16 | — | closed-reference | B | researched | 2026-11-18 |
| [Berkeley Humanoid Lite](berkeley-humanoid-lite.md) | humanoid | 2 | 24 | — | 4351 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [Booster T1](booster-t1.md) | humanoid | 2 | 23 | — | 41224 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |
| [Boston Dynamics Atlas](boston-dynamics-atlas.md) | humanoid | 2 | 28 | — | — | closed-reference | B | researched | 2026-11-18 |
| [Fourier GR-1 and GR-2](fourier-gr-1.md) | humanoid | 2 | 44 | 3 | — | software-only | B | researched | 2026-11-18 |
| [iCub](icub.md) | humanoid | 2 | 53 | — | — | partial | B | researched | 2026-11-18 |
| [InMoov](inmoov.md) | humanoid | 2 | — | — | — | partial | B | researched | 2026-11-18 |
| [Kayra](kayra.md) | humanoid | 2 | 16 | — | — | full | B | researched | 2026-11-18 |
| [Microban](microban.md) | humanoid | 2 | 19 | — | 567 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [NAO](nao.md) | humanoid | 2 | 25 | — | 16990 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |
| [PAL Robotics TALOS](pal-talos.md) | humanoid | 2 | 32 | 6 | — | software-only | B | researched | 2026-11-18 |
| [Pixel (Carnegie Mellon)](cmu-pixel.md) | humanoid | 2 | 23 | 3 | 15000 bom (2026-11-02) | closed-reference | B | researched | 2026-11-05 |
| [Poppy Humanoid](poppy-humanoid.md) | humanoid | 2 | 25 | — | 8000 bom (2015-02-16) | full | B | researched | 2026-11-18 |
| [Reachy and Reachy 2](reachy.md) | humanoid | 2 | 21 | 3 | 70000 retail (2025-04-14) | software-only | B | researched | 2026-11-18 |
| [ROBOTIS AI Worker (FFW SG2 and BG2)](robotis-ai-worker.md) | humanoid | 2 | 25 | 3 | 60000 retail (2026-10-22) | software-only | B | researched | 2026-11-05 |
| [ROBOTIS OP3](robotis-op3.md) | humanoid | 2 | 20 | — | — | partial | B | researched | 2026-11-18 |
| [ToddlerBot](toddlerbot.md) | humanoid | 2 | 30 | 1.48 | 5728 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [Unitree G1](unitree-g1.md) | humanoid | 2 | 29 | 3 | 53900 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |
| [Unitree H1 and H1-2](unitree-h1.md) | humanoid | 2 | 19 | — | 90000 retail (2024-05-15) | software-only | B | researched | 2026-11-18 |
| [Agility Robotics Cassie](cassie.md) | legged | — | 10 | — | 250000 retail (2017-05-04) | software-only | B | researched | 2026-11-18 |
| [ANYmal B, C, D and X](anymal.md) | legged | — | 12 | 10 | — | software-only | B | researched | 2026-11-18 |
| [Boston Dynamics Spot](boston-dynamics-spot.md) | legged | — | 12 | 20.43 | 74500 retail (2020-06-16) | closed-reference | B | researched | 2026-11-18 |
| [MIT Mini Cheetah](mini-cheetah.md) | legged | — | 12 | — | — | partial | B | researched | 2026-11-18 |
| [ODRI Solo-8, Solo-12 and Bolt](odri-solo.md) | legged | — | 12 | — | — | full | B | researched | 2026-11-18 |
| [Open Duck Mini v2](open-duck-mini.md) | legged | — | 16 | — | 437 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [Petoi Nybble and Bittle](petoi-nybble-bittle.md) | legged | — | 9 | — | 319 kit (2026-11-18) | partial | B | researched | 2026-11-18 |
| [Sesame](sesame.md) | legged | — | 8 | — | 60 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [Stanford Doggo](stanford-doggo.md) | legged | — | 8 | — | 2971.02 bom (2026-11-18) | partial | B | researched | 2026-11-18 |
| [Stanford Pupper v3](pupper-v3.md) | legged | — | 12 | — | 2158.91 bom (2026-11-18) | partial | B | researched | 2026-11-18 |
| [Unitree A1, Aliengo and Laikago](unitree-a1.md) | legged | — | 12 | 5 | — | software-only | B | researched | 2026-11-18 |
| [Unitree Go1 and Go2](unitree-go2.md) | legged | — | 12 | — | — | software-only | B | vendor-claim | 2026-11-18 |
| [Upkie](upkie.md) | legged | — | 6 | — | — | full | A | researched | 2026-11-17 |
| [AutoRally](autorally.md) | mobile-base | — | 3 | — | 14635.25 bom (2018-03-01) | partial | B | researched | 2026-11-18 |
| [Clearpath research bases (Husky, Jackal, Dingo, Ridgeback, Boxer)](clearpath-robots.md) | mobile-base | — | 4 | 100 | — | software-only | B | vendor-claim | 2026-11-18 |
| [F1TENTH (RoboRacer)](f1tenth.md) | mobile-base | — | 2 | — | 3022.29 bom (2026-05-15) | partial | A | researched | 2026-11-17 |
| [FastBot](fastbot.md) | mobile-base | — | 2 | — | — | partial | B | researched | 2026-12-14 |
| [JPL Open Source Rover](jpl-open-source-rover.md) | mobile-base | — | 10 | — | 1421.18 bom (2026-11-17) | full | A | researched | 2026-11-17 |
| [Makerspet Mini, Loki, Fido and Snoopy](makerspet.md) | mobile-base | — | 2 | — | 150 kit (2026-12-14) | partial | B | researched | 2026-12-14 |
| [NanoSaur](nanosaur.md) | mobile-base | — | 2 | — | — | full | A | researched | 2026-11-17 |
| [OpenBot](openbot.md) | mobile-base | — | 2 | — | 50 bom (2021-03-10) | full | A | researched | 2026-11-17 |
| [Robot Soccer Kit (RSK)](robot-soccer-kit.md) | mobile-base | — | 3 | — | — | full | A | researched | 2026-11-17 |
| [ROSMO](rosmo.md) | mobile-base | — | 4 | — | 80 bom (2026-12-14) | full | B | researched | 2026-12-14 |
| [TurtleBot (1, 2 and 4)](turtlebot.md) | mobile-base | — | 2 | 9 | 2708.0 retail (2026-11-18) | partial | B | researched | 2026-11-18 |
| [TurtleBot3](turtlebot3.md) | mobile-base | — | 2 | 15 | 783.5 kit (2026-11-17) | partial | A | researched | 2026-11-17 |
| [Yahboom MicroROS V2 and ESP32 MicroROS car](yahboom-microros-cars.md) | mobile-base | — | 2 | — | 189 kit (2026-12-14) | closed-reference | B | researched | 2026-12-14 |
| [AhaRobot](aharobot.md) | mobile-manipulator | 2 | 16 | 1.5 | 1000 bom (2026-05-05) | partial | B | researched | 2026-11-05 |
| [AlohaMini and AlohaMini2](alohamini.md) | mobile-manipulator | 2 | 18 | 1 | 950 bom (2026-12-18) | full | A | researched | 2026-12-18 |
| [Fetch Robotics Fetch and Freight](fetch.md) | mobile-manipulator | 1 | 11 | 6 | — | software-only | B | researched | 2026-11-18 |
| [Google Robot (Everyday Robots mobile manipulator)](google-robot.md) | mobile-manipulator | 1 | 8 | — | — | closed-reference | B | researched | 2026-11-18 |
| [Haller](haller.md) | mobile-manipulator | 2 | 14 | — | — | partial | B | researched | 2026-12-18 |
| [Hello Robot Stretch (RE1, Stretch 2, Stretch 3, Stretch 4)](hello-robot-stretch.md) | mobile-manipulator | 1 | 8 | 2 | 24950 retail (2024-02-15) | partial | B | researched | 2026-11-18 |
| [Interbotix LoCoBot](locobot.md) | mobile-manipulator | 1 | 11 | 0.25 | 6449.95 retail (2026-05-10) | software-only | B | researched | 2026-12-18 |
| [KUKA youBot](kuka-youbot.md) | mobile-manipulator | 1 | 10 | 0.5 | 24200 retail (2010-06-11) | software-only | B | researched | 2026-11-18 |
| [LeKiwi](lekiwi.md) | mobile-manipulator | 1 | 9 | — | 482 bom (2026-12-18) | full | A | researched | 2026-12-18 |
| [MABEL](mabel.md) | mobile-manipulator | 2 | 56 | — | 8056.03 bom (2026-07-31) | full | A | researched | 2026-11-24 |
| [Mobile ALOHA](mobile-aloha.md) | mobile-manipulator | 2 | 16 | 0.75 | 31757.86 bom (2024-01-04) | partial | B | researched | 2026-11-05 |
| [MOSS](moss.md) | mobile-manipulator | 1 | 8 | — | 1390 bom (2026-12-18) | full | B | researched | 2026-12-18 |
| [Nori A3](nori-a3.md) | mobile-manipulator | 2 | 19 | 1.5 | 1688 retail (2026-11-05) | software-only | B | researched | 2026-11-05 |
| [OHHO OmniBot](ohho-omnibot.md) | mobile-manipulator | 1 | 10 | — | — | software-only | B | researched | 2026-12-18 |
| [OpenAMRobot 2.0](openamrobot.md) | mobile-manipulator | 2 | 17 | — | — | partial | B | researched | 2026-11-05 |
| [PAL Robotics TIAGo, TIAGo++ and TIAGo Pro](tiago.md) | mobile-manipulator | 1 or 2 | 11 | 3 | 57000 retail (2015-02-04) | software-only | B | researched | 2026-11-18 |
| [Stanford TidyBot and TidyBot++](tidybot.md) | mobile-manipulator | 1 | 16 | — | 5379.63 bom (2024-10-01) | partial | B | researched | 2026-11-18 |
| [Wheeled robots with a lift, from their makers' pages (Galaxea R1, RB-Y1, Trossen Mobile AI, LinearBot, Memo)](reference-lift-column-robots.md) | mobile-manipulator | 2 | — | — | — | closed-reference | B | vendor-claim | 2026-11-05 |
| [Willow Garage PR2](pr2.md) | mobile-manipulator | 2 | 19 | — | 400000 retail (2010-09-08) | partial | B | researched | 2026-11-18 |
| [XLeRobot](xlerobot.md) | mobile-manipulator | 2 | 17 | 0.6 | 660 bom (2026-12-18) | full | A | researched | 2026-12-18 |
| [XLeRobot-Pro](xlerobot-pro.md) | mobile-manipulator | 2 | 17 | — | 1247.27 bom (2026-10-26) | full | B | researched | 2026-12-18 |
| [YOR](yor.md) | mobile-manipulator | 2 | 18 | — | 9241.86 bom (2026-11-05) | partial | B | researched | 2026-11-05 |
| [Bitcraze Crazyflie 2.x](crazyflie.md) | other | — | 4 | 0.015 | 262.2 retail (2026-11-18) | partial | B | researched | 2026-11-18 |
| [TriFinger](trifinger.md) | other | — | 9 | — | 5000 bom (2020-08-08) | full | B | researched | 2026-11-18 |
| [Blossom](blossom.md) | social | — | 5 | — | 250 bom (2019-05-21) | full | B | researched | 2026-11-18 |
| [Coglet](coglet.md) | social | — | 9 | — | 189.38 kit (2026-11-17) | partial | A | researched | 2026-11-17 |
| [ElectronBot](electronbot.md) | social | 2 | 6 | — | — | full | B | researched | 2026-11-18 |
| [Jibo](jibo.md) | social | — | 3 | — | 899 retail (2017-10-25) | closed-reference | B | researched | 2026-11-18 |
| [Pepper](pepper.md) | social | 2 | 20 | — | 32000 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |
| [Reachy Mini](reachy-mini.md) | social | — | 9 | — | 499 retail (2026-11-18) | partial | B | researched | 2026-11-18 |
| [Stack-chan](stack-chan.md) | social | — | 2 | — | 99 retail (2026-11-17) | full | A | researched | 2026-11-17 |
| [Vector (Anki, Digital Dream Labs)](anki-vector.md) | social | — | 4 | — | 265.98 retail (2026-11-18) | software-only | B | researched | 2026-11-18 |

### By how they move

| Drive | What it is | Robots |
|---|---|---|
| `differential` | two driven wheels, with casters or balancing | [AhaRobot](aharobot.md), [Clearpath research bases](clearpath-robots.md), [FastBot](fastbot.md), [Fetch Robotics Fetch and Freight](fetch.md), [Haller](haller.md), [Hello Robot Stretch](hello-robot-stretch.md), [Interbotix LoCoBot](locobot.md), [Makerspet Mini, Loki, Fido and Snoopy](makerspet.md), [Mobile ALOHA](mobile-aloha.md), [Nori A3](nori-a3.md), [OpenAMRobot 2.0](openamrobot.md), [PAL Robotics TIAGo, TIAGo++ and TIAGo Pro](tiago.md), [TurtleBot](turtlebot.md), [TurtleBot3](turtlebot3.md), [XLeRobot](xlerobot.md), [Yahboom MicroROS V2 and ESP32 MicroROS car](yahboom-microros-cars.md) |
| `skid-steer` | four or more driven wheels that do not steer | [Clearpath research bases](clearpath-robots.md), [OpenBot](openbot.md), [ROSMO](rosmo.md), [Yahboom MicroROS V2 and ESP32 MicroROS car](yahboom-microros-cars.md) |
| `omni` | three or more omni wheels; moves sideways | [AlohaMini and AlohaMini2](alohamini.md), [Hello Robot Stretch](hello-robot-stretch.md), [LeKiwi](lekiwi.md), [Reachy and Reachy 2](reachy.md), [Robot Soccer Kit](robot-soccer-kit.md), [XLeRobot](xlerobot.md), [XLeRobot-Pro](xlerobot-pro.md) |
| `mecanum` | four mecanum wheels; moves sideways | [Clearpath research bases](clearpath-robots.md), [KUKA youBot](kuka-youbot.md), [OHHO OmniBot](ohho-omnibot.md), [PAL Robotics TIAGo, TIAGo++ and TIAGo Pro](tiago.md), [XLeRobot](xlerobot.md) |
| `swerve` | wheels that are driven and steered, powered casters among them; moves sideways | [MABEL](mabel.md), [Pixel](cmu-pixel.md), [ROBOTIS AI Worker](robotis-ai-worker.md), [Stanford TidyBot and TidyBot++](tidybot.md), [Willow Garage PR2](pr2.md), [YOR](yor.md) |
| `ackermann` | steers with some of its wheels, like a car | [AutoRally](autorally.md), [F1TENTH](f1tenth.md), [JPL Open Source Rover](jpl-open-source-rover.md) |
| `tracks` | two tracks | [MOSS](moss.md), [NanoSaur](nanosaur.md), [Vector](anki-vector.md) |
| `legs` | walks | [AgiBot X1](agibot-x1.md), [Agility Digit](agility-digit.md), [Agility Robotics Cassie](cassie.md), [ANYmal B, C, D and X](anymal.md), [Berkeley Humanoid Lite](berkeley-humanoid-lite.md), [Booster T1](booster-t1.md), [Boston Dynamics Atlas](boston-dynamics-atlas.md), [Boston Dynamics Spot](boston-dynamics-spot.md), [Fourier GR-1 and GR-2](fourier-gr-1.md), [iCub](icub.md), [Kayra](kayra.md), [Microban](microban.md), [MIT Mini Cheetah](mini-cheetah.md), [NAO](nao.md), [ODRI Solo-8, Solo-12 and Bolt](odri-solo.md), [Open Duck Mini v2](open-duck-mini.md), [PAL Robotics TALOS](pal-talos.md), [Petoi Nybble and Bittle](petoi-nybble-bittle.md), [Poppy Humanoid](poppy-humanoid.md), [ROBOTIS OP3](robotis-op3.md), [Sesame](sesame.md), [Stanford Doggo](stanford-doggo.md), [Stanford Pupper v3](pupper-v3.md), [ToddlerBot](toddlerbot.md), [Unitree A1, Aliengo and Laikago](unitree-a1.md), [Unitree G1](unitree-g1.md), [Unitree Go1 and Go2](unitree-go2.md), [Unitree H1 and H1-2](unitree-h1.md), [Upkie](upkie.md) |
| `flying` | flies | [Bitcraze Crazyflie 2.x](crazyflie.md) |
<!-- index:end -->

## Looked at, no page

Robots read in private builds' research rather than from a source list, so that nobody reads them twice for nothing.

| Robot | What it is | Why no page | Read |
|---|---|---|---|
| [TurretedDifferentialSwerve](https://github.com/ethangao907/TurretedDifferentialSwerve) | four printed swerve modules on stepper motors | no licence, so none of it may be copied | 2026-12-18 |
| [TidyBot by Damien Tanner](https://github.com/dctanner/tidybot) | a toy-tidying robot with an SO-101 arm; not the Stanford [TidyBot](tidybot.md) | not built: it has moved only in simulation | 2026-12-18 |
| [LineTurtle](https://github.com/robofuntastic/lineturtle) | a drawing robot for beginners, driven by joystick over WiFi | no sensors to navigate with, and no licence file | 2026-12-14 |
| [MiniDrone](https://github.com/ManhTi3012/MiniDrone) | an ESP32 quadcopter that is one circuit board | no build log, flight or test result | 2026-11-24 |
| [RoboParty RP1](https://github.com/Roboparty/RP1), [ROBOTO_ORIGIN](https://github.com/Roboparty/roboto_origin), [Asimov 1](https://github.com/menloresearch/asimov-1), [AI Sapiens](https://github.com/ROBOTIS-GIT/ai_sapiens) | open humanoids, 1.2 to 1.36 m tall | only a first look so far; they may earn pages | 2026-11-09 |
