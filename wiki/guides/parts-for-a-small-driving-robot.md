---
type: guide
name: Parts for a small driving robot
summary: One list to order for a round robot of 12 cm that maps a room and drives through it with ROS 2, the Makerspet Mini - lidar, board, ESP32, motors and body from one shop, with the reason why each fits the next, and the traps on the board and in the program.
tags: [ros2, micro-ros, esp32, lidar, beginner-friendly, low-cost]
keywords: [parts-list, bill-of-materials, bom, shopping-list, what-to-buy, first-robot, compatible, makerspet, kaia-ai, ld14p, bdc-30p, esp32e, n20, differential-drive, nav2, aa-battery]
question: Which parts do I order for a small robot that drives by itself, and do they fit each other?
options: [makerspet, 2d-lidar, dc-gear-motor, espressif-esp32]
recommendation: "The Makerspet Mini: an ESP32 on the maker's driver board, two N20 motors, an LD14P lidar and six AA cells, with ROS 2 on your PC. All parts come from one shop, and its build pack with the lidar and the printed body is cheaper than the parts one by one."
evidence: researched
last_verified: 2026-12-25
---

# Parts for a small driving robot

One list, nothing to choose and nothing to solder. It builds the [Makerspet Mini](../robots/makerspet.md), a round robot of 12 cm. It measures the room with a lidar, and your
PC draws the map and steers it. Its maker sells these parts together, wrote the program for exactly them, and has a free book of 209 pages for the build [1].

## Short answer

- **Order the pack:** *Arduino/ROS2 Self-Driving Robot 120mm Build Pack*, **$150** [1]. Its page asks three things: take "Battery Holder: 6xAA", "3D Printed Parts: Included" and
  "LiDAR: LDROBOT LD14P". Then all parts of the list are in it. With your own prints it costs $132. The page opens with $77: that one has neither lidar nor prints.
- **The list below** is for the day when a part breaks, or when you have some already.
- **Six alkaline AA cells** feed it. No lithium battery, no charger.

## The list

<!-- models:start -->
| Pieces | Part | Why | Price of one |
|---|---|---|---|
| 1 | [LD14P](../components/sensors/2d-lidar.md), LDROBOT | Measures the walls all round, for the map | [$59](https://makerspet.com/product/ldrobot-ld14p-lidar/), 2026-12-25 |
| 1 | [BDC-30P, driver board for a 30-pin ESP32](../components/microcontrollers/espressif-esp32.md), Maker's Pet | Holds the ESP32, drives both motors and makes 5 V and 12 V from the battery | [$35](https://makerspet.com/product/driver-board-for-esp32-doit-devkit-v1-brushed-dc-motors-and-lidar/), 2026-12-25 |
| 1 | [ESP32E 30-pin board (DEV-32E-30P)](../components/microcontrollers/espressif-esp32.md), Maker's Pet | The brain on the robot. It turns the wheels and sends the lidar's points over Wi-Fi | [$9](https://makerspet.com/product/esp32e-30-pin-development-board/), 2026-12-24 |
| 2 | [N20 encoder motor, 12 V, 200 rpm (JGA12-N20B)](../components/motors/dc-gear-motor.md), Maker's Pet | One for each wheel. Their sensors tell how far the robot has gone | [$10](https://makerspet.com/product/n20-encoder-motor-12v-200rpm/), 2026-12-25 |
| 2 | [Breakout cable for N20 encoder motors](../components/power/power-connector.md), Maker's Pet | From each motor to the board's screw terminals | [$1.49](https://makerspet.com/product/breakout-cable-for-n20-encoder-motors/), 2026-12-25 |
| 1 | [Breakout cable for the LD14P, 10 cm](../components/power/power-connector.md), Maker's Pet | From the lidar to the board's pins, as in the maker's pack. The lidar brings a longer one of 20 cm | [$1.49](https://makerspet.com/product/breakout-cable-for-ldrobot-ld14p-lidar/), 2026-12-25 |
| 2 | [43 mm wheel for an N20 motor](../components/mechanical/wheel-caster.md), Maker's Pet | The size that the firmware expects | [$3.50](https://makerspet.com/product/43mm-wheel-for-n20-motor/), 2026-12-25 |
| 1 | [N20 motor clamps, pair](../components/mechanical/frame-fastener.md), Maker's Pet | Holds both motors in line, so that the robot drives straight | [$2.50](https://makerspet.com/product/n20-motor-precision-clamps/), 2026-12-25 |
| 1 | [120 mm robot body](../components/mechanical/frame-fastener.md), Maker's Pet | Base, posts, caster and screws. Choose "6xAA" there. Print it yourself and save it | [$20](https://makerspet.com/product/120mm-robot-body/), 2026-12-25 |
| 1 | [3x2 AA battery holder](../components/power/battery.md), Maker's Pet | Feeds the board | [$3.50](https://makerspet.com/product/3x2-aa-battery-holder/), 2026-12-25 |
|  | **Sum** |  | **$160.47, 2026-12-24 to 2026-12-25** |

**Not in the sum:** six alkaline AA cells; a micro-USB cable that carries data, to load the program; a Wi-Fi network of 2.4 GHz; and a PC in that network, which runs ROS 2: with Windows and 8 GB of memory, or with Linux and 4 GB.
<!-- models:end -->

**Take the motors, wheels and lidar of the list,** not similar ones. The program knows the size of the wheels, the counts of the motors and the language of the lidar. The maker
says the same: other parts need other settings, and that is not for beginners [1].

## Why they fit

| Pair | Voltage | Plug, size | Current |
|---|---|---|---|
| Six AA cells and board | about 9 V. The board takes **6 to 10 V** as it is delivered [2] | two open wires into screw terminals, behind the board's own switch | with the lidar on it draws 0.24 A at rest and 0.45 A with both wheels turning freely (measured by the maker [3]). The board bears 3 A [2] |
| Board and ESP32 | it gives 5 V through a diode [4], so the USB cable may be in while the battery is on (our reading of the drawing) | two rows of 15 sockets for the 30-pin board [2] | — |
| Board and motors | it steps the battery **up to 12 V** by itself [2]. The motors are made for 12 V [5] | JST ZH with 6 pins at the motor, screw terminals at the board | 0.9 A for a blocked motor [5]. The board gives 3 A to both together and 2.2 A at most to one, and takes no more than 2 A from the battery for them [2] |
| Board and lidar | 5 V. The maker built this plug on the board for lidars, and the program knows this one [2] | JST GH with 4 pins to a row of pins of 2.54 mm | 0.3 A [6] of the 3.5 A that the board has at 5 V [2] |
| Motors, wheels and body | — | shaft of 3 mm with a flat side, wheel pressed on; both clamps are made for this body [7] | — |
| Wheels and weight | — | the maker guesses that a wheel carries 0.23 kg [8], and the robot weighs about 0.34 kg [1] | put nothing heavy on top |
| ESP32 and PC | — | the robot joins a Wi-Fi network of 2.4 GHz, not of 5 GHz. The PC is in the same network | — |

## Traps

- **Swapped battery wires can destroy the board** [2]. It has no protection against it. Measure with a meter at the open wires before you screw them in: red is plus.
- **No bigger battery.** A "12 V" pack or three lithium cells in a row are above the 10 V that the board takes as it is delivered. The maker says too that it will not work
  reliably [3]. Lithium AA cells are no way out: six fresh ones give up to 11 V (computed from 1.83 V each [10]).
- **No rechargeable lithium cells for a first robot.** The board was made for alkaline ones and has nothing that protects a lithium cell from running empty [3]. The program does not stop
  either: it only reports the voltage [9].
- **The robot drives on when the PC falls silent.** If the program on the PC ends while the Wi-Fi stays, the last speed keeps running [9]. Know where the switch on the board is,
  drive on the floor, never on a table and never near stairs.
- **A wheel can spin at full speed when you switch on,** before the program has the pins in hand [3]. Hold the robot in the air when you switch it on.
- **A blocked wheel burns its motor.** The board limits a motor to 2.2 A, and a blocked one takes only 0.9 A, so nothing switches it off. Lift the robot at once when it pushes
  against something. Leave a gap between the board's posts and the motors [3].
- **The Arduino package must be 2.0.17** for the ESP32. With 2.0.15 the lidar stays silent, and with 3.x the program does not compile [3].
- **Two versions of the board** differ in the pins of the lidar's plug [2]. Go by the names printed on your board, not by a photo.

## What nobody has tried

- **Nobody of this wiki has built it.** That the parts work together is the word of their maker, who sells them as one robot and shows it driving. We read the shop's pages, the
  drawing of the board and the program, and found no test by somebody else.
- **No measured run time.** The maker names only the current.
- **Rechargeable NiMH cells of AA size** give about 7.2 V, which the board's range allows. The maker says nothing about them, and nobody here has tried.

## When the answer changes

- **ROS 2 shall run on the robot itself,** or it shall carry a camera: the [example robot of the playbooks](../../playbooks/README.md) has a Raspberry Pi, a lithium pack, a fuse and a
  red button, at about three times the price. Nobody has built that one yet.
- **It shall carry an arm:** the base of the [LeKiwi](../robots/lekiwi.md), with the servos of the [desk arm](parts-for-a-desk-arm.md). One builder runs maps and navigation on it.
- **It shall carry something heavy or drive outside:** [Choose a base and its motors](choose-a-base-and-its-motors.md).

Next: [the robot's page](../robots/makerspet.md), then [the first time under power](../../playbooks/bringup.md).

## Sources

1. [Maker's Pet: 120 mm build pack, its versions and prices](https://makerspet.com/product/arduino-ros2-self-driving-robot-120mm-build-pack/), accessed 2026-12-25
2. [Maker's Pet: BDC-30P driver board](https://makerspet.com/product/driver-board-for-esp32-doit-devkit-v1-brushed-dc-motors-and-lidar/), accessed 2026-12-25
3. [Maker's Pet: build, power consumption and troubleshooting](https://makerspet.com/blog/bld-120mm-pack/), accessed 2026-12-25
4. [Drawing of the BDC-30P, version 1.1.3](https://github.com/makerspet/store/blob/HEAD/BDC-30P/v1.1.3/BDC_30P_v113_schematic.pdf), accessed 2026-12-25
5. [Maker's Pet: N20 encoder motor](https://makerspet.com/product/n20-encoder-motor-12v-200rpm/), accessed 2026-12-25
6. [Maker's Pet: LD14P lidar](https://makerspet.com/product/ldrobot-ld14p-lidar/), accessed 2026-12-25
7. [Maker's Pet: 120 mm robot body](https://makerspet.com/product/120mm-robot-body/) and [N20 clamps](https://makerspet.com/product/n20-motor-precision-clamps/), accessed 2026-12-25
8. [Maker's Pet: 43 mm wheel](https://makerspet.com/product/43mm-wheel-for-n20-motor/), accessed 2026-12-25
9. [Kaia.ai firmware for the ESP32, commit e4d159c](https://github.com/kaiaai/firmware/tree/e4d159c94321b1431e61f64f12c3a2da24cf2d19/kaiaai-esp32), accessed 2026-12-25
10. [Energizer: application manual of its lithium AA cells](https://data.energizer.com/pdfs/lithiuml91l92_appman.pdf), accessed 2026-12-25
