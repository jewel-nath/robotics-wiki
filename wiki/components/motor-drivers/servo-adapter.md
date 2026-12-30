---
type: part
name: Servo adapters
summary: "The boards between a computer and a bus of smart servos: Waveshare's and Feetech's for STS3215 arms such as the SO-101, ROBOTIS's U2D2 with its power hub for Dynamixel, and boards with a microcontroller of their own; which fits which servo, how the power gets in, and the faults that look like a dead servo."
tags: [lerobot, so-101, esp32, arduino, leader-follower]
keywords: [servo-adapter, bus-servo, serial-bus, ttl, half-duplex, rs485, bus-servo-adapter-a, feetech, sts3215, fe-urt-1, fe-urt-2, dynamixel, u2d2, u2d2-power-hub, usb2ax, usb2dynamixel, openrb-150, xiao, pca9685, pwm, latency-timer, usb-serial]
kind: servo-adapter
alternatives: [robotis-opencr, espressif-esp32]
evidence: researched
last_verified: 2026-12-24
---

# Servo adapters

Smart servos share one data wire that both sides speak on in turn. A computer cannot do that by itself: an adapter on USB does it. No
firmware is needed. The program on the computer moves the arm, as [LeRobot](../../robot-learning/frameworks/lerobot.md) does.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Servo adapter**

| Model | Maker | Supply (V) | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| U2D2 | ROBOTIS | — | — | 9 | 48 × 18 × 14.9 | USB, UART, TTL bus, RS485 | [$36.92](https://robotis.us/products/u2d2), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/parts/interface/u2d2/) | — |
| Serial bus servo driver board | Waveshare | 9-12.6 | — | — | 42 × 33 | USB, UART, TTL bus | [$4.99](https://www.waveshare.com/bus-servo-adapter-a.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/bus-servo-adapter-a.htm) | Waveshare's name for it is Bus Servo Adapter (A). Its supply must match the servos |
| U2D2 Power Hub Board | ROBOTIS | 3.5-24 | 10 | — | 48 × 57 | TTL bus, RS485 | [$21.85](https://robotis.us/products/u2d2-power-hub-board-set), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/parts/interface/u2d2_power_hub/) | The U2D2 itself is not in the set. 10 A at most for the whole board |
| FE-URT-1 | Feetech | — | — | — | — | USB, UART, TTL bus, RS485 | [$10](https://www.seeedstudio.com/Feetech-FE-URT-1-p-6705.html), 2026-12-24 | [2026-12-24](https://files.seeedstudio.com/Bazaar/product_pdf/100036057.pdf), a seller's figures | Up to 1 Mbaud |
| FE-URT-2 (FE-URT2-C001) | Feetech | — | — | — | — | USB, UART, TTL bus, RS485 | [$14.76](https://www.robotshop.com/products/feetech-fe-urt-2-usb-to-ttl-485-bus-programmer), 2026-12-24 | [2026-12-24](https://openelab.io/products/feetech-fe-urt2-debug-board), a seller's figures | Up to 1 Mbaud. Out of stock at this shop on 2026-12-24. The price has the US customs duty in it |
| Bus Servo Driver Board for XIAO | Seeed Studio | 5-12 | — | 15 | 42 × 25 | USB, UART, TTL bus | [$5.90](https://www.seeedstudio.com/Bus-Servo-Driver-Board-for-XIAO-p-6413.html), 2026-12-24 | [2026-12-24](https://www.seeedstudio.com/Bus-Servo-Driver-Board-for-XIAO-p-6413.html) | Its supply must match the servos |
| XIAO Bus Servo Adapter (114993612) | Seeed Studio | 5-12 | — | 15 | 42 × 25 | USB, UART, TTL bus, Wi-Fi, bluetooth | [$9.90](https://www.seeedstudio.com/XIAO-Bus-Servo-Adapter-for-XIAO-p-6397.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_bus_servo_adapter/) | Its supply must match the servos. You program the C3 yourself; for LeRobot over USB take the plain board. Cheaper than the board and the XIAO bought one by one |
| Servo Driver with ESP32 | Waveshare | 6-12 | — | — | 65 × 30 | USB, TTL bus, Wi-Fi, bluetooth | [$15.99](https://www.waveshare.com/servo-driver-with-esp32.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/servo-driver-with-esp32.htm) | Its supply must match the servos |
| USB2AX v3.2a | Xevelabs | — | — | — | 36 × 16 | USB, TTL bus | — | [2026-12-24](https://files.seeedstudio.com/Bazaar/product_pdf/105990016.pdf), a seller's figures | Its maker's site was empty on 2026-12-24. 1 Mbaud, no RS485, and it does not feed the servos |
| Bus Servo Driver HAT (A) | Waveshare | 9-25 | — | — | 65 × 57 | USB, UART, TTL bus, RS485, Wi-Fi | [$18.99](https://www.waveshare.com/bus-servo-driver-hat-a.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/bus-servo-driver-hat-a.htm) | Its supply must match the servos |

**Robot controller**

| Model | Maker | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | Pins | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OpenRB-150 | ROBOTIS | 1 | 48 | 32 | 256 | 24 | 3.3 | 3.7-12.6 | 66 × 25 | UART, I2C, SPI, USB, TTL bus | [$28.64](https://robotis.us/products/openrb-150), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/parts/controller/openrb-150/) | 3 A for all servo plugs together. RS485 servos need another board, 24 V ones a supply of their own |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| Serial bus servo driver board | [STEP](https://files.waveshare.com/wiki/Bus-Servo-Adapter-%28A%29/Bus%20Servo%20Adapter%20%28A%29_3D.zip) | 42.02 × 33.02 × 1.6 | 4 × Ø2.5, 37 × 28 apart, the first at (2.51, 2.51) | 11 above, 2 below | 0.79 past the lower edge |
| Servo Driver with ESP32 | [STEP](https://files.waveshare.com/wiki/Servo-Driver-with-ESP32/Servo_Driver_with_ESP32_STEP.zip) | 65 × 30.02 × 1.6 | 4 × Ø2.75, 58 × 23 apart, the first at (3.5, 3.51) | 7.3 above, 2.3 below | 0.89 past the left edge, 0.49 past the lower edge |
| Bus Servo Driver HAT (A) | [STEP](https://files.waveshare.com/wiki/Bus-Servo-Driver-HAT-%28A%29/Bus_Servo_Driver_HAT_%28A%29_3D.zip) | 57.02 × 65.02 × 1.6 | 4 × Ø3, 49 × 58 apart, the first at (3.51, 3.51) | 14.35 above, 5.2 below | 0.59 past the left edge, 0.14 past the lower edge |
| OpenRB-150 | [STEP](https://en.robotis.com/service/download.php?no=2121), a browser gets the file, a script gets a web page that forwards to it | 25 × 66 × 1.6 | 4 × Ø2.5, 20.5 × 61.5 apart, the first at (2.25, 2.25) | 8.85 above, 8.59 below | 0.19 past the left edge, 0.21 past the right edge, 0.89 past the lower edge. Seen from the underside: its pins are the 8.85 mm. The sockets and plugs on the upper side are the 8.59 mm |
<!-- models:end -->

## Which one

| Your servos | Take | Why |
|---|---|---|
| Feetech STS or SCS, 5 to 12 V, moved by a computer | **Waveshare Bus Servo Adapter (A)**, one for each arm | the usual one: [SO-101](../../robots/so-101.md), [LeKiwi](../../robots/lekiwi.md), [XLeRobot](../../robots/xlerobot.md) and more use it |
| Feetech with four wires (SMS, RS485), or both kinds | FE-URT-2 | it has a plug for each kind [1] |
| Feetech on RS485, or both kinds from one ESP32 | Waveshare Bus Servo Driver HAT (A) | TTL and RS485 plugs, 9 to 25 V [12] |
| Hiwonder HX-30HM and others with a magnetic encoder | Hiwonder BusLinker V3.0 | made for them, with all three sizes of their plugs: [Hiwonder and Yahboom bus servos](../motors/hiwonder-yahboom-bus-servo.md) |
| Hiwonder's older ones: LX, HTS, HTD, HX with `L` or `H` | Hiwonder's TTL/USB board | another language and 115,200 baud. For servos with `H` only a board with "5 to 14 V" printed on it: V2.2 says 6 to 8.4 V. Without a computer their serial bus servo controller plays stored movements: [the same page](../motors/hiwonder-yahboom-bus-servo.md#using-it) |
| Yahboom YB-SD | Yahboom's own board, for one servo at a time | it gives 2 A at most: [Hiwonder and Yahboom bus servos](../motors/hiwonder-yahboom-bus-servo.md#using-it) |
| Feetech, moved by a small board without a computer | Waveshare Servo Driver with ESP32, or Seeed's XIAO Bus Servo Adapter | the program runs on the board itself. Seeed's plain board takes any [XIAO](../microcontrollers/seeed-xiao.md) |
| Dynamixel with three or four wires | U2D2 with its power hub | TTL and RS485, up to 6 Mbaud [2] |
| Small Dynamixel XL330 or XL430 | the Waveshare board works too | [Koch v1.1](../../robots/koch-v1-1.md) uses one for each arm. Its designer found the U2D2 dear and slow to answer [3] |
| Dynamixel on a robot without a computer | OpenRB-150 | an Arduino board with four servo plugs, for up to 12.6 V [4] |
| Hobby servos with a pulse wire | the PCA9685 board | that is another kind of servo: see [PWM servo](../motors/pwm-servo.md) |

## Using it

- **The power goes in at the adapter, and the servos get it unchanged.** So it must fit the servos: 12 V into a chain of 7.4 V servos is
  too much. Waveshare's board says 9 to 12.6 V, and its documents add that 5 to 8.4 V works too [5].
- **The U2D2 feeds nothing** [2]. Its power hub does: 3.5 to 24 V, 10 A at most, and only one of its three power plugs at a time [6].
- **Waveshare's jumpers:** both on `B` for USB, on `A` for the pins of a Raspberry Pi or a microcontroller [7][8].
- **On those pins** connect RX to RX and TX to TX, not crossed as usual [7].
- **Count the current.** 253 servos may share the wire, but no plug feeds them all. Six stalled STS3215 ask for 16 A (computed from the
  servo's page). Feed a long chain at more than one place.
- **What is on Waveshare's board** [13]: the USB chip CH343P, two gates that turn the direction of the one wire, a transistor that saves it when plus and minus are swapped, **but only at the green screw terminal, not at the round socket,** and a surge clamp (SMAJ15CA)
  that guards the board itself: it begins at 16.7 V and lets 24 V through at its full current [18], more than a 12 V servo bears. The drawing says **"MAX: 6A"**. No fuse, no switch, and nothing between the ground of the servos and that of the computer.
- **The plug is the narrowest place.** The servos' three-pin plug, Molex 5264, is made for 3 A with 22 AWG wire, 2 A with 26 AWG [14], and the first plug of a chain carries the current of all servos behind it. An arm of six
  STS3250 took 1.26 A on average and 3.28 A at its peak with 300 g [15]. **Use both servo plugs of the board:** base and shoulder on one, the rest of the arm on the other.
- **Estimate the current** of an STS3215 at 12 V: `0.18 A + 2.52 A · torque / stall torque`. The team that drives two arms on a wagon used this sum to give each servo bus a torque limit that keeps it under its
  5 or 10 A: a "virtual fuse" [16]. **Take it as an upper bound:** on a bench an STS3215 held 22 kg·cm with 0.75 A, where the sum says 2.0 [19], and 10 kg·cm with "well below 1 A" [17]. A real fuse still belongs in the wire.
- **Faster answers:** set the USB serial port's `latency_timer` to 1 ms. ROBOTIS asks for it [2] and ALOHA's authors do it in a udev rule [9].

## Traps

- **No servo answers.** Look in this order: is the servo supply on, are the jumpers on `B`, do all servos have the same speed, does each
  have its own number? New servos all come with the same one, so set them one by one.
- **The arm vanishes behind a USB hub.** [XLeRobot-Pro](../../robots/xlerobot-pro.md) did not find its two adapters through a hub that also
  carried the camera, and ALOHA's authors forbid a hub for the arms [9]. Use the computer's own sockets.
- **Left and right arm change places** after a restart, because `ttyACM0` goes to the first one found. Name each adapter by its serial
  number in a udev rule, as ALOHA does [9].
- **The barrel plug fits and is the wrong one.** Waveshare's jack is 5.5 x 2.1 mm, the plug of a Jetson Orin Nano kit 5.5 x 2.5 mm [10].
- **Do not mix ST and SC servos** on one board, says Waveshare [11].
- **OpenRB-150:** all servo plugs together give 3 A, and the USB port only 0.5 A [4]. Its pins bear 3.3 V, no more.
- **A braking arm feeds back.** The turning motor of one STS3215 holds about 0.3 J at full speed (computed from [the inertia that Rhoban identified](https://github.com/Rhoban/bam)); a supply cannot take it back, and a 12 V STS3215 bears 14 V. The gears
  eat most of it; the clamp on Waveshare's board begins too late to help. We found nobody who has measured it. An adapter of your own needs a large capacitor (4,700 µF keep half of that energy under 15 V, computed) or a switch that burns the surplus in a resistor.
- **No emergency stop.** An adapter only passes power on. Put the [switch](../power/emergency-stop.md) in front of it:
  [Size the power and the emergency stop](../../guides/size-the-power-and-the-emergency-stop.md).

## Alternatives

- [ROBOTIS OpenCR](../microcontrollers/robotis-opencr.md): Dynamixel plugs, a motion sensor and a stronger chip on one board.
- [Classic ESP32](../microcontrollers/espressif-esp32.md): Waveshare's General Driver has a servo bus and drivers for two wheels.
- **A board of your own:** [ToddlerBot](../../robots/toddlerbot.md) and [Aero Hand Open](../../robots/aero-hand-open.md) publish theirs.
- The servos themselves: [Feetech STS3215](../motors/feetech-sts3215.md), [Dynamixel X](../motors/robotis-dynamixel-x.md).

## Sources

1. [OpenELAB: Feetech FE-URT2-C001](https://openelab.io/products/feetech-fe-urt2-debug-board), accessed 2026-12-24
2. [ROBOTIS Docs: U2D2](https://docs.robotis.com/docs/parts/interface/u2d2/), accessed 2026-12-24
3. [Low-cost robot arm README, by Alexander Koch](https://github.com/AlexanderKoch-Koch/low_cost_robot), accessed 2026-12-24
4. [ROBOTIS Docs: OpenRB-150](https://docs.robotis.com/docs/parts/controller/openrb-150/), accessed 2026-12-24
5. [Waveshare docs: Bus Servo Adapter (A)](https://docs.waveshare.com/Bus_Servo_Adapter_A), accessed 2026-12-24
6. [ROBOTIS Docs: U2D2 Power Hub](https://docs.robotis.com/docs/parts/interface/u2d2_power_hub/), accessed 2026-12-24
7. [Waveshare docs: wiring of the Bus Servo Adapter (A)](https://docs.waveshare.com/Bus_Servo_Adapter_A/Product-Wiring-Example), accessed 2026-12-24
8. [LeRobot docs: SO-101](https://github.com/huggingface/lerobot/blob/main/docs/source/so101.mdx), accessed 2026-12-24
9. [ALOHA README: USB ports, hubs and names](https://github.com/tonyzhaozh/aloha), accessed 2026-12-24
10. [Haller hardware inventory](https://github.com/oscardvs/haller_ws/blob/main/docs/hardware_inventory.md), accessed 2026-12-24
11. [Waveshare: Bus Servo Adapter (A), shop page](https://www.waveshare.com/bus-servo-adapter-a.htm), accessed 2026-12-24
12. [Waveshare: Bus Servo Driver HAT (A)](https://www.waveshare.com/bus-servo-driver-hat-a.htm), accessed 2026-12-24
13. [Waveshare: schematic of the Bus Servo Adapter (A)](https://files.waveshare.com/wiki/Bus-Servo-Adapter-(A)/Bus%20Servo%20Adapter%20(A)-Sch.pdf), accessed 2026-12-27
14. [Molex: Mini-SPOX 5264 catalogue page, current by wire size](https://www.rcscomponents.kiev.ua/datasheets/mx5264-n.pdf), at a distributor, accessed 2026-12-27
15. [SO-ARM 102: specifications and tests](https://github.com/roboninecom/SO-ARM102/blob/main/docs/specifications.md), accessed 2026-12-27
16. [Shaw and others: Cutting the Cord, equations 2 and 3 and table III](https://arxiv.org/abs/2603.09051), accessed 2026-12-27
17. [Robonine: testing of the STS3215](https://robonine.com/testing-of-feetech-sts3215-servomotor-backlash-repeatability-and-torque/), accessed 2026-12-27
18. [Diodes Incorporated: SMAJ series data sheet](https://www.diodes.com/assets/Datasheets/ds19005.pdf), accessed 2026-12-28
19. [Robonine: practical comparison of smart serial servo motors](https://robonine.com/smart-serial-servo-motor-comparison-robotics/), accessed 2026-12-27
