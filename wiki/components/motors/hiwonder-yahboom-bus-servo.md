---
type: part
name: Hiwonder and Yahboom bus servos
summary: "The bus servos of the robot kits from Hiwonder (LX, HTD and HX) and Yahboom (YB-SD): cheap and strong for their price, but each maker has a serial language of its own, so they need their own adapter and library and do not belong on a Feetech or Dynamixel bus."
tags: [beginner-friendly]
keywords: [hiwonder, lewansoul, lx-16a, htd-45h, hx-30hm, buslinker, yahboom, yb-sd15m, yb-sd35m, yb-p15m, serial-bus-servo, half-duplex, protocol, robot-kit]
kind: bus-servo
alternatives: [feetech-sts3215, robotis-dynamixel-x, pwm-servo]
evidence: researched
last_verified: 2026-12-29
---

# Hiwonder and Yahboom bus servos

The servos in the arms, dogs and hexapods that Hiwonder and Yahboom sell as kits. Take them to repair or extend such a kit. For a robot of your
own the [STS3215](feetech-sts3215.md) costs about the same and more software knows it.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Bus servo**

| Model | Maker | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LX-16A | Hiwonder | 1.96 | 71 | 6-8.4 | 1.9 | — | 54 | 45.2 × 24.7 × 36.3 | TTL bus | [$16.99](https://www.hiwonder.com/products/lx-16a), 2026-12-24 | [2026-12-24](https://www.hiwonder.com/products/lx-16a) | Torque and speed at 7.4 V; 1.67 N·m at 6 V. Turns 240° |
| HTD-45H | Hiwonder | 4.41 | 56 | 9-12.6 | 3 | — | 64 | 51.1 × 20.1 × 40 | TTL bus | [$24.99](https://www.hiwonder.com/products/htd-45h), 2026-12-24 | [2026-12-24](https://www.hiwonder.com/products/htd-45h) | Torque and speed at 11.1 V. Turns 240° |
| HX-30HM | Hiwonder | 2.94 | 53 | 9-12.6 | 3 | 4,096 | 52 | 45 × 25 × 35 | TTL bus | [$19.99](https://www.hiwonder.com/products/hx-30hm), 2026-12-24 | [2026-12-24](https://www.hiwonder.com/products/hx-30hm) | Torque and speed at 11.1 V |
| YB-SD15M | Yahboom | 1.47 | 33 | 6-7.4 | 3.2 | — | 50 | 58.4 × 20 × 40 | TTL bus | [$16.90](https://www.yahboom.store/products/15kg-serial-bus-servo), 2026-12-29 | [2026-12-24](https://www.yahboom.store/products/15kg-serial-bus-servo) | Torque and speed at 7.4 V. Turns 300° |
| YB-SD35M | Yahboom | 3.43 | 45 | 6-8.4 | 5 | — | 61.5 | 58.4 × 20 × 40 | TTL bus | [$19.90](https://www.yahboom.store/products/yb-sd35m), 2026-12-29 | [2026-12-24](https://www.yahboom.store/products/yb-sd35m) | Its page gives the torque without a voltage. Turns 270° |

**Servo adapter**

| Model | Maker | Supply (V) | Output (V) | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BusLinker V3.0 | Hiwonder | 5-14 | — | — | — | 10 | 42 × 33 × 15 | USB, UART, TTL bus | [$9.99](https://www.hiwonder.com/products/buslinker), 2026-12-24 | [2026-12-24](https://www.hiwonder.com/products/buslinker) | Its supply must match the servos |
| Bus servo driver debugging board (YB-MNT02) | Yahboom | 7.4-12.6 | 6.3 | 1.2 | 2 | — | 50 × 35 × 12.5 | USB, UART, TTL bus | [$5.50](https://www.yahboom.store/products/yb-sd35m), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/yb-sd35m) | Choose the driver debugging board on the servo's page. It makes 6.3 V itself, for all servos together 1.2 A, 2 A at most: one blocked servo asks for 3.2 or 5 A |
<!-- models:end -->

## Which language each one speaks

All have three wires and look alike. What they say on the wire differs:

| Servo | A message begins with | Speed | Position |
|---|---|---|---|
| Hiwonder LX-16A | `0x55 0x55` [1] | 115,200 baud [1][2] | 0 to 240° [2] |
| Hiwonder HTD-45H | not given on its page | 115,200 baud [3] | 0 to 1000 for 0 to 240° [3] |
| Hiwonder HX-30HM | not given on its page | 1,000,000 baud [4] | 0 to 4095 for a full turn [4] |
| Yahboom YB-SD15M, YB-SD35M | `0xFF 0xFF`, in Yahboom's code for the 15 kg one [5] | 115,200 baud [6][7] | 96 to 4000 for 300° on the 15 kg one [6] |
| Feetech and Waveshare ST and SC | `0xFF 0xFF` [8] | up to 1 Mbaud | 0 to 4095 or 0 to 1023 |
| Dynamixel, new ones | `0xFF 0xFF 0xFD 0x00` [9] | up to 4.5 Mbaud | 0 to 4095 |

- **An LX servo cannot understand a Feetech or Dynamixel program,** nor the other way round: the messages begin differently and are built
  differently.
- **Yahboom's messages begin like Feetech's,** but at another speed and with other positions. No source says that the two may share a wire.
- **The HX-30HM is the exception in Hiwonder's range.** Hiwonder puts it into its own SO-101 kit for LeRobot, with the BusLinker V3.0 as its
  adapter [10]. One owner reports that the follower arm loses its connection there [14].

## Using it

- **Adapter:** the BusLinker V3.0 is made for Hiwonder's servos with a magnetic encoder, such as the HX-30HM, and starts at 1 Mbaud [11]. For
  the LX and HTD servos Hiwonder sells a "TTL/USB debugging board". Yahboom has the one above.
- **Hiwonder's adapter passes its supply on.** So 7.4 V for the LX-16A, and 11.1 V for the HTD-45H and HX-30HM.
- **Yahboom's board does not:** from 7.4 to 12.6 V it makes 6.3 V, 1.2 A all day and 2 A at most [7]. That is for giving numbers and trying one servo. A blocked YB-SD35M asks for 5 A, so an arm needs 7.4 V of its own on the
  servo wires, with only the signal and the ground from the board. The servos have less than their full torque at 6.3 V.
- **Give each servo its own number first.** Hiwonder's and Yahboom's all come as 1 [2][6].
- **BusLinker's jumpers:** on `Servo` and `USB` for a PC, on `Servo` and `TTL` for a microcontroller [11].

## Traps

- **Hiwonder prints the wrong table on two pages.** Those of the high-voltage HTS-21H and HX-12H show the figures of the 7.4 V servos, 5 or 6 to
  8.4 V [12][13]. Ask before you buy or connect one. They have no row here for that reason.
- **Only stall torque is given.** Plan with a quarter to a third of it.
- **No force.** They report position, voltage and temperature, not current [2][3].
- **A potentiometer inside** has an end: 240° on the LX-16A, 300° on Yahboom's 15 kg servo [2][6]. The HX-30HM has a magnet and a full turn [4].
- **Yahboom's 15 kg servo has two names:** YB-SD15M in the text, YB-P15M on the label [6].

## Alternatives

- [Feetech STS3215](feetech-sts3215.md): the usual servo of open arms, with a rated torque in its data sheet.
- [Dynamixel X](robotis-dynamixel-x.md): dearer, with the best documents and force control.
- [Hobby PWM servos](pwm-servo.md): no bus, no position back.

## Sources

1. [LewanSoul Bus Servo Communication Protocol, 2017, in a Purdue University course's files](https://engineering.purdue.edu/477grp4/Team/journal/img%20-%20Juho/week6/Bus%20Servo%20Protocol.pdf), accessed 2026-12-24. LewanSoul is Hiwonder's old name
2. [Hiwonder: LX-16A](https://www.hiwonder.com/products/lx-16a), accessed 2026-12-24
3. [Hiwonder: HTD-45H](https://www.hiwonder.com/products/htd-45h), accessed 2026-12-24
4. [Hiwonder: HX-30HM](https://www.hiwonder.com/products/hx-30hm), accessed 2026-12-24
5. [Yahboom: Raspberry Pi code for the YB-SD15M](https://github.com/YahboomTechnology/YB-SD15MBus-servo), accessed 2026-12-24
6. [Yahboom: YB-SD15M](https://www.yahboom.store/products/15kg-serial-bus-servo), accessed 2026-12-24
7. [Yahboom: YB-SD35M, with its board](https://www.yahboom.store/products/yb-sd35m), accessed 2026-12-29
8. [Waveshare docs: servo communication protocol](https://docs.waveshare.com/Servo_Communication_Protocol), accessed 2026-12-24
9. [ROBOTIS Docs: Dynamixel protocol 2.0](https://docs.robotis.com/docs/dxl/protocol/protocol2/), accessed 2026-12-24
10. [Hiwonder: LeRobot SO-ARM101](https://www.hiwonder.com/products/lerobot-so-101), accessed 2026-12-24
11. [Hiwonder wiki: BusLinker V3.0](https://wiki.hiwonder.com/projects/BusLinker/en/latest/docs/1_BusLinker_V3.0_Servo_Debugging_Board_User_Manual.html), accessed 2026-12-24
12. [Hiwonder: HTS-21H](https://www.hiwonder.com/products/hts-21h), accessed 2026-12-24
13. [Hiwonder: HX-12H](https://www.hiwonder.com/products/hx-12h), accessed 2026-12-24
14. [LeRobot issue 3131: a Hiwonder SO-ARM101 follower disconnecting](https://github.com/huggingface/lerobot/issues/3131), accessed 2026-12-18
