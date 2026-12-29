---
type: part
name: Hiwonder and Yahboom bus servos
summary: "The bus servos of the robot kits from Hiwonder and Yahboom: which of them speak an old language of their own, which newer ones with a magnet inside speak that of Feetech's STS3215, which to take for an arm, a leg or a gripper, and where the maker's shop shows the wrong figures."
tags: [beginner-friendly, low-cost, lerobot, so-101]
keywords: [hiwonder, lewansoul, lx-16a, hx-20l, lx-15d, lx-224, htd-45h, htd-35h, htd-85h, hts-20h, hts-21h, hts-16l, hts-30hm, hts-35h, hx-06l, hx-08lcm, hx-10hm, hx-12h, hx-30hm, hx-35h, hx-35hm, hx-65hm, magnetic-encoder, buslinker, yahboom, yb-sd15m, yb-sd35m, yb-p15m, serial-bus-servo, half-duplex, protocol, robot-kit]
kind: bus-servo
alternatives: [feetech-sts3215, robotis-dynamixel-x, pwm-servo]
evidence: researched
last_verified: 2026-12-29
---

# Hiwonder and Yahboom bus servos

The servos in the arms, dogs and hexapods that Hiwonder and Yahboom sell as kits. Take them to repair or extend such a kit. For an arm of your
own the [STS3215](feetech-sts3215.md) costs about the same, has a rated torque in its sheet and works with [LeRobot](../../robot-learning/frameworks/lerobot.md) as it comes.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Bus servo**

| Model | Maker | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LX-16A | Hiwonder | 1.96 | 71 | 6-8.4 | 1.9 | — | — | 54 | 45.2 × 24.7 × 36.3 | TTL bus | [$16.99](https://www.hiwonder.com/products/lx-16a), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/lx-16a) | Torque and speed at 7.4 V; 1.67 N·m at 6 V. Turns 240°. The HX-20L is the same servo under its new name, says the maker's own note |
| HTD-45H | Hiwonder | 4.41 | 56 | 9-12.6 | 3 | — | — | 64 | 51.1 × 20.1 × 40 | TTL bus | [$24.99](https://www.hiwonder.com/products/htd-45h), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/htd-45h) | Torque and speed at 11.1 V. Turns 240° |
| HX-30HM | Hiwonder | 2.94 | 53 | 9-12.6 | 3 | — | 4,096 | 52 | 45 × 25 × 35 | TTL bus | [$19.99](https://www.hiwonder.com/products/hx-30hm), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hx-30hm) | At 11.1 V. Speaks the language of Feetech's STS servos, with the same registers, says the maker |
| HX-10HM | Hiwonder | 0.98 | 100 | 9-12.6 | 3 | — | 4,096 | 52 | 45 × 25 × 35 | TTL bus | [$17.99](https://www.hiwonder.com/products/hx-10hm), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hx-10hm) | At 11.1 V. Magnet inside, a full turn, 1,000,000 baud |
| HTS-30HM | Hiwonder | 2.94 | 37 | 9-12.6 | 1.8 | 397 | 4,096 | 46 | 40 × 20 × 40.5 | TTL bus | [$23.99](https://www.hiwonder.com/products/hts-30hm), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hts-30hm) | At 11.1 V. Size from its drawing; the table beside it repeats that of the HX-30HM. The figures stand only in a picture |
| HX-08LCM | Hiwonder | 0.78 | 167 | 6-8.4 | 4 | — | 4,096 | 20 | 23 × 20 × 38 | TTL bus | [$34.99](https://www.hiwonder.com/products/hx-08lcm), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hx-08lcm) | At 7.4 V. Dynamic torque 0.29 N·m, says the maker: plan with that. A plug of its own size, 1.25 mm. The HX-08LC beside it has a potentiometer and the old language |
| HX-65HM | Hiwonder | 6.37 | 53 | 9-12.6 | 5 | — | 4,096 | 143.5 | 45 × 25 × 70 | TTL bus | [$49.99](https://www.hiwonder.com/products/hx-65hm), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hx-65hm) | Stall at 12.6 V, 4.9 N·m at 9.6 V; speed at 11.1 V. The shop calls 4.9 N·m its rated torque, its manual asks for a load of a fifth to a third of stall. Counts from the manual; the shop writes 0 to 1500 and 115,200 baud |
| LX-15D | Hiwonder | 1.47 | 45 | 6-8.4 | 3 | — | — | 43 | 44 × 22.9 × 35.1 | TTL bus | [$16.99](https://www.hiwonder.com/products/lx-15d), 2026-12-29 | [2026-12-29](https://drive.google.com/file/d/10Wr35AD7jr6LkzBEe8R7cbzGlbPnnMh1) | At 7.4 V, by its manual. The text of the shop promises 17 kg·cm, the manual 15. Turns 240° |
| HX-12H | Hiwonder | 1.18 | 50 | 9-12.6 | 1.3 | — | — | 36.3 | 35.2 × 26.2 × 28.2 | TTL bus | [$16.99](https://www.hiwonder.com/products/hx-12h), 2026-12-29 | [2026-12-29](https://drive.google.com/file/d/1r_L8-aj1H0S94IMv0RAg3v7i0OkexT0r) | At 11.1 V, by its manual. The table in the shop is that of its sister for 7.4 V, the HX-06L. Turns 240° |
| HX-35H | Hiwonder | 3.43 | 56 | 9-12 | 3 | — | — | 52 | 45 × 24.7 × 36.3 | TTL bus | [$18.99](https://www.hiwonder.com/products/hx-35h), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hx-35h) | At 11.1 V. A sale price, $21.99 before. Three full cells have 12.6 V, over its 12. Turns 240° |
| HTS-21H | Hiwonder | 2.16 | 53 | 9.6-12.6 | 0.6 | 293 | — | 60 | 40 × 20 × 40.5 | TTL bus | [$15.99](https://www.hiwonder.com/products/hts-21h), 2026-12-29 | [2026-12-29](https://drive.google.com/file/d/1nJZM_WkVjR0zVJaJcs6BmASBPG5K-A7J) | At 12.6 V, by its data sheet; 1.18 N·m at 9.6 V. The table in the shop is that of its sister for 7.4 V, the HTS-16L. Turns 180° |
| HTS-35H | Hiwonder | 3.43 | 56 | 9-12.6 | — | — | — | 64 | 40 × 20.2 × 40.5 | TTL bus | [$21.99](https://www.hiwonder.com/products/hts-35h), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hts-35h) | At 11.1 V. The page gives a stall current of 1.3 A, less than half of the 3 A of its sister HTD-35H with the same torque: count with 3. Turns 240° |
| HTD-85H | Hiwonder | 8.34 | 50 | 9-14.8 | 5 | — | — | 153 | 65 × 30 × 62.2 | TTL bus | [$39.99](https://www.hiwonder.com/products/htd-85h), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/htd-85h) | At 11.1 V. Four full cells have 16.8 V, too much for it. Turns 240° |
| YB-SD15M | Yahboom | 1.47 | 33 | 6-7.4 | 3.2 | — | — | 50 | 58.4 × 20 × 40 | TTL bus | [$16.90](https://www.yahboom.store/products/15kg-serial-bus-servo), 2026-12-29 | [2026-12-24](https://www.yahboom.store/products/15kg-serial-bus-servo) | Torque and speed at 7.4 V. Turns 300° |
| YB-SD35M | Yahboom | 3.43 | 45 | 6-8.4 | 5 | — | — | 61.5 | 58.4 × 20 × 40 | TTL bus | [$19.90](https://www.yahboom.store/products/yb-sd35m), 2026-12-29 | [2026-12-24](https://www.yahboom.store/products/yb-sd35m) | Its page gives the torque without a voltage. Turns 270° |

**Servo adapter**

| Model | Maker | Supply (V) | Output (V) | Channels | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BusLinker V3.0 | Hiwonder | 5-14 | — | — | — | — | 10 | 42 × 33 × 15 | USB, UART, TTL bus | [$9.99](https://www.hiwonder.com/products/buslinker), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/buslinker) | Its supply must match the servos |
| Serial bus servo controller | Hiwonder | 6-12 | — | 40 | — | — | 21 | 58 × 42 | USB, UART, TTL bus | [$39.99](https://www.hiwonder.com/products/serial-bus-servo-controller), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/serial-bus-servo-controller) | Holds 230 movements of up to 510 steps. 9,600 baud to your board. Its supply must match the servos |
| TTL / USB debugging board | Hiwonder | — | — | — | — | — | — | — | USB, UART, TTL bus | [$7.99](https://www.hiwonder.com/products/hiwonder-ttl-usb-debugging-board), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hiwonder-ttl-usb-debugging-board) | The shop gives no figures. The picture shows BusLinker V2.2 with "6 to 8.4 V" printed on it, too little for servos with H; V2.5 in the maker's manual says 5 to 14 V. Read the print. For servos with a magnet take the V3.0 |
| Bus servo driver debugging board (YB-MNT02) | Yahboom | 7.4-12.6 | 6.3 | — | 1.2 | 2 | — | 50 × 35 × 12.5 | USB, UART, TTL bus | [$5.50](https://www.yahboom.store/products/yb-sd35m), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/yb-sd35m) | Choose the driver debugging board on the servo's page. It makes 6.3 V itself, for all servos together 1.2 A, 2 A at most: one blocked servo asks for 3.2 or 5 A |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above. Nobody here has had these servos on the bench.

## Which one

| Job | Take | Why, and what to know |
|---|---|---|
| Repair a kit | the same letters and number as on the label | the last letters decide: **`HM` has a magnet, `H` wants three lithium cells, `L` two.** An LX without letters wants two, an LX with `HV` three |
| A second arm beside a Hiwonder SO-ARM101 | HX-30HM, and HX-10HM for the arm that a hand moves | the pair in [its own kit](../../guides/choose-a-low-cost-arm.md) [10] |
| The same language in a standard servo's case | HTS-30HM | with a slower gear, and 1.8 A when it is blocked |
| Legs, wrists and a small walker on three cells | HX-12H | 36 g and two shafts |
| Close a gripper | HTS-21H | blocked, it takes only 0.6 A [12]. It still wears if it presses all day |
| A shoulder of a desk arm | HX-65HM, after you have asked for its [language](#which-language-each-one-speaks) | two motors on one shaft |
| Anything new with an arm that learns | none of the old family: a magnet and 4,096 steps, so an `HM` or an STS3215 | the old ones have 1,000 steps for 240° |

**Not in the table, because a neighbour does the same:** LX-224, 224HV, 225, 824 and 824HV, HTS-20L, 20H and 25L, HTD-30H and 35H, HX-06L, HX-08LC and HTS-30HS are sold too (2026-12-29). They are the old family in other cases and strengths. The HTS-30HS is the fast one,
0.10 s for 60°, for robot dogs, at twice the price.

## Which language each one speaks

All have three wires and look alike. What they say on the wire differs:

| Servo | A message begins with | Speed | Position |
|---|---|---|---|
| **Hiwonder's old family:** LX, HTS, HTD, HX with `L` or `H` | `0x55 0x55` [1][15] | 115,200 baud [2][3] | 0 to 1000 for 240° [3]; 180° on HTS-16L and 21H [12] |
| **Hiwonder with a magnet:** HX-30HM [16], HX-10HM [22], HX-08LCM [24]. HTS-30HM by its speed, its steps and its PC program; no document names its language | `0xFF 0xFF` | 1,000,000 baud [4] | 0 to 4095 for a full turn [4] |
| Hiwonder HX-35HM | **not clear.** Its manual and the shop give it the old one, `0x55 0x55` [17]. Hiwonder's own text for LeRobot, of June 2026, counts it to the new ones [22] | 115,200 baud [17], or 1,000,000 [22] | 0 to 1500 for a full turn [17], or 4,096 [22] |
| Hiwonder HX-65HM | **most likely the new one.** Hiwonder says so for LeRobot [22], the folder with its manual holds the document of the new language, and the manual connects to it at 1,000,000 baud; but the tables of the manual and the shop say 115,200 [18] | | 0 to 4095 in the manual, 0 to 1500 in the shop [18] |
| Yahboom YB-SD15M, YB-SD35M | `0xFF 0xFF`, in Yahboom's code for the 15 kg one [5] | 115,200 baud [6][7] | 96 to 4000 for 300° on the 15 kg one [6] |
| Feetech and Waveshare ST and SC | `0xFF 0xFF` [8] | up to 1 Mbaud | 0 to 4095 or 0 to 1023 |
| Dynamixel, new ones | `0xFF 0xFF 0xFD 0x00` [9] | up to 4.5 Mbaud | 0 to 4095 |

- **The HX-30HM is an STS3215 to a program.** Hiwonder's own driver for LeRobot uses Feetech's table of registers for it unchanged, even its model number, and says "the same register layout, resolution, baudrate table, sign-magnitude encoding, and protocol as the Feetech STS3215" [19]. That is the maker's
  word. Whether both may share one wire nobody has shown; set different numbers first, and try it with two servos.
- **Before you buy an HX-35HM or HX-65HM** ask Hiwonder for the language of the ones on its shelf, and try one alone before you hang it beside others.
- **A servo of the old family cannot understand a Feetech or Dynamixel program,** nor the other way round. Do not hang both families of Hiwonder on one wire either.
- **Yahboom's messages begin like Feetech's,** but at another speed and with other positions. No source says that the two may share a wire.
- **Hiwonder's [robot boards](../microcontrollers/robot-control-boards.md) speak only the old language** as they come: their program sends `0x55 0x55` [20]. An HX-30HM on their servo plug stays silent.

## Beside an STS3215 and a Dynamixel

For a desk arm. The makers' figures, at 11.1 to 12 V:

| Figure | HX-30HM | [STS3215, 12 V](feetech-sts3215.md) | [XL430-W250](robotis-dynamixel-x.md) | HTD-45H, old family |
|---|---|---|---|---|
| Stall torque | 2.94 N·m | 2.94 N·m | 1.4 N·m | 4.41 N·m |
| Rated torque in the sheet | **none.** The manual of its sister HX-35HM asks for a load of a fifth to a third of stall [17] | 0.98 N·m | none | none |
| Steps a turn | 4,096 (0.09°) | 4,096 | 4,096 | 1,000 for 240° (0.24°) |
| Play | no figure found | 0.77°, measured by one tester | — | no figure found |
| Heat | no test found | 48 °C after an hour with half as much again as its rating, by one tester | — | no test found |
| Bus | 1 Mbaud, one question to all servos at once [16] | the same | up to 4.5 Mbaud | 115,200 baud, one servo after the other |
| Reads back | position, speed, load, voltage, temperature, current [16] | the same | [see its page](robotis-dynamixel-x.md) | position, voltage, temperature [3] |

**What the slow bus costs:** to ask six servos of the old family for their place takes at least 7 ms (computed: 14 bytes each at 115,200 baud, without the pauses). That is enough for a kit that plays movements, and little for an arm that learns with 50 pictures a second.

## Using it

- **Adapter for the ones with a magnet:** the BusLinker V3.0. It starts at 1 Mbaud and has three kinds of plugs: PH 2.0, 5264 and one of 1.25 mm for the HX-08 [11]. **For the old family** Hiwonder sells the older TTL/USB board. **Read the print beside its power screws first:** the one in the shop's picture, V2.2, says 6 to 8.4 V; the V2.5 in the maker's manual says 5 to 14 V and is shown with an 11.1 V pack [25]. Only the second is for servos with `H`.
- **Without a computer:** the serial bus servo controller plays stored movements on up to 40 servos of the old family, started by a button, a gamepad or a line from your own board [21].
- **Hiwonder's adapters pass their supply on.** So 7.4 V for the ones with `L`, and 11.1 V for those with `H`.
- **Yahboom's board does not:** from 7.4 to 12.6 V it makes 6.3 V, 1.2 A all day and 2 A at most [7]. That is for giving numbers and trying one servo. A blocked YB-SD35M asks for 5 A, so an arm needs 7.4 V of its own on the
  servo wires, with only the signal and the ground from the board. The servos have less than their full torque at 6.3 V.
- **Give each servo its own number first.** Hiwonder's and Yahboom's all come as 1 [2][6].
- **BusLinker's jumpers:** on `Servo` and `USB` for a PC, on `Servo` and `TTL` for a microcontroller [11].
- **Code:** for the HX-30HM Hiwonder publishes [a library](https://github.com/Hiwonder/hiwonder-servo-sdk) for Python, ESP32, Raspberry Pi and STM32 under the MIT licence [16]. For the old family the code lies in a [folder on Google Drive](https://drive.google.com/drive/folders/1yaZ8iRYgWncdHPopioo7OYuHoGhrMxCi), one for each servo, with the protocol and drawings.
  We saw no licence in the list of files there.
- **LeRobot:** its own version has no driver for Hiwonder. The maintainers turned one down in July 2026, because they have no such servos to test with [22]. Hiwonder keeps [its own copy of LeRobot](https://github.com/Hiwonder/hiwonder-SoArm-101), Apache-2.0, last changed on 2026-07-09: there set `motor_model: hx30hm` [22]. Somebody who tried the servos with the
  plain LeRobot saw the arm run for some seconds and then lose its connection; at 30 in place of 60 rounds a second it happened less often. A second person reports the same, and nobody found the cause [14].

## Traps

- **The shop shows the wrong table on two pages.** That of the HX-12H is the table of the HX-06L, that of the HTS-21H the table of the HTS-16L: 7.4 V servos, with half the torque. The manuals and data sheets have the right figures, 9 to 12.6 V and 9.6 to 12.6 V [12][13], and they stand in our rows.
  **Who believes the shop gives the servo two cells, and it is weak or silent.** Look at the label: `H` means three cells.
- **LX-16A and HX-20L are one servo.** A note of the maker says that the name was changed and that all is the same [23]. The shop sells both, with different speeds and currents in their tables.
- **Three full cells are 12.6 V.** The HX-35H is given for 9 to 12 V, and the HTD-85H for 9 to 14.8 V, so four full cells with 16.8 V are too much for it.
- **"30 kg" is stall torque.** Plan with a quarter to a third of it. The shop calls 50 of the 65 kg·cm of the HX-65HM "rated", and its own manual asks for a fifth to a third [18].
- **Different plugs in one family.** PH 2.0 on most of the old ones, 5264 on those with a magnet, on the HTD-85H and, by its manual, on the HX-12H [13], 1.25 mm on the HX-08. The order is ground, supply, signal on the circuit diagrams of Hiwonder's boards [20]. Look at the print before you use a cable of another maker.
- **Do not set registers from the table in Hiwonder's library.** Some of its two-byte registers overlap, and it gives 8.0 V as the upper limit for a servo of 12 V [16]. Use the ready functions, or [Feetech's table](feetech-sts3215.md#using-it).
- **A potentiometer inside** has an end: 240° on the old family, 180° on the two for grippers, 300° on Yahboom's 15 kg servo [2][6]. Those with a magnet turn all the way round, and count up to seven turns until the power goes [4].
- **Yahboom's 15 kg servo has two names:** YB-SD15M in the text, YB-P15M on the label [6].

## Alternatives

- [Feetech STS3215](feetech-sts3215.md): the usual servo of open arms, with a rated torque in its data sheet.
- [Dynamixel X](robotis-dynamixel-x.md): dearer, with the best documents and force control.
- [Hobby PWM servos](pwm-servo.md): no bus, no position back.

## Sources

1. [LewanSoul Bus Servo Communication Protocol, 2017, in a Purdue University course's files](https://engineering.purdue.edu/477grp4/Team/journal/img%20-%20Juho/week6/Bus%20Servo%20Protocol.pdf), accessed 2026-12-24. LewanSoul is Hiwonder's old name
2. [Hiwonder: LX-16A](https://www.hiwonder.com/products/lx-16a), accessed 2026-12-29
3. [Hiwonder: HTD-45H](https://www.hiwonder.com/products/htd-45h), accessed 2026-12-29
4. Hiwonder: [HX-30HM](https://www.hiwonder.com/products/hx-30hm), [HX-10HM](https://www.hiwonder.com/products/hx-10hm), [HTS-30HM](https://www.hiwonder.com/products/hts-30hm) and [HX-08LCM](https://www.hiwonder.com/products/hx-08lcm), accessed 2026-12-29
5. [Yahboom: Raspberry Pi code for the YB-SD15M](https://github.com/YahboomTechnology/YB-SD15MBus-servo), accessed 2026-12-24
6. [Yahboom: YB-SD15M](https://www.yahboom.store/products/15kg-serial-bus-servo), accessed 2026-12-24
7. [Yahboom: YB-SD35M, with its board](https://www.yahboom.store/products/yb-sd35m), accessed 2026-12-29
8. [Waveshare docs: servo communication protocol](https://docs.waveshare.com/Servo_Communication_Protocol), accessed 2026-12-24
9. [ROBOTIS Docs: Dynamixel protocol 2.0](https://docs.robotis.com/docs/dxl/protocol/protocol2/), accessed 2026-12-24
10. [Hiwonder: LeRobot SO-ARM101](https://www.hiwonder.com/products/lerobot-so-101), accessed 2026-12-24
11. [Hiwonder docs: BusLinker V3.0](https://docs.hiwonder.com/projects/BusLinker/en/latest/docs/1_BusLinker_V3.0_Servo_Debugging_Board_User_Manual.html), accessed 2026-12-29
12. Hiwonder: HTS-21H, [data sheet](https://drive.google.com/file/d/1nJZM_WkVjR0zVJaJcs6BmASBPG5K-A7J) and [shop page](https://www.hiwonder.com/products/hts-21h), accessed 2026-12-29
13. Hiwonder: HX-12H, [manual](https://drive.google.com/file/d/1r_L8-aj1H0S94IMv0RAg3v7i0OkexT0r) and [shop page](https://www.hiwonder.com/products/hx-12h), accessed 2026-12-29
14. [LeRobot issue 3131: a follower arm with HX-30HM and HX-10HM disconnecting](https://github.com/huggingface/lerobot/issues/3131), accessed 2026-12-29
15. [Hiwonder: Bus Servo Communication Protocol, the old language](https://drive.google.com/file/d/172oStEYosrp2x6uglioAkQJCkd5LB4l3), accessed 2026-12-29
16. [Hiwonder: hiwonder-servo-sdk, with protocol and registers of the HX-30HM](https://github.com/Hiwonder/hiwonder-servo-sdk), accessed 2026-12-29
17. Hiwonder: HX-35HM, [manual](https://drive.google.com/file/d/1JCbnc6G8XTCNzcKYflGYqev_aHI-3cvF) and [shop page](https://www.hiwonder.com/products/hx-35hm), accessed 2026-12-29
18. Hiwonder: HX-65HM, [manual](https://drive.google.com/file/d/1JxbbrdNBN0gLBNzRKJ5nQ6iiiZraWn3B), [protocol](https://drive.google.com/file/d/1Hmsi7T1kv8GEkKbITF-445BR3ByM4LnK) and [shop page](https://www.hiwonder.com/products/hx-65hm), accessed 2026-12-29
19. [Hiwonder's copy of LeRobot: the table of its motors](https://github.com/Hiwonder/hiwonder-SoArm-101/blob/main/src/lerobot/motors/hiwonder/tables.py), accessed 2026-12-29
20. [Hiwonder: documents of the RRC Lite, with circuit diagram and program](https://drive.google.com/drive/folders/1z6TAcHH-v3K-ZPH04aTxfE3NwCIeg-rl), accessed 2026-12-29
21. [Hiwonder docs: serial bus servo controller](https://docs.hiwonder.com/projects/Bus-Servo-Controller/en/latest/docs/1.Bus_Servo_Controller_User_Manual.html), accessed 2026-12-29
22. [LeRobot pull request 3872: support for the HX-30HM, closed](https://github.com/huggingface/lerobot/pull/3872), accessed 2026-12-29
23. [Hiwonder: note on the name of the LX-16A](https://drive.google.com/file/d/1KOb2P5i6sJALNqsDclj1bjZRaKvfYm0y), accessed 2026-12-29
24. [Hiwonder: HX-08LCM, manual](https://drive.google.com/file/d/1iP5GTNQUzYPuWvmiTa6F_8oA6-cGY--9), accessed 2026-12-29
25. Hiwonder: the older TTL/USB board, [manual](https://drive.google.com/file/d/1liOVlRgcx69rsKCAUxYBpiz6yWEACgVZ) and [shop page](https://www.hiwonder.com/products/hiwonder-ttl-usb-debugging-board), accessed 2026-12-29
