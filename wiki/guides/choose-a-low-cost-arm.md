---
type: guide
name: Choose a low-cost arm
summary: Which SO-101-class leader-follower arm or kit to build or buy - the SO-101 from parts, the Seeed and Hiwonder kits, the seven-servo and STS3250 variants, the SO-ARM 102, the AM-ARM200 or the Koch v1.1 - decided by LeRobot support, shared data, strength at full reach, power, price and ROS 2, with two add-ons.
tags: [lerobot, so-101, leader-follower, low-cost]
keywords: [arm, low-cost-arm, so-arm101, so-arm-102, am-arm200, koch, seeed, hiwonder, juxi, sts3215, sts3250, sts3095, feetech, dynamixel, teleoperation, imitation-learning, kit, payload]
question: Which SO-101-class arm or kit should I build or buy?
options: [so-101, so-arm-102, am-arm200, koch-v1-1]
recommendation: "For a first pair with LeRobot, an SO-101 with 12 V servos on the follower, bought assembled for about $300, or built from parts if building is part of the goal; the SO-ARM 102 at about $390 for loads near 300 g, a stiffer frame or ROS 2; the AM-ARM200 for a sixth joint or half a kilogram at full reach, if you accept a LeRobot fork and record all your own data."
evidence: researched
last_verified: 2026-12-18
---

# Choose a low-cost arm

Which printed leader-follower arm should you build or buy to teach a robot by demonstration? For a
first or second arm on a desk, driven by [LeRobot](../robot-learning/frameworks/lerobot.md) from a PC, at
$230 to $480 for a pair. All but the Koch and Hiwonder's kit use Feetech servos on one serial bus.

## Short answer

- **A first pair with LeRobot:** the [SO-101](../robots/so-101.md), with **12 V servos on the
  follower**. Seeed's assembled pair with a USB camera is $299 [2]; Hiwonder's costs $121 more and
  swaps in its own servos [3]. Building from the $229.88 parts list [1] saves about $69 before
  filament and a camera, but that list buys 7.4 V servos: order the 12 V version and a 12 V, 5 A
  supply instead.
- **Loads near 300 g, a stiffer frame or ROS 2:** the [SO-ARM 102](../robots/so-arm-102.md), $389 as
  an unassembled kit with printed parts and a camera [8]. Its LeRobot plugin is still an alpha [5].
- **A sixth joint, or half a kilogram at full reach:** the [AM-ARM200](../robots/am-arm200.md),
  $387.77 in parts [9]. You print it, run a LeRobot fork [10] and record every demonstration
  yourself.
- **Not yet:** the seven-servo SO-ARM101, whose added part is not published [11], and the STS3250
  build, which has no parts list, URDF or LeRobot code [12]. Take them as projects, not as arms.
- **[Koch v1.1](../robots/koch-v1-1.md):** only if you want Dynamixel servos. It costs about twice
  an SO-101 and has not changed since 2024.

**You want the SO-101 and no more choices?** [Parts for a desk arm](parts-for-a-desk-arm.md) is one list to order, with the reason why each part fits the next.

## What decides it

- **LeRobot support.** The SO-101 and the Koch are native, and the kits run as an SO-101. The SO-ARM
  102's plugin takes LeRobot from 0.6.1 up to 0.7 since its version 0.1.0a4 of 2026-12-18 [20]; the AM-ARM200 and the seven-servo arm live in forks
  of 0.6.1 and 0.6.2 [10][11]; LeRobot itself is at 0.7.1, of 10 December 2026 [4]. The STS3250 build needs its own motor
  table: the SO follower expects six `sts3215` and refuses to connect if a servo reports another
  model number [4].
- **Shared data.** Recordings and trained policies belong to one set of joints. The SO-101 shares
  its joints with the SO-100, whose community recordings SmolVLA was pretrained on
  ([SO-101](../robots/so-101.md)). The SO-ARM 102 keeps the joints, but not the link lengths or the
  jaw. A sixth joint drops all of it: Juxi says six-servo data, calibrations and models do not work
  on its arm [11].
- **Strength at full reach.** See the table below. The shoulder decides, and a claimed payload
  without a reach says little.
- **Stiffness.** Only Robonine has published a comparison: 7.5 mm of tip deflection under 300 g for
  a PLA SO-101 frame, 3.4 to 3.9 mm for the carbon-filled SO-ARM 102, both with printed dummies in
  place of three servos; base backlash 8.75 against 5.00 encoder counts [6].
- **Power.** One stalled 12 V STS3215 draws 2.7 A [13]. Seeed ships a 12 V 2 A follower supply [2];
  the SO-101's makers ask for 5 A or more [1]. Budget for a better supply. Leaders run on 5 V
  (Hiwonder's on 12 V [3]), so label both supplies.
- **ROS 2.** Only the SO-ARM 102 has packages from its maker, for Jazzy: description, Gazebo, MoveIt
  2 and a `ros2_control` driver, all added since November 2026 [5].

### Strength at full reach

No maker here says at what reach its payload holds, so this is computed from their models: arm
stretched level, link masses and lengths from each URDF [1][5][9], load at the gripper tip, shoulder
servo at its stall torque and at half of it. Half is the more useful figure, since a servo cannot
hold stall for long. Half of stall is still half as much again as the 10 kg·cm that Feetech rates the 12 V STS3215 for all day, so it is a
figure for a lift and not for a pose: [your own arm](../concepts/size-an-arm-joint.md), [how long](../concepts/motor-heat.md).

| Arm | Shoulder axis to tip | Shoulder servo, stall | Holds at half stall | Holds at stall |
|---|---|---|---|---|
| SO-101, 7.4 V servos (parts list) | 410 mm | 16.5 kg·cm at 6 V [1] | nothing | 0.19 kg |
| SO-101, 12 V servos (kits) | 410 mm | 30 kg·cm [1] | 0.15 kg | 0.52 kg |
| STS3250 build | 410 mm | 50 kg·cm [7] | 0.35 kg | 0.96 kg |
| SO-ARM 102 | 443 mm | 50 kg·cm [7] | 0.33 kg | 0.90 kg |
| AM-ARM200 | 528 mm | 95 kg·cm [9] | 0.55 kg | 1.45 kg |

The STS3250 row assumes the SO-101's links plus 19.5 g for each heavier servo [13]; the AM-ARM200
row replaces an obvious error in its URDF, a 1.27 kg camera, with 30 g. All link masses are makers'
estimates. Read claims against the table. Robonine's ratings, 150 g for the SO-101 and 300 g for its
own arm [6], match the half-stall column; Seeed's 500 g [2] is a stall figure; AM-ARM's 1 kg [9] lies
between the two.

## Options compared

| Option | Cost, leader and follower | Strengths | Limits | Best when |
|---|---|---|---|---|
| SO-101 from parts | $229.88, no filament or camera [1] | Native in LeRobot; community datasets fit it; open CAD and models | 7.4 V follower on a 5 V supply; its makers find that enough [1], but it holds nothing extra at full reach | You have a printer and want to learn the build |
| Seeed SO-ARM101 Pro | $299 assembled, with camera; $309.80 unassembled with printed parts; $249.90 servos and boards only [2] | 12 V follower; ready to calibrate | 2 A supply; its page shows two prices for the same kits | A first arm |
| Hiwonder SO-ARM101 | $419.99 assembled as the Standard kit, $389.99 as the Starter kit; $269.99 unassembled, without a camera [3] | One 12 V 5 A supply for both arms; follower servos also 30 kg·cm | Its own [HX servos and board](../components/motors/hiwonder-yahboom-bus-servo.md), no rated torque given [3]. They speak Feetech's language, says Hiwonder, but LeRobot itself has no driver for them, so you use Hiwonder's copy of LeRobot; one user who took the plain one saw the follower drop out within seconds [14] | You already use Hiwonder parts |
| SO-ARM101, seven servos (Juxi) | Not checked | A wrist yaw of about ±90° for one more STS3215; a small change over LeRobot 0.6.2 [11] | The printed part is not published; the weight goes to the wrist, while a 12 V SO-101's shoulder already uses 88% of its rated torque on the bare arm (computed from [1][13]) | You will design the part yourself |
| SO-ARM101 on STS3250 (Fyrby Additive) | Six servos alone cost about $268 to $379 at the prices in [7], plus a leader | STEP files and print plates; metal-cased servos in the SO-101's shape [12] | Untouched since August 2025; no URDF, parts list or software [12] | You can write the LeRobot side |
| [SO-ARM 102](../robots/so-arm-102.md) | $342.40 in parts, $388.40 with filament [7]; $389 kit, unassembled [8] | Stiffer; parallel jaws; published tests; ROS 2; works with an SO-101 leader [5] | Alpha plugin; carbon-filled filament and 52.5 h of printing if you build it | Less flex, 300 g loads, ROS 2 |
| [AM-ARM200](../robots/am-arm200.md) | $387.77 in parts [9] | Six joints; longest reach; strongest here | Fork, no shared data, wrong URDF, kits sold only in China | Heavier or awkward objects |
| [Koch v1.1](../robots/koch-v1-1.md) | About $477 in parts, 2024 prices | Dynamixel servos; native in LeRobot | No published reach or payload; idle since 2024 | You own Dynamixel tools |

## How much work it is to build

For a leader and a follower together. Hours are what somebody wrote, not a test.

| Arm | Printing | Pieces | Screws and nuts | Tools | Putting together |
|---|---|---|---|---|---|
| [SO-101](../robots/so-101.md) | 8 to 16 h, says [a guide](https://roboticscenter.ai/hardware/so-101/setup) | 23, counted from its files | **145 screws of 2 kinds,** no nuts (counted in LeRobot's guide [4]) | one screwdriver, two tips | 3.5 h, with the parts printed before [17]; about 4 h, somebody else's estimate [18]; a shop says 3 to 6 h for one arm [19] |
| [SO-ARM 102](../robots/so-arm-102.md) | 52.5 h, carbon-filled plastic and PLA [7] | more, with bearings and steel rods | 144 screws of 5 kinds, 48 nuts, 68 screws from the servos' boxes, thread lock [7] | two hex keys, a screwdriver | not stated |
| [AM-ARM200](../robots/am-arm200.md) | about 20 h [9] | not counted | not counted | not counted | "about 60 minutes" for the pair, says its maker [9] |
| Seeed's and others' assembled kits | none | none | table clamps | none | plug in, set up, calibrate |

- **None of them needs solder;** the AM-ARM200 has heat-set inserts, which need a hot iron. The time goes into two things: screws, and setting the number of twelve servos one by one with the cable moved each time.
- **Where first builders lose their evening:** the wrong servo in the wrong joint, since the leader's three kinds look alike; a number set twice; 12 V in the leader; a cable that slips out while the arm moves. [Find a fault](find-a-fault.md) has them.
- **No printer?** Printed parts can be bought with the kits, or ordered for about $95 for both arms ([SO-101](../robots/so-101.md#cost-and-bom)).

## Add-ons for an SO-101

- **[Robonine's parallel gripper](../robots/robonine-parallel-gripper.md)**, about $50: two parallel
  jaws, an 84 mm opening and holders for common cameras. It adds about 71 g at the hand, which cuts
  what a 12 V SO-101 holds at half stall from 0.15 to 0.09 kg (computed on its page). Fit it for the
  shape of the object, not for more payload.
- **UMI-101**: records demonstrations with the SO-101's own gripper and wrist camera held in the
  hand, with no leader and no powered arm. It needs a cloud GPU account and pins LeRobot 0.6.1. Its
  author measured a path error of 9 to 10 mm on one arm and one table, and publishes no success rate
  for a policy [15].
- **What a stock SO-101 has done:** Panbot pours batter by script, then flips and plates the pancake
  with two ACT policies trained on 111 and 120 demonstrations; its authors report no success rate
  [16].

## When the answer changes

- **You already own a 7.4 V pair.** Keep it for light objects. If the shoulder sags, change the
  follower to 12 V servos with a 12 V 5 A supply; the leader stays as it is [1].
- **Seeed does not suit you.** The SO-101's README lists ten kit sellers across Europe, the US and
  Asia [1]. In China, Taobao also sells AM-ARM200 kits [9].
- **You can do without a leader.** LeRobot also teleoperates from a phone or a gamepad [4]; one
  SO-101 follower is $121.94 in parts [1].
- **You want a mobile robot.** Start from one built on these arms: [LeKiwi](../robots/lekiwi.md),
  [XLeRobot](../robots/xlerobot.md) or [AlohaMini](../robots/alohamini.md).
- **You need MoveIt.** Take the SO-ARM 102; with five joints, plan to positions rather than full
  poses ([Choose an arm motion planner](choose-an-arm-motion-planner.md)).
- **You need a kilogram, continuous work or a stated accuracy.** None of these arms fits. The next
  step is a CAN-motor arm such as the [AgileX PiPER](../robots/agilex-piper.md), 1.5 kg and ±0.1 mm
  by its maker.

## Sources

1. [SO-ARM100 repository: README with BOM and servo notes, SO-101 URDF](https://github.com/TheRobotStudio/SO-ARM100), accessed 2026-12-18
2. [Seeed SO-ARM101 Pro page and the kit pages it links](https://www.seeedstudio.com/SO-101-Low-Cost-AI-Arm-Kit-Pro-p-6427.html), accessed 2026-12-18
3. [Hiwonder SO-ARM101 page and its HX servo pages](https://www.hiwonder.com/products/lerobot-so-101), accessed 2026-12-18
4. [LeRobot 0.7.2: SO follower, motor bus, hardware and third-party docs](https://github.com/huggingface/lerobot), accessed 2026-12-18
5. [SO-ARM 102 repository: README, LeRobot notes, URDF and ROS 2 packages](https://github.com/roboninecom/SO-ARM102), accessed 2026-12-18
6. [SO-ARM 102 specifications and tests against the SO-101](https://github.com/roboninecom/SO-ARM102/blob/main/docs/specifications.md), accessed 2026-12-18
7. [SO-ARM 102 bill of materials](https://github.com/roboninecom/SO-ARM102/blob/main/docs/bom.md), accessed 2026-12-18
8. [Robonine SO-ARM102 kit page](https://robonine.com/shop/so-arm102-robotic-arm-kit/), accessed 2026-12-18
9. [AM-ARM repository: README, BOM and URDF](https://github.com/liyiteng/AM-ARM), accessed 2026-12-18
10. [lerobot_alohamini, the AM-ARM200's LeRobot fork](https://github.com/liyiteng/lerobot_alohamini), accessed 2026-12-18
11. [Juxi Technology lerobot-7dof: README, NOTICE and set-up notes](https://github.com/Juxi-Technology/lerobot-7dof), accessed 2026-12-18
12. [Fyrby Additive SO-ARM101-STS3250: README and files](https://github.com/FyrbyAdditive/SO-ARM101-STS3250), accessed 2026-12-18
13. [Feetech servo pages: ST-3215-C018 (linked) and ST-3250-C001 (its page 562636)](https://www.feetechrc.com/525603.html), accessed 2026-12-18
14. [LeRobot issue 3131: a Hiwonder SO-ARM101 follower disconnecting](https://github.com/huggingface/lerobot/issues/3131), accessed 2026-12-18
15. [UMI-101 repository: README and docs](https://github.com/walterjansma/umi-101), accessed 2026-12-18
16. [Panbot technical article](https://ispaik06.github.io/Panbot/), accessed 2026-12-18
17. [Classmethod: assembling the SO-ARM101 and teleoperation with LeRobot](https://dev.classmethod.jp/en/articles/lerobot-so-arm101-assembly-teleop/), accessed 2026-12-27
18. [LAplust: SO-101 arm setup](https://note.com/laplust/n/n1ce78dcea58b?hl=en), accessed 2026-12-27
19. [ThinkRobotics: review of the SO-101](https://thinkrobotics.com/blogs/product-reviews-buying-guides/thinkrobotics-lerobot-so-101-6-axis-robotic-arm-review-ai-ready-open-source-and-built-for-learning), accessed 2026-12-27
20. [SO-ARM 102 LeRobot plugin: pyproject.toml of 0.1.0a4](https://github.com/roboninecom/SO-ARM-102-Lerobot), accessed 2026-12-27
