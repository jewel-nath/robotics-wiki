---
type: guide
name: Parts for a desk arm
summary: One list to order for a printed arm that learns from you, the SO-101 with its leader arm - servos, boards, supplies and camera, with the reason why each fits the next, and the traps in their data sheets.
tags: [so-101, lerobot, leader-follower, beginner-friendly, 3d-printed, low-cost]
keywords: [parts-list, bill-of-materials, bom, shopping-list, what-to-buy, first-robot, compatible, desk-arm, sts3215, c001, c044, c046, c018, bus-servo-adapter-a, gst60a12, gst60a05, power-supply, u20cam]
question: Which parts do I order for a small robot arm on my desk, and do they fit each other?
options: [so-101, feetech-sts3215, servo-adapter, usb-camera]
recommendation: "The SO-101 pair: six 12 V STS3215 servos in the working arm, six 7.4 V ones with three kinds of gears in the arm you hold, one Waveshare adapter and one Mean Well supply for each arm. The same servos come cheaper as Seeed's servo kit, with two boards of its own; then add only the 12 V supply and the camera."
evidence: researched
last_verified: 2026-12-25
---

# Parts for a desk arm

One list, nothing to choose. It builds the [SO-101](../robots/so-101.md): a small arm that you move by hand, the **leader**, and a second one that copies it, the
**follower**. It is the arm that [LeRobot](../robot-learning/frameworks/lerobot.md) knows best. Another arm? [Choose a low-cost arm](choose-a-low-cost-arm.md).

## Short answer

- **Cheapest: the kit.** Seeed's *SO-ARM101 Servo Motor Kit* has the twelve servos of the list, two adapters, both USB cables, four clamps and two supplies for $249.90, or for
  $264.99 from its warehouse in the United States [1]. Add the 12 V supply and the camera from the list: **$283.29** together (computed from the lower price). A table on the kit's
  page says $189, but the shop does not sell it for that. Its adapters are not those of the list: [what that changes](#when-you-take-the-kit).
- **One by one: the list below.** It is dearer and comes from five shops, and each part can be bought again when it breaks.
- **You print the frame** or order it printed ([how](../robots/so-101.md#building-it)). Neither price has it.

## The list

<!-- models:start -->
| Pieces | Part | Why | Price of one |
|---|---|---|---|
| 6 | [STS3215, 12 V (ST-3215-C018)](../components/motors/feetech-sts3215.md), Feetech | All six joints of the arm that works, the follower. The 12 V one, because the 7.4 V one holds nothing extra at full reach | [$21.99](https://www.waveshare.com/st3215-servo.htm?sku=22414), 2026-12-25 |
| 1 | [STS3215, 7.4 V (ST-3215-C001)](../components/motors/feetech-sts3215.md), Feetech | Leader: the shoulder's lift. Its slow gears hold the arm's weight | [$20](https://www.seeedstudio.com/STS3215-19kg-cm-7-4V-Serial-Servo-p-6338.html), 2026-12-25 |
| 2 | [STS3215, 7.4 V, gears 1/191 (ST-3215-C044)](../components/motors/feetech-sts3215.md), Feetech | Leader: the turning base and the elbow | [$20](https://www.seeedstudio.com/Feetech-ST-3215-C044-Heavy-Duty-Servo-7-4V-1-191-Gear-Reduction-p-6460.html), 2026-12-25 |
| 3 | [STS3215, 7.4 V, gears 1/147 (ST-3215-C046)](../components/motors/feetech-sts3215.md), Feetech | Leader: both wrist joints and the trigger, which your fingers must turn easily | [$20](https://www.seeedstudio.com/Feetech-ST-3215-C046-Standard-Torque-Servo-7-4V-1-147-Gear-Reduction-p-6461.html), 2026-12-25 |
| 2 | [Serial bus servo driver board](../components/motor-drivers/servo-adapter.md), Waveshare | One for each arm, between its servos, its supply and the computer | [$4.99](https://www.waveshare.com/bus-servo-adapter-a.htm), 2026-12-24 |
| 1 | [GST60A12-P1J](https://www.meanwell.com/Upload/PDF/GST60A/GST60A-SPEC.PDF), MEAN WELL | Feeds the follower, and only the follower | [$19.40](https://www.digikey.com/en/products/detail/mean-well-usa-inc/GST60A12-P1J/7703712), 2026-12-25 |
| 1 | [GST60A05-P1J](https://www.meanwell.com/Upload/PDF/GST60A/GST60A-SPEC.PDF), MEAN WELL | Feeds the leader, and only the leader | [$19.40](https://www.digikey.com/en/products/detail/mean-well-usa-inc/GST60A05-P1J/7703709), 2026-12-25 |
| 1 | [U20CAM-720P](../components/sensors/usb-camera.md), InnoMaker | Looks at the gripper. The arm's makers publish a holder for a camera board of this size | [$13.99](https://www.inno-maker.com/product/u20cam-720p/), 2026-12-24 |
| 1 | [Mini One-Handed Bar Clamps, 4 pieces (77158)](https://www.rockler.com/rockler-mini-one-handed-bar-clamps-4-pack), Rockler | Four in a pack, two for each arm. An arm that is not clamped tips over | [$15.99](https://www.rockler.com/rockler-mini-one-handed-bar-clamps-4-pack), 2026-12-25 |
|  | **Sum** |  | **$330.70, 2026-12-24 to 2026-12-25** |

**Not in the sum:** two mains cords, IEC C13 with the plug of your country and an earth; two USB-C to USB-A cables that carry data; two M3 x 8 screws with nuts for the camera's holder; 1 kg of PLA+; and the [tools](../lab-tools/sets/build-an-so-101/README.md), a printer among them.
<!-- models:end -->

**Each price is that of the version in the row.** "STS3215" alone does not say which servo you get: order by the voltage and the gears. Waveshare's page opens with a price
range, and its lower end is the 7.4 V servo.
**The screws come with the servos:** each box has two horns, the screws and one cable [13].

## When you take the kit

Its two adapters are Seeed's own board [14], not Waveshare's. So four things differ:

- **Two screws in place of a socket.** Each supply plugs into a short cable from the kit, and the bare ends of that cable go under the screws [1][14]. Measure which one is plus, and
  pull at both. Seeed does not name the size of the cable's socket, so try the list's 12 V supply in it first.
- **Another jumper.** It chooses between USB and UART [14]: set it to USB. The two jumpers on **B** below are Waveshare's.
- **Another plate to print.** The arm's parts list names the plate for Waveshare's board. The one for Seeed's lies beside it: `Seeedstudio_Mounting_Plate_SO101.stl` [15].
- **Its own 12 V supply gives 2 A** [1], and the arm's makers ask for 5 A or more [9]. One blocked servo takes all of it. That is why the list's supply comes on top.

## Why they fit

| Pair | Voltage | Plug, bus, size | Current |
|---|---|---|---|
| Follower's servos and 12 V supply | 12 V within 3 % [2]; the servo takes 4 to 14 V [3] | through the adapter | the supply gives 5 A [2]. One servo takes 0.9 A at its rated load and 2.7 A blocked [3]: **two blocked servos are already 5.4 A** |
| Leader's servos and 5 V supply | 5 V within 5 % [2]. The C001 takes 4 to 7.4 V [4], the C044 and the C046 5 to 8.4 V [5][6]: 5 V is their lower edge, and below it they protect themselves. The arm's makers feed the leader with 5 V all the same [9]. LeRobot switches its force off [7], and your hand moves it | through the adapter | 6 A [2], far more than six servos that only report |
| Supply and adapter | the adapter is sold for 9 to 12.6 V; its document says that 5 to 8.4 V works too [8] | plug 5.5 x 2.1 mm, plus inside [2], into a socket of 5.5 x 2.1 mm [8] | — |
| Adapter and servos | it passes the supply on unchanged | one cable with three wires from servo to servo: ground, plus, data [3]. All speak at 1 Mbaud | each arm has a supply of its own |
| Adapter and computer | — | USB-C. Both jumpers on **B** [9]. USB moves no servo: without the supply nothing answers | — |
| Camera and gripper | 5 V from USB | a board of 32 x 32 mm, for which the arm's makers publish a [holder](https://github.com/TheRobotStudio/SO-ARM100/tree/main/Optional/SO101_Wrist_Cam_Hex-Nut_Mount_32x32_UVC_Module) [10] | a USB socket of its own, no hub |

**The gears belong to the joints.** Leader: shoulder lift 1/345 (C001), base and elbow 1/191 (C044), both wrists and trigger 1/147 (C046) [1]. Follower: six times 1/345.
Sort them before you set their numbers; they look the same.

## Traps

- **The two supplies look the same and their plugs are the same.** 12 V into the leader can burn it: the C044 and the C046 protect themselves only above 16 V [5][6]. Put red
  tape on the 12 V supply and on the follower's adapter. Measure with a meter before the first plug goes in.
- **One servo complains, five keep quiet.** On 12 V by mistake only the leader's shoulder lift, the C001, protects itself, from 8 V on [4]. Its light blinks red, and LeRobot says
  "Input voltage error!" or does not find it. One builder had set up the other five on 12 V without a word [16]. Pull the plug at once: all six had 12 V.
- **The first cable carries the whole arm,** the current of all six servos. A user computed that at full load this is more than its small plug bears [17]. Feel it in the first
  hour: a hot plug means too much load.
- **An arm that pushes lets go.** A servo that is held at 80 % of its stall torque for 2 seconds, or takes more than 2 A for 2 seconds, switches off until it gets a new
  position. Above 70 °C it switches off too [3]. That is no fault: something was too heavy or in the way.
- **A supply that is asked for too much switches off** and tries again by itself: from somewhere between 5.3 and 7.5 A (computed from 105 to 150 % of its power [2]). The whole arm drops at that moment. Never hold a load with the arm
  stretched out.
- **The arm falls when the power goes.** It has no brake and no stop button. Plug the 12 V supply into a socket strip with a switch that you can reach, and keep your hand and
  your face out from under the arm.
- **Set one servo at a time.** All leave the factory with the number 1 ([more](../components/motors/feetech-sts3215.md#using-it)).

## What nobody has tried

- **This exact list.** The servos, their gears and the adapter are those of the arm's own makers, and Seeed's kit pairs a 12 V follower with a 7.4 V leader too
  [1][9]. The two Mean Well supplies and this camera are our choice from their data sheets: nobody of this wiki has built the arm with them.
- **The data sheet of the C018,** the servo with Waveshare's figures, breaks off after its first pages. Its limits here are those of the C047 [3], which Seeed lists beside it for the
  same joints [12], with the same figures as Feetech's page of the C018 [11]. Waveshare does not say which of the two it sends.

## When the answer changes

- **You only want to try it with light things:** six C001 in the follower too, and a second 5 V supply in place of the 12 V one. Nothing can then be swapped. It holds
  [nothing extra at full reach](choose-a-low-cost-arm.md#strength-at-full-reach).
- **You do not want to build:** the same arm comes assembled, [compared here](choose-a-low-cost-arm.md#options-compared).
- **It shall drive around one day:** the same follower stands on the [LeKiwi](../robots/lekiwi.md). So the 12 V servos are the right ones.

Next: [the tools for the build](../lab-tools/sets/build-an-so-101/README.md), then [the arm's page](../robots/so-101.md#building-it).

## Sources

1. [Seeed: SO-ARM101 Servo Motor Kit, parts, supplies and prices](https://www.seeedstudio.com/SO-101-Low-Cost-AI-Arm-Kit-Pro-p-6427.html), accessed 2026-12-25; the price also in its [data sheet of 2026-12-03](https://files.seeedstudio.com/Bazaar/product_pdf/114993667.pdf)
2. [MEAN WELL: data sheet of the GST60A series, 2026-04-03](https://www.meanwell.com/Upload/PDF/GST60A/GST60A-SPEC.PDF), accessed 2026-12-25
3. [Feetech: data sheet of the ST-3215-C047, 12 V](https://files.seeedstudio.com/products/Feetech/108090003_FEETECH_ST-3215-C047-Datasheet.pdf), accessed 2026-12-25
4. [Feetech: data sheet of the STS3215, 7.4 V, 1/345](https://files.seeedstudio.com/wiki/reComputer-Jetson/lerobot/STS3215-C001-20230624.pdf), accessed 2026-12-25
5. [Feetech: data sheet of the ST-3215-C044](https://files.seeedstudio.com/products/Feetech/101090141_Feetech_ST-3215-C044_Datasheet.pdf), accessed 2026-12-25
6. [Feetech: data sheet of the ST-3215-C046](https://files.seeedstudio.com/products/Feetech/101090142_Feetech_ST-3215-C046_Datasheet.pdf), accessed 2026-12-25
7. [LeRobot 0.7.2: the SO leader](https://github.com/huggingface/lerobot/blob/main/src/lerobot/teleoperators/so_leader/so_leader.py), accessed 2026-12-25
8. [Waveshare docs: Bus Servo Adapter (A)](https://docs.waveshare.com/Bus_Servo_Adapter_A), accessed 2026-12-25
9. [SO-ARM100 README: parts lists](https://github.com/TheRobotStudio/SO-ARM100) and [LeRobot docs: SO-101](https://github.com/huggingface/lerobot/blob/main/docs/source/so101.mdx), accessed 2026-12-25
10. [SO-ARM100: wrist camera for a 32 x 32 mm module](https://github.com/TheRobotStudio/SO-ARM100/blob/main/Optional/SO101_Wrist_Cam_Hex-Nut_Mount_32x32_UVC_Module/README.md), accessed 2026-12-25
11. [Feetech: ST-3215-C018](https://www.feetechrc.com/525603.html), accessed 2026-12-25
12. [Seeed wiki: SO-ARM100 and 101, the servos of each joint](https://wiki.seeedstudio.com/lerobot_so100m_new/), accessed 2026-12-25
13. [Seeed: what comes with the C001](https://www.seeedstudio.com/STS3215-19kg-cm-7-4V-Serial-Servo-p-6338.html), and [Waveshare: picture of the ST3215's box](https://www.waveshare.com/st3215-servo.htm?sku=22414), accessed 2026-12-25
14. [Seeed: Servo Driver Board for LeRobot](https://www.seeedstudio.com/Servo-Driver-Board-for-LeRobot-p-6685.html), accessed 2026-12-25
15. [SO-ARM100: print files of the single parts](https://github.com/TheRobotStudio/SO-ARM100/tree/main/STL/SO101/Individual), accessed 2026-12-25
16. [LeRobot, issue 2387: one servo of the leader reports a voltage error](https://github.com/huggingface/lerobot/issues/2387), accessed 2026-12-25
17. [SO-ARM100, issue 132: the current through the chain](https://github.com/TheRobotStudio/SO-ARM100/issues/132), accessed 2026-12-25
