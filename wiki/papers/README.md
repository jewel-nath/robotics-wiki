# Papers

Ideas from research that a robot builder can borrow: each paper as one sentence, with when to use it, what to watch out for, and whether its code and drawings may be used.

<!-- index:start -->
## Begin with these

The one to read first in each topic.

| Paper | Its idea | Use it when | Topic |
|---|---|---|---|
| [Berkeley Humanoid Lite](mechanics.md#berkeley-humanoid-lite), 2025 | Print a cycloidal gearbox around a drone motor, and build every joint of the robot from the same two sizes of it | you want strong joints from a desktop printer, without machined gears | [Mechanics](mechanics.md) |
| [ORCA hand](hands.md#orca-hand), 2025 | Hold the bearings of a finger joint in open grooves, so that the joint pops out under too much force and is pressed back in | a printed hand will bump into things and must work for hours | [Hands](hands.md) |
| [eFlesh](touch.md#eflesh), 2025 | Print a springy lattice in any shape, drop small magnets into it during the print, and read how it bends with a magnetometer board | you have a printer and want a soft fingertip or foot that feels | [Touch](touch.md) |
| [UMI](data-collection.md#umi), 2024 | Let people record the task with a gripper in the hand and a camera on it, then put the same camera and fingers on the robot | you need demonstrations from many places and have one robot, or none | [Collecting Data](data-collection.md) |
| [Learning to Walk in Minutes](walking.md#learning-to-walk-in-minutes), 2021 | Train on thousands of simulated robots at once, with short runs of each, and give a robot harder ground as soon as it copes | you train a first walking policy and want to try many settings in a day | [Walking](walking.md) |
| [PACE](sim-to-real.md#pace), 2025 | Hang the robot up, let it move its legs for 20 seconds, and let a search fit inertia, damping, friction and delay to the encoder log | your legged robot has torque control but no torque sensors | [Sim-to-Real](sim-to-real.md) |
| [Motion timing](people.md#motion-timing), 2018 | Do not stop on the way, and if the speed must change, slow down towards the end: the same path then looks more confident and more natural | an arm works in front of people and its path is already fixed | [People](people.md) |

## Topics

| Topic | Its papers answer | Papers |
|---|---|---|
| [Mechanics](mechanics.md) | How do joints, gears and frames get strong, light and cheap? | [Berkeley Humanoid Lite](mechanics.md#berkeley-humanoid-lite), [AhaRobot](mechanics.md#aharobot), [Printed leg actuators](mechanics.md#printed-leg-actuators), [XLeRobot with onboard power](mechanics.md#xlerobot-with-onboard-power), [Olaf](mechanics.md#olaf), [MEVITA](mechanics.md#mevita), [TidyBot++](mechanics.md#tidybot), [Stretch](mechanics.md#stretch), [Blue](mechanics.md#blue), [Stanford Doggo](mechanics.md#stanford-doggo), [ODRI Solo](mechanics.md#odri-solo) |
| [Hands](hands.md) | How is a hand or gripper built that lasts? | [ORCA hand](hands.md#orca-hand), [LEAP Hand](hands.md#leap-hand), [RUKA-v2](hands.md#ruka-v2), [Aero Hand Open](hands.md#aero-hand-open), [PHD-Hand](hands.md#phd-hand), [Force-controlled gripper](hands.md#force-controlled-gripper), [RUKA](hands.md#ruka), [DexWrist](hands.md#dexwrist), [TriFinger](hands.md#trifinger) |
| [Touch](touch.md) | How does a robot feel? | [eFlesh](touch.md#eflesh), [AnySkin](touch.md#anyskin), [Reactive Diffusion Policy](touch.md#reactive-diffusion-policy), [FlexiTac](touch.md#flexitac), [GenTact-Prox](touch.md#gentact-prox), [CoPRE](touch.md#copre), [M3D-skin](touch.md#m3d-skin), [GelSlim 4.0](touch.md#gelslim-40), [ManiWAV](touch.md#maniwav), [DIGIT](touch.md#digit) |
| [Collecting Data](data-collection.md) | How is a robot taught, with or without a robot? | [UMI](data-collection.md#umi), [GELLO](data-collection.md#gello), [Data Scaling Laws](data-collection.md#data-scaling-laws), [Force feedback from motor current](data-collection.md#force-feedback-from-motor-current), [Fisheye wrist cameras](data-collection.md#fisheye-wrist-cameras), [AirExo-2](data-collection.md#airexo-2), [FACTR](data-collection.md#factr), [Phantom](data-collection.md#phantom), [Mobile ALOHA](data-collection.md#mobile-aloha), [Open Teach](data-collection.md#open-teach), [ALOHA](data-collection.md#aloha), [Dobb-E](data-collection.md#dobb-e) |
| Policies | How does a robot go from picture and words to motion? | none yet |
| World Models | How does a robot foresee what happens next? | none yet |
| [Walking](walking.md) | How do legs, balance and the whole body work together? | [Learning to Walk in Minutes](walking.md#learning-to-walk-in-minutes), [Newly built humanoid](walking.md#newly-built-humanoid), [CaT](walking.md#cat), [BeyondMimic](walking.md#beyondmimic), [GMR](walking.md#gmr), [Robot soccer](walking.md#robot-soccer), [Walk These Ways](walking.md#walk-these-ways), [A Walk in the Park](walking.md#a-walk-in-the-park), [RMA](walking.md#rma), [Periodic gait rewards](walking.md#periodic-gait-rewards), [Mini Cheetah control](walking.md#mini-cheetah-control) |
| [Sim-to-Real](sim-to-real.md) | How does what was learned in simulation work on the robot? | [PACE](sim-to-real.md#pace), [Servo friction models](sim-to-real.md#servo-friction-models), [Delay randomization](sim-to-real.md#delay-randomization), [Latency of cheap servos](sim-to-real.md#latency-of-cheap-servos), [Static friction](sim-to-real.md#static-friction), [SPI-Active](sim-to-real.md#spi-active), [ASAP](sim-to-real.md#asap), [DrEureka](sim-to-real.md#dreureka), [IndustReal](sim-to-real.md#industreal), [Actuator network](sim-to-real.md#actuator-network), [Domain randomization](sim-to-real.md#domain-randomization) |
| Manipulation | Where to grasp, and how to move there? | none yet |
| Navigation | How does it map, drive and fly? | none yet |
| Language | How does a language model plan, or write a robot's program? | none yet |
| Safety | What keeps a robot, or an AI that drives one, from doing harm? | none yet |
| [People](people.md) | Which movements and faces do people understand and like? | [Motion timing](people.md#motion-timing), [General turn-taking models](people.md#general-turn-taking-models), [Projected arrows](people.md#projected-arrows), [Emotions of Reachy Mini](people.md#emotions-of-reachy-mini), [ELEGNT](people.md#elegnt), [Disney's bipedal character](people.md#disneys-bipedal-character), [Turn-taking in a shopping mall](people.md#turn-taking-in-a-shopping-mall), [GenEM](people.md#genem), [Robot sounds](people.md#robot-sounds) |
<!-- index:end -->

## How this list is kept

- **One paper, one row,** in the file of its topic, such as [data-collection.yaml](data-collection.yaml): the fields are in
  [docs/frontmatter.md](../../docs/frontmatter.md#papers). At most twelve in a topic: a better one takes the place of the weakest.
- **One topic, one short page:** [templates/paper-topic.md](../../templates/paper-topic.md). It says what to try first and where the papers disagree.
- **The robot's or model's page names the paper too:** `tools/build_index.py` writes it there from the row's `pages`.
- **How they were read:** in the full text of each paper we looked for its method, its results and its limits. We did not read every page of it.
- **A result is the claim of its authors.** Nobody here repeated it unless the page says so.
- What waits for a row, and what stays out and why, is in [sources/candidates/papers.yaml](../../sources/candidates/papers.yaml).
