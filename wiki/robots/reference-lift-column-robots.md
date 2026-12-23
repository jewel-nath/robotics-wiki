---
type: robot
name: Wheeled robots with a lift, from their makers' pages (Galaxea R1, RB-Y1, Trossen Mobile AI, LinearBot, Memo)
summary: Reference card for two-armed wheeled robots that raise their arms, known only from makers', sellers' and press pages; i2RT's LinearBot, Sunday's Memo and Cone-E use a straight lift, Galaxea's R1 and Rainbow's RB-Y1 fold a heavy torso, and Trossen's Mobile AI has an adjustable frame.
tags: [lift, column, folding-torso, bimanual, leader-follower, commercial, galaxea-r1, rb-y1, trossen-mobile-ai, i2rt-linearbot, sunday-memo, cone-e]
category: mobile-manipulator
tier: B
openness: closed-reference
maker: Galaxea, Rainbow Robotics, Trossen Robotics, i2RT, Sunday Robotics and the Cone-E authors
year:
license: {hardware: , software: , docs: }
links: {repo: , docs: , cad: , paper: , site: }
specs: {dof: , payload_kg: , reach_mm: , mass_kg: , size_mm: , speed_mps: , runtime_h: }
stack: {actuators: , mcu: , compute: , sensors: [], sim_models: ["URDF and MuJoCo models, RB-Y1 only (RainbowRobotics/rby1-sdk)"], ros2: }
cost: {type: , usd: , as_of: , source: }
build: {difficulty: , hours: , print_hours: }
maturity: {last_commit: , stars: , active: }
use_cases: [research, manipulation, teleop, imitation-learning, data-collection]
evidence: vendor-claim
last_verified: 2026-11-05
sources:
  - {url: "https://userguide-galaxea.github.io/Product_User_Guide/Guide/R1/Hardware_Guide", title: "Galaxea: R1 hardware guide", accessed: 2026-11-05}
  - {url: "https://rbtx.de/en-GB/components/humanoid/galaxea-r1-pro-humanoid-robot-26-dof", title: "RBTX: Galaxea R1 Pro listing (retailer)", accessed: 2026-11-05}
  - {url: "https://rainbow-robotics.com/en/products/rb-y1/", title: "Rainbow Robotics: RB-Y1 product page", accessed: 2026-11-05}
  - {url: "https://github.com/RainbowRobotics/rby1-sdk", title: "RainbowRobotics/rby1-sdk (v0.10.1, commit 300a585)", accessed: 2026-11-05}
  - {url: "https://www.trossenrobotics.com/mobile-ai", title: "Trossen Robotics: Mobile AI product page", accessed: 2026-11-05}
  - {url: "https://docs.trossenrobotics.com/trossen_arm/main/specifications/mobile_ai.html", title: "Trossen docs: Mobile AI dimension drawings", accessed: 2026-11-05}
  - {url: "https://docs.trossenrobotics.com/trossen_arm/main/specifications/wxai.html", title: "Trossen docs: WidowX AI specifications", accessed: 2026-11-05}
  - {url: "https://www.roboticscenter.ai/store/product/i2rt-linearbot/", title: "Robotics Center: i2RT LinearBot listing (reseller)", accessed: 2026-11-05}
  - {url: "https://cone-e.pages.dev", title: "Cone-E project page", accessed: 2026-11-05}
  - {url: "https://www.sunday.ai/blog/act-2-preview", title: "Sunday Robotics: ACT-2 preview (2026-07-17)", accessed: 2026-11-05}
  - {url: "https://www.sunday.ai/blog/no-robot-data", title: "Sunday Robotics: a robot foundation model trained on zero robot data (2025-11-19)", accessed: 2026-11-05}
  - {url: "https://humanoid.guide/product/memo/", title: "humanoid.guide: Memo (database entry, marked not verified)", accessed: 2026-11-05}
  - {url: "https://www.designboom.com/technology/half-bodied-personal-home-robot-memo-cartoon-character-humanoid-sunday-11-20-2025/", title: "Designboom: Sunday's home robot Memo (2025-11-20)", accessed: 2026-11-05}
  - {url: "https://gigazine.net/gsc_news/en/20251121-sunday-memo-robot-ai", title: "Gigazine: Sunday's Memo robot (2025-11-21)", accessed: 2026-11-05}
  - {url: "https://www.theneuron.ai/explainer-articles/this-home-robot-learned-to-do-your-dishes-from-10-million-real-family-routines", title: "The Neuron: explainer on Memo and its training data", accessed: 2026-11-05}
---

# Wheeled robots with a lift, from their makers' pages

Two-armed wheeled robots whose arms go up and down, known only from makers', sellers' and press pages.
Every figure here is such a claim, not a measurement, so check the maker's page before you design
around one. Read them for how each gets its vertical travel, and for what happens without power.

## Specs

| Robot, mass | How it goes up and down | Stroke or range | What drives it | Load: arms and payload | When the power is cut | Source |
|---|---|---|---|---|---|---|
| i2RT LinearBot, 95 kg | straight linear torso | about 1,000 mm, up to 300 mm/s | not stated | two arms, mass and payload not listed | a mechanical self-locking brake engages, also when idle | [8] |
| Sunday Memo, 77 kg (unverified) | central column | not published; arms reported to reach from the floor to about 2.1 m | not published | two arms; 6 kg, not said of what | nothing said about the column | [12][13] |
| Cone-E, research project | telescopic lift | not stated; said to go from the floor to high shelves | not stated | two arms, payload not stated | not stated | [9] |
| Trossen Mobile AI, 113 kg | arms and cameras on an adjustable frame | 510 mm between two drawn positions (1,366 − 856 mm, computed from [6]) | not shown | two leader-follower pairs; a WidowX AI arm weighs 4 kg and carries 1.5 kg | not stated | [6][7] |
| Galaxea R1, 96 kg | folding torso, 4 DoF: waist, hip and knee joints | no linear stroke; works from 0 to 2,000 mm | torso motors of 108 N·m rated, 304 N·m peak | two arms of 6.2 kg, each 2.5 kg rated and 5 kg at most at 0.5 m | the arms can drop: their motors have no brakes | [1] |
| Galaxea R1 Pro, 96 kg | folding torso, 3 DoF | not listed; works from the ground to 2 m | not listed | arms of up to 8.5 kg, 5 kg payload each | not stated | [2] |
| Rainbow RB-Y1, 131 or 170 kg | torso chain of 6 revolute joints, like a leg | no linear stroke; range not stated | joints of 270 N·m (first three) and 120 N·m (the rest) in the SDK's model | two arms of 11 kg, 3 kg payload each | brakes hold the posture | [3][4] |

No load rating was found for any lift itself, so the table gives the arms and their payload. Of the
straight lifts, only the LinearBot has a stated travel, and none has a stated drive.

## How it works

**i2RT LinearBot.** The arms are i2RT's YAM, in any mix of variants; the seller says that they pick
from the floor and from high shelves [8]. The brake is the part to note: it is mechanical, and it
engages both when power is lost and when the robot stands idle [8]. The listing gives no battery,
and no page by i2RT itself was found.

**Sunday Memo.** A home robot whose maker's posts cover the learning and give no hardware figures
[10][11]. The numbers come from the press and from one database that marks its entry as not
verified [12], and they do not hold together. The database lists a hand with four fingers and 3 DoF
while its own text describes simple grippers [12], and Designboom describes clamp-style hands [13].
Its strength of 6 kg is not said to be payload, reach or lift [12]. The press explains its safety by
a soft shell, moves at about half human speed, and staying stable when the power goes; that last point
is about not tipping over like a biped, not about a brake on the column [14][15].

**Cone-E.** A research project, not a product: two 6-DoF arms on a swerve base of 17 x 13.5 in (about
43 x 34 cm). It calls itself open source, but the page's section on the lift is empty, and the docs and
code are still marked as coming soon [9].

**Trossen Mobile AI.** A kit for recording demonstrations: two leader-follower pairs of WidowX AI arms
(6 DoF, 0.769 m reach [7]) and three cameras on a locked frame over a wheeled base [5]. Between its
two drawings the followers' second joint moves 510 mm and the leaders' only 266 mm (978 to 1,244 mm,
computed from [6]). The labels name an upright and a rail, but nothing shows how the frame moves.
Folded, it is 539 mm wide without casters, to fit through doorways; in use it takes 2,212 mm of width
and 2,128 mm of height. Trossen now documents the robot and its arms as the previous generation [6].

**Galaxea R1 and R1 Pro.** The waist turns ±170° and the hip bends ±100° above the knee joints; the
R1 is 1,700 mm tall on a 675 x 636 mm base [1]. The guide warns that the arms can drop suddenly when
power is cut, that the R1 is for experienced research users, and that it is not certified for home
use. It gives the arm 6 DoF in one section and 7 in its table [1]. No data sheet from Galaxea was
found for the R1 Pro; its figures are a retailer's [2].

**Rainbow RB-Y1.** The torso chain weighs 16 kg and carries two 7-DoF arms and a two-joint head
[3][4]. One computer runs motion and safety in real time, a second runs ROS 2 and the SDK [3]. The
SDK is only a client of a control server on the robot; its repository holds neither the firmware nor
the real-time controller [4]. The product page gives 20 DoF in its table and 24 in its overview, and
48 V beside a 50 V battery [3]. The SDK's models add up to 128.5 kg (version A) and 158.7 kg (M),
against 131 and 170 kg on the page; the base link, 60.1 and 82.9 kg, is about half (computed from [4]).

## What it is used for

- **Recording demonstrations:** leader arms drive the Trossen kit, whose software list names LeRobot,
  ROS 2, Isaac, MuJoCo and Gazebo [5], and RB-Y1, which also takes VR [3].
- **Home chores:** Memo learns from people wearing a glove, not from robot data [11]. In Sunday's own
  laundry test, graded in-house, 99.1% of 785 attempts succeeded [10].

## Cost and BOM

As listed on 2026-11-05: Trossen Mobile AI, $33,695.95, or $40,025.80 with a laptop [5]; i2RT
LinearBot, $18,999 from a reseller [8]; Cone-E, a $12K BOM shown only as a picture [9]. Memo has
no announced price; the database gives an unverified target under $10,000 at scale and about $20,000
to build now [12]. Galaxea's guide and Rainbow's page list no price [1][3].

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| RB-Y1 SDK; models of A, M, upper body and leader arm | Python, C++; URDF, MuJoCo | [rby1-sdk](https://github.com/RainbowRobotics/rby1-sdk) [4] | Apache-2.0 |
| Mobile AI | dimension drawings | [Trossen docs](https://docs.trossenrobotics.com/trossen_arm/main/specifications/mobile_ai.html) [6] | Not stated |
| Cone-E | nothing released yet | [project page](https://cone-e.pages.dev) [9] | Site CC BY-NC-SA 4.0; none named for hardware or code |
| R1, LinearBot, Memo | no open files found | — | — |

## Strengths and limits

- **Straight lift:** one axis that one brake can hold, with about 1 m of fast travel in the LinearBot's
  listing [8]. But nobody here publishes what drives it or how much it can carry.
- **Folding torso:** no mast, and the R1 works from the floor to 2 m [1]. The price is large joints
  that hold the upper body all the time and need brakes to keep it up without power [1][3][4].
- **The group:** every stated mass but Memo's is 95 to 170 kg, several pages contradict themselves, and
  RB-Y1 is the only whole robot here for which open code and models were found [4].

## What to reuse

- Decide what falls when the power goes, and publish it. Brakes that engage by themselves are the
  pattern to copy [3][8]; the R1's guide at least warns that its arms drop [1].
- Draw the robot folded and at full stretch, as Trossen does [6]: one size decides the doorways it
  fits, the other the free space it needs.
- Limit the torque of leader arms; RB-Y1's SDK sets it to one fifth of stall torque [4].
- Rank recordings by quality before training. In Sunday's test the best-ranked 12.5 to 50% of the data
  beat an even sample of the same size by 28 to 34 points of success (computed from [10]).

## Related robots

- [TIAGo and TIAGo Pro](tiago.md): commercial robots with a straight torso lift.
- [Hello Robot Stretch](hello-robot-stretch.md): one arm on a belt-driven lift with a brake.
- [YOR](yor.md): a later robot by two of Cone-E's authors, with its parts and build published.
- [Nori A3](nori-a3.md), [AhaRobot](aharobot.md), [ROBOTIS AI Worker](robotis-ai-worker.md),
  [CMU Pixel](cmu-pixel.md): other wheeled robots with a lift.
- [Interbotix X-Series arms](interbotix-x-series-arms.md): Trossen's arms before the WidowX AI; the page
  also names a MuJoCo model of the WidowX AI.

## Sources

1. [Galaxea: R1 hardware guide](https://userguide-galaxea.github.io/Product_User_Guide/Guide/R1/Hardware_Guide), accessed 2026-11-05
2. [RBTX: Galaxea R1 Pro listing (retailer)](https://rbtx.de/en-GB/components/humanoid/galaxea-r1-pro-humanoid-robot-26-dof), accessed 2026-11-05
3. [Rainbow Robotics: RB-Y1 product page](https://rainbow-robotics.com/en/products/rb-y1/), accessed 2026-11-05
4. [RainbowRobotics/rby1-sdk (v0.10.1, commit 300a585)](https://github.com/RainbowRobotics/rby1-sdk), accessed 2026-11-05
5. [Trossen Robotics: Mobile AI product page](https://www.trossenrobotics.com/mobile-ai), accessed 2026-11-05
6. [Trossen docs: Mobile AI dimension drawings](https://docs.trossenrobotics.com/trossen_arm/main/specifications/mobile_ai.html), accessed 2026-11-05
7. [Trossen docs: WidowX AI specifications](https://docs.trossenrobotics.com/trossen_arm/main/specifications/wxai.html), accessed 2026-11-05
8. [Robotics Center: i2RT LinearBot listing (reseller)](https://www.roboticscenter.ai/store/product/i2rt-linearbot/), accessed 2026-11-05
9. [Cone-E project page](https://cone-e.pages.dev), accessed 2026-11-05
10. [Sunday Robotics: ACT-2 preview (2026-07-17)](https://www.sunday.ai/blog/act-2-preview), accessed 2026-11-05
11. [Sunday Robotics: a robot foundation model trained on zero robot data (2025-11-19)](https://www.sunday.ai/blog/no-robot-data), accessed 2026-11-05
12. [humanoid.guide: Memo (database entry, marked not verified)](https://humanoid.guide/product/memo/), accessed 2026-11-05
13. [Designboom: Sunday's home robot Memo (2025-11-20)](https://www.designboom.com/technology/half-bodied-personal-home-robot-memo-cartoon-character-humanoid-sunday-11-20-2025/), accessed 2026-11-05
14. [Gigazine: Sunday's Memo robot (2025-11-21)](https://gigazine.net/gsc_news/en/20251121-sunday-memo-robot-ai), accessed 2026-11-05
15. [The Neuron: explainer on Memo and its training data](https://www.theneuron.ai/explainer-articles/this-home-robot-learned-to-do-your-dishes-from-10-million-real-family-routines), accessed 2026-11-05
