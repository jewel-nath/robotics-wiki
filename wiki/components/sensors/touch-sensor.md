---
type: part
name: Bumpers, touch and tactile skins
summary: "From a switch with a lever to a camera behind a soft pad: how a robot feels a wall, the ground, a hand or the slip of a cup, what each costs in work, and why a bumper is no safety device."
tags: [grasping, safety, so-101, action-policy]
keywords: [touch-sensor, tactile, bumper, limit-switch, end-stop, microswitch, foot-contact, capacitive, mpr121, gelsight, digit, anyskin, reskin, wowskin, paxini, skin, sen0705, sen0704, tactile-array, fsr, dfrobot]
kind: touch-sensor
alternatives: [force-sensor, distance-sensor]
evidence: researched
last_verified: 2026-12-24
---

# Bumpers, touch and tactile skins

Four different things carry this name: a switch, a field that feels skin, a soft skin with a magnet or an array inside, and a small camera that looks
at a gel from behind. The first two cost a few dollars, the others as much as a small arm.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rate (Hz) | Force (N) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| Snap-action switch, 16.7 mm lever (1402) | Pololu | — | — | — | 20 × 6.4 × 10.2 | contact | [$2.37](https://www.pololu.com/product/1402), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/1402) | Clicks at 0.9 N at most. Opens or closes, as you wire it |
| MPR121 board (1982) | Adafruit | — | — | 3-5 | — | I2C | [$7.95](https://www.adafruit.com/product/1982), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/1982) | Address 0x5A, and three others |
| WowSkin | WowRobo | — | — | — | — | I2C | [$209.99](https://openelab.com/products/wowrobo-robotics-enhanced-anyskin-premium), 2026-12-24 | [2026-12-24](https://openelab.io/products/wowrobo-robotics-enhanced-anyskin-premium), a seller's figures | With one skin, its magnet board and a small microcontroller board. The shop promises none of AnySkin's measured results for it |
| PX-6AX GEN3, Elite | PaXini Tech | up to 1000 | 25 | 3-5 | — | — | [$70.25](https://aifitlab.com/products/paxini-tech-px-6ax-gen3-multidimensional-tactile-sensor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/paxini-tech-px-6ax-gen3-multidimensional-tactile-sensor), a seller's figures | 25 N straight, 10 N sideways. The price is that of the Elite series; the others cost three to eight times as much, and a converter board comes on top |
| DIGIT | GelSight | — | — | — | — | USB | [$355](https://www.gelsight.com/product/digit-tactile-sensor/), 2026-12-24 | [2026-12-24](https://digit.ml/digit) | 4 to 6 weeks to wait |
| GelSight Mini | GelSight | — | — | — | — | USB | [$510](https://www.gelsight.com/product/gelsight-mini-system/), 2026-12-24 | [2026-12-24](https://www.gelsight.com/products/gelsightmini/) | The gel wears and is changed by hand. 4 to 6 weeks to wait |
| 4 x 8 tactile array (SEN0705) | DFRobot | 20-50 | 49 | 5 | — | Gravity, UART | [$15.90](https://www.dfrobot.com/product-3117.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0705) | A field of 20 x 10 mm. 0.2 to 49 N on each point, converted from 20 g to 5 kg. It gives raw numbers, not newtons, and no push from the side. Several on one serial line. The SEN0704 with 6 x 6 points on 15 x 15 mm was out of stock on 2026-12-29 |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| MPR121 board (1982) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/1982%20MPR121%20Stemma%20Breakout/1982%20MPR121Q%20QT.step) | 33.02 × 19.18 × 1.57 | 2 × Ø2.5, at (2.54, 2.67), (30.48, 2.67) | 2.96 above, 0 below | — |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| A bumper, the end of a rail | the snap-action switch | no program can break it. More than one in a row under a long printed bar |
| A foot that knows the ground | the same kind of switch in the sole | [Open Duck Mini](../../robots/open-duck-mini.md) has four |
| A robot that likes to be stroked | MPR121 with copper foil under a thin cover | twelve fields on one chip |
| Did the gripper take hold? | first the current of the servo, then a [film that feels pressure](force-sensor.md) | almost free |
| Where on the finger does it press, for little money? | 4 x 8 array, SEN0705 | 32 points on 20 x 10 mm, a film that is glued on. Raw numbers, 20 or 50 times a second [6] |
| Soft skin on an SO-101 | WowSkin | made for that hand, ready to screw on |
| Push and slip on a robot hand | PaXini PX-6AX | many points, with a direction |
| Shape and texture, for research | DIGIT, or GelSight Mini with a finer picture | the answer is a picture, so camera networks work on it |

- **Start without skin.** Most learned policies here use cameras and joint angles only. Add touch when the task fails because the hand cannot see.
- **AnySkin's idea** is that the skin and the electronics are apart, so a worn skin is changed like the case of a phone [1]. Its files are open.
- **DIGIT can be built** from its open design [2], or bought ready.

## Using it

- **Wire a switch so that a broken cable stops the robot:** use the contact that is closed at rest. The switch here has both [3].
- **Let the last few millimetres be soft.** A lever that is pressed past its end breaks. Give the bumper its own stop.
- **Debounce it:** a contact jumps for some milliseconds. Take the first edge for the stop, and wait before you believe that it is free again.
- **The bumper reaches the motors directly,** through the microcontroller, not through ROS on the computer.
- **Tactile cameras fill the USB.** Two DIGITs and two wrist cameras need sockets of their own: [USB cameras](usb-camera.md).

## Traps

- **A bumper is not a safety device.** It works after the robot has touched somebody. For people around a strong machine you need certified
  safety edges and an [emergency stop](../power/emergency-stop.md).
- **Magnets near a magnetic skin** change its numbers: other fingers, motors, a steel table. Read it at rest before each grasp and take that away.
- **A shop's kit is not the paper.** OpenELAB says that AnySkin's measured results are no promise for its WowSkin [4].
- **Gels and skins wear.** Plan spares, and record which piece was on when you collected data.
- **A film array feels pressure only,** no slip and no push from the side. Two points under the same weight may give two numbers: take the empty value away, and compare a point with itself.
- **PaXini's sensors need a converter board** that is bought apart [5].

## Alternatives

- [Force sensors](force-sensor.md): how hard, not where.
- [Distance sensors](distance-sensor.md): before it touches.

<!-- papers:start -->
## Papers

- **[AnySkin](../../papers/touch.md#anyskin),** 2024: Make the magnetic skin always alike and let it hold on by itself: then a worn skin is changed, and the trained policy still works.
- **[DIGIT](../../papers/touch.md#digit),** 2020: Film the back of a soft gel with a tiny camera: each touch becomes a picture that an ordinary camera network can read.
<!-- papers:end -->

## Sources

1. [AnySkin: project page](https://any-skin.github.io/), accessed 2026-12-24
2. [Meta AI: DIGIT](https://digit.ml/digit), accessed 2026-12-24
3. [Pololu: snap-action switch with 16.7 mm lever](https://www.pololu.com/product/1402), accessed 2026-12-24
4. [OpenELAB: WowSkin](https://openelab.io/products/wowrobo-robotics-enhanced-anyskin-premium), accessed 2026-12-24
5. [AIFITLAB: PaXini PX-6AX GEN3](https://aifitlab.com/products/paxini-tech-px-6ax-gen3-multidimensional-tactile-sensor), accessed 2026-12-24
6. [DFRobot wiki: 4 x 8 tactile array](https://wiki.dfrobot.com/sen0705), accessed 2026-12-29
