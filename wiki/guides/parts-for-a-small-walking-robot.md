---
type: guide
name: Parts for a small walking robot
summary: One list to order for a four-legged robot that fits on a hand and has a face, the hand-wired Sesame - servos that turn the right way, a brain, a converter, a battery and its charger, with the reason why each fits the next, and the traps that burn it or make it restart.
tags: [esp32, arduino, faces-screens, beginner-friendly, 3d-printed, low-cost]
keywords: [parts-list, bill-of-materials, bom, shopping-list, what-to-buy, first-robot, compatible, sesame, quadruped, robot-dog, mg90s, s2-mini, esp32-s2, s13v30f5, kcd1, ssd1306, oled, 14500-battery, brownout]
question: Which parts do I order for a small robot that walks, and do they fit each other?
options: [sesame, pwm-servo, voltage-converter, screen, battery]
recommendation: "The Sesame, wired by hand as its maker advises: MG90S servos of the 180° kind, an S2 Mini, a fixed 5 V converter for 3 A, and Bambu Lab's small 7.4 V pack with its own charger. You must be able to solder. Do not order its circuit boards older than V3.2."
evidence: researched
last_verified: 2026-12-25
---

# Parts for a small walking robot

One list, nothing to choose. It builds the [Sesame](../robots/sesame.md), a printed robot on four legs with a face, which you steer from your phone. It is the cheapest robot of
this wiki that walks. **You solder about 50 joints,** most of them close together (counted in the maker's drawing), so make [a first soldering bench](../lab-tools/sets/first-soldering-bench/README.md) and an
exercise before it.

Other robot dogs, and which one learns to walk: [Choose a robot dog](choose-a-robot-dog.md).

## Short answer

- **Order the list.** It follows the maker's own list for the hand-wired build [1], with one part changed: a converter with a fixed voltage in place of one that you set with a
  screw.
- **There is no kit to buy today:** the second round was sold out on 2026-12-25 [2].
- **Do not order the maker's circuit boards V1 to V3.1.** The maker calls them unreliable or not working. V3.2 is the current one; a firm has to assemble it [3].

## The list

<!-- models:start -->
| Pieces | Part | Why | Price of one |
|---|---|---|---|
| 10 | [MG90S servo, 180° (15024)](../components/motors/pwm-servo.md), Waveshare | Two for each of the four legs, and two spare ones, as the robot's maker advises | [$2.59](https://www.waveshare.com/mg90s-servo.htm), 2026-12-25 |
| 1 | [S2 Mini V1.0 with ESP32-S2FN4R2 (DEV-02-001)](https://electropeak.com/esp32-s2fn4r2-s2-mini-v1-0-wifi-development-board), ElectroPeak | The brain. It moves the servos and opens a web page to steer the robot | [$2.33](https://electropeak.com/esp32-s2fn4r2-s2-mini-v1-0-wifi-development-board), 2026-12-25 |
| 1 | [OLED 0.96 inch, 128x64, I2C, blue (DSP-8)](../components/displays-audio/screen.md), ProtoSupplies | The face | [$3.49](https://protosupplies.com/product/oled-0-96-128x64-i2c-blue-display/), 2026-12-25 |
| 1 | [S13V30F5 (4082)](../components/power/voltage-converter.md), Pololu | Makes 5 V for servos and brain from the battery, full or nearly empty | [$17.95](https://www.pololu.com/product/4082), 2026-12-24 |
| 1 | [14500 7.4 V 800 mAh Li-ion battery (PC003)](../components/power/battery.md), Bambu Lab | The pack for which the printed frame has its room | [$4.59](https://us.store.bambulab.com/products/14500-7-4v-800mah-li-ion-battery-1pcs), 2026-12-25 |
| 1 | [7.4 V lithium battery charger, XH2.54 (XB003)](../components/power/battery.md), Bambu Lab | Charges this pack, by its own plug | [$5.49](https://us.store.bambulab.com/products/7-4v-lithium-battery-charger-with-xh2-54-connector-1pcs), 2026-12-25 |
| 1 | [JST XH2.54 header, 2 pins, 5 pieces (CON-20)](../components/power/power-connector.md), ProtoSupplies | The socket for the battery's plug, so that you never cut the plug off. Five in a bag | [$0.59](https://protosupplies.com/product/jst-xh2-54-2-pin-male-connector/), 2026-12-25 |
| 1 | [Rocker switch, 3 pins, 10 A (1406)](../components/displays-audio/button-gamepad.md), Pololu | On and off. Its size is that of the opening in the cover, and it bears the current | [$1.75](https://www.pololu.com/product/1406), 2026-12-25 |
|  | **Sum** |  | **$62.09, 2026-12-24 to 2026-12-25** |

**Not in the sum:** a board with holes of 5 x 7 cm; 24 pins of 2.54 mm, cut from a strip; silicone wire of 22 AWG for the power and of 30 AWG for the signals; heat-shrink tube and small cable ties; 40 self-tapping screws M2 x 5 and 10 machine screws M2.5 x 5; a USB-C cable that carries data; PLA for 11 parts; and the [tools to solder](../lab-tools/sets/first-soldering-bench/README.md) and to print.
<!-- models:end -->

**Read the angle of the servo before you pay.** The same name, MG90S, is sold as turning 180°, 90° or without end. Only the 180° kind works here [1].
**Look at Pololu's stock first:** it takes orders for the converter even when it has none, and then you wait [5].
**Five shops send five parcels,** and the postage can cost more than the parts. The maker links to one big marketplace instead [1]. If you buy there, check four things: the servo
turns 180°, the converter gives 5 V and 3 A, the battery's plug is XH2.54, and the switch is made for an opening of 19 x 13 mm.

## Why they fit

| Pair | Voltage | Plug, size | Current |
|---|---|---|---|
| Battery and converter | the pack gives 8.4 V full and switches off at 5.8 V [4]. The converter takes 2.8 to 22 V and makes 5 V from all of it [5] | the battery's plug goes into the header with 2 pins of 2.54 mm. Do not cut the plug off: the charger needs it | at 3 A for the servos it takes up to 2.9 A from a nearly empty pack (computed, with 90 % efficiency). The pack gives **3 A** [4] and the header bears 3 A [6] |
| Converter and servos | 5 V; the servos take 4.8 to 6 V [7] | one rail for plus, one for ground, eight times three pins | the converter gives about 3 A for long and stops at 5.1 A [5]. A servo of this kind takes 0.12 to 0.25 A while it moves and up to 0.7 A blocked (measured by a shop on another MG90S [8]). **All eight blocked ask for 5.6 A,** so the program starts them one after the other, 20 ms apart [9] |
| Converter and S2 Mini | 5 V into the pin VBUS, never the battery's 7.4 V | one wire and ground | small |
| S2 Mini and servos | pulses of 3.3 V | pins 1, 2, 4, 6, 8, 10, 13 and 14 [9] | — |
| S2 Mini and screen | **3.3 V** from the pin 3V3 | I2C: data on pin 33, clock on pin 35 [9]. A board of 28 x 28 mm [10] | 10 mA [10] |
| Battery and frame | — | the frame of version v121 has the room for this pack [11] | — |
| Switch and cover | the battery's, 8.4 V at most | the opening in all three covers is 19.2 x 13 mm (measured by us in the print files [11]), the switch asks for 18.8 x 13 mm [16] | the battery's, up to 3 A. The switch is made for 10 A at 125 V AC [16]; its shop gives no figure for direct current |
| Charger and battery | made for each other [12] | plug XH2.54 | 0.5 A. The pack takes 0.8 A at most [4] |

## Traps

- **USB cable or battery, never both.** The pin VBUS of the S2 Mini is the USB plug itself, without a diode between [13]. With both in, the converter and your computer feed
  each other. Take the battery's plug out before you put the cable in.
- **There is no fuse.** The pack's own protection opens only at about 20 A [4], so a short between its plug, the switch and the converter can burn. Put heat-shrink over each joint
  there, and pull at it before the cover goes on.
- **Charge on a plain USB socket** of 5 V and 1 to 2 A. The maker warns of fire with a fast charger [12]. Stay beside it: [the rules for lithium cells](../components/power/battery.md#the-rules-that-prevent-a-fire).
- **Load the program with the servos unplugged.** They hang on the same 5 V, and your computer's USB socket is not made for them. To let the robot walk on a cable, use a USB
  charger that gives 5 V and 3 A [1].
- **Which wire of the battery is plus?** The plug does not say, and an older board of the maker had it the wrong way round [3]. Measure it. This converter survives swapped wires at its
  input [5]. Swapped behind it, they kill the S2 Mini and the servos.
- **The robot restarts when it walks:** the 5 V fell. Charge the pack, then raise "Motor Current Delay" on its web page [9]. Look for a leg that is blocked.
- **Feed the screen from 3V3,** not from 5 V as in the maker's drawing [14]. The shop says to use the voltage of the microcontroller [10], and that is 3.3 V. The maker's newer board
  does so too [14].
- **The converter with the blue screw,** in the maker's drawing, gives any voltage until you have set it, and a shop allows it only 1.5 A for long [15]. That is why another one stands in the list.
- **Rocker switches of two sizes have one name.** The maker says "KCD1" and links to a search for "KCD1 mini" [1]. The small kind is made for an opening of 13.5 x 8.5 mm and falls
  through the cover. One shop found besides that it sticks above 1 A [17]. Of the switch in the list, solder the middle pin and one outer pin.
- **The converter can get hot enough to burn you,** says Pololu [5]. Leave it some air, and keep it off the battery.
- **It walks until you say stop.** A walking command repeats until "STOP ALL" or a restart [9]. Try it on the floor.
- **The library ESP32Servo must be 3.0.9.** In newer ones a command for one servo moves others too [9].

## What nobody has tried

- **This exact list.** Sesame's maker and others build it with such parts, but the maker's list names kinds and not brands. Nobody of this wiki has built it with these.
- **The converter's place.** It is smaller than the usual one, 23 x 23 x 10 mm against 43 x 21 x 13 mm [5][15], but the frame has no holes for it. Fix it with tape that insulates.
- **The switch in its opening.** The opening is 0.4 mm longer than the switch asks for. Its clips should hold all the same. Press it in before you solder.
- **The end of the servo's way.** The program sends pulses of 732 to 2,929 µs [9], and Waveshare does not say what its servo bears. A servo that hums at one end pushes against its stop: make that
  number smaller in the program.
- **How long it walks.** Nobody has published a run time.

## When the answer changes

- **You do not want to solder:** wait for the next kit, or take a ready walker such as [Petoi's Bittle](../robots/petoi-nybble-bittle.md).
- **It shall keep its balance and learn to walk:** the [Open Duck Mini](../robots/open-duck-mini.md), with servos that know their angle, for about seven times the price.
- **It shall carry something:** not with these servos. [Choose a joint motor](choose-a-joint-motor.md).

Next: [the robot's page](../robots/sesame.md#building-it), then [the first time under power](../../playbooks/bringup.md).

## Sources

1. [Sesame: parts list](https://github.com/dorianborian/sesame-robot/blob/main/hardware/bom/README.md), accessed 2026-12-25
2. [Sesame: build kit](https://www.doriantodd.com/sesame/kit), accessed 2026-12-25
3. [Sesame: circuit boards and their state](https://github.com/dorianborian/sesame-robot/blob/main/hardware/pcb/README.md), accessed 2026-12-25
4. [Bambu Lab: 14500 7.4 V 800 mAh battery](https://us.store.bambulab.com/products/14500-7-4v-800mah-li-ion-battery-1pcs), accessed 2026-12-25
5. [Pololu: S13V30F5](https://www.pololu.com/product/4082), accessed 2026-12-25
6. [ProtoSupplies: JST XH2.54 header](https://protosupplies.com/product/jst-xh2-54-2-pin-male-connector/), accessed 2026-12-25
7. [Waveshare: MG90S servo](https://www.waveshare.com/mg90s-servo.htm), accessed 2026-12-25
8. [ProtoSupplies: a generic MG90S, 180°](https://protosupplies.com/product/servo-motor-micro-mg90s/), accessed 2026-12-25
9. [Sesame: firmware](https://github.com/dorianborian/sesame-robot/blob/main/firmware/README.md), accessed 2026-12-25
10. [ProtoSupplies: OLED 0.96 inch, I2C](https://protosupplies.com/product/oled-0-96-128x64-i2c-blue-display/), accessed 2026-12-25
11. [Sesame: printing guide](https://github.com/dorianborian/sesame-robot/blob/main/hardware/printing/README.md), accessed 2026-12-25
12. [Bambu Lab: charger with XH2.54 plug](https://us.store.bambulab.com/products/7-4v-lithium-battery-charger-with-xh2-54-connector-1pcs), accessed 2026-12-25
13. [LOLIN: drawing of the S2 Mini V1.0.0](https://wemos-docs.readthedocs.io/en/latest/_static/files/sch_s2_mini_v1.0.0.pdf), accessed 2026-12-25
14. [Sesame: wiring guide, with the drawing for the S2 Mini](https://github.com/dorianborian/sesame-robot/blob/main/docs/wiring-guide/README.md), accessed 2026-12-25
15. [ProtoSupplies: LM2596S module](https://protosupplies.com/product/lm2596s-adjustable-dc-dc-step-down-module/), accessed 2026-12-25
16. [Pololu: rocker switch, with its drawing](https://www.pololu.com/product/1406), accessed 2026-12-25
17. [ProtoSupplies: miniature rocker switch](https://protosupplies.com/product/miniature-rocker-switch-spst/), accessed 2026-12-25
