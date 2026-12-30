---
type: part
name: Hobby PWM servos (SG90, MG90S, MG996R)
summary: The cheapest way to turn something to an angle, from the 9 g SG90 (0.18 N·m) to the 55 g MG996R (1.1 N·m), set by one pulse wire; good for desk robots, faces and small legs, with no way to know where the joint really is, unless you take one with a feedback wire.
tags: [beginner-friendly]
keywords: [op-amp, voltage-follower, potentiometer, robot-dog, pwm-servo, hobby-servo, sg90, mg90s, mg996r, towerpro, pca9685, maestro, fs90-fb, fs5115m-fb, position-feedback, education, desk-robot, ser0044, ser0047, ser0049, ser0043, clutch, continuous-rotation, dfrobot, yahboom, 25kg, ip66, 24-channel, hexapod]
kind: pwm-servo
alternatives: [feetech-sts3215, robotis-dynamixel-x]
evidence: researched
last_verified: 2026-12-30
---

# Hobby PWM servos (SG90, MG90S, MG996R)

Motor, gears and a small controller in a plastic box: the length of a pulse sets the angle. They move the faces, ears and legs of desk
robots such as [Sesame](../../robots/sesame.md) and [Petoi's cats and dogs](../../robots/petoi-nybble-bittle.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**PWM servo**

| Model | Maker | Rated torque (N·m) | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Rated current (A) | Stall current (A) | Gear ratio | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SG90 | TowerPro | — | 0.18 | 100 | 4.8 | — | — | — | 9 | 23 × 12.2 × 29 | PWM | — | [2026-12-24](https://towerpro.com.tw/product/sg90-7/) | Torque at 4.8 V; 0.10 s for 60°. No shop that names TowerPro as the maker showed a price in USD on 2026-12-25 |
| MG90S | TowerPro | — | 0.18 | 100 | 4.8 | — | — | — | 13.4 | 22.8 × 12.2 × 28.5 | PWM | [$3.06](https://www.readymaderc.com/products/details/86506-towerpro-mg90s-metal-gear-servo-90-degree-rotation), 2026-12-25 | [2026-12-24](https://towerpro.com.tw/product/mg90s-3/) | Torque at 4.8 V; 0.10 s for 60°. The shop of this price sells it as turning 90°, so it is not for legs that need 180° |
| MG996R | TowerPro | — | 1.08 | 53 | 4.8-6.6 | — | 1.4 | — | 55 | 40.7 × 19.7 × 42.9 | PWM | — | [2026-12-24](https://towerpro.com.tw/product/mg996r/) | Torque at 6 V, 0.92 N·m at 4.8 V; 0.19 s for 60° at 4.8 V. No shop that names TowerPro as the maker showed a price in USD on 2026-12-25 |
| SG92R | TowerPro | — | 0.25 | 100 | 3-6 | — | — | — | 9 | 23 × 11 × 29 | PWM | [$5.95](https://www.adafruit.com/product/169), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/169), a seller's figures | Speed at 4.8 V; 0.1 s for 60° |
| MG90D | TowerPro | — | 0.21 | 100 | 4.8-6 | — | — | — | 13.4 | 22.8 × 12.2 × 28.5 | PWM | [$9.95](https://www.adafruit.com/product/1143), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/1143), a seller's figures | Torque and speed at 4.8 V; 0.1 s for 60° |
| Standard servo, metal gears (1142) | Adafruit | — | 1 | 62.5 | 4.8-6 | — | — | — | 62.4 | 40.7 × 19.7 × 42.9 | PWM | [$19.95](https://www.adafruit.com/product/1142), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/1142) | Torque and speed at 6 V; 0.16 s for 60°. Its label reads TowerPro MG995R |
| FS90-FB | Feetech | — | 0.15 | 100 | 4.8-6 | — | 0.6 | — | 13 | 23.2 × 12.5 × 22 | PWM, analog | [$12.26](https://www.pololu.com/product/3436), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/3436), a seller's figures | Torque and speed at 6 V; 0.10 s for 60° |
| FS5115M-FB | Feetech | — | 1.52 | 50 | 4.8-6 | — | — | — | 62 | 40.8 × 20.1 × 39 | PWM, analog | [$35.77](https://www.pololu.com/product/3443), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/3443), a seller's figures | Torque and speed at 6 V; 0.20 s for 60° |
| 25 kg digital servo with magnetic encoder (SER0066) | DFRobot | 0.83 | 2.45 | 66 | 5-8.4 | 1.2 | 3.5 | 275 | — | — | PWM | [$21.90](https://www.dfrobot.com/product-2789.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-2789.html) | Torque and speed at 7.4 V. The encoder works inside only: it reports nothing |
| MG90S servo, 180° (15024) | Waveshare | — | 0.2 | 91 | 4.8-6 | — | — | — | 12.2 | 22.8 × 12.2 × 28.5 | PWM | [$2.59](https://www.waveshare.com/mg90s-servo.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/mg90s-servo.htm) | Torque and speed at 4.8 V; 0.11 s for 60°. Other shops sell an MG90S that turns 90° or without end: read the angle before you buy |
| DSS-M15S 270° servo with feedback (SER0044) | DFRobot | — | 1.18 | 62.5 | 4.8-7.2 | — | 1.76 | 310 | — | 54.5 × 20 × 47.5 | PWM, analog | [$15.90](https://www.dfrobot.com/product-1709.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/ser0044) | At 7 V. "15 kg" in its name, 12 in its table. The angle comes as 0 to 3.3 V, right for an ESP32. Metal gears |
| 9 g metal servo with feedback, 180° (SER0047) | DFRobot | — | 0.15 | 100 | 4.8-6 | — | 1.1 | — | 12 | 22.9 × 12.2 × 32.5 | PWM, analog | [$6.90](https://www.dfrobot.com/product-1971.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-1971.html) | At 6 V. Brown is the feedback wire, not ground as on most small servos: black is ground, white the pulse. The shop does not say how high the voltage on the feedback wire goes: measure it before a 3.3 V pin. The SER0046 turns 270° |
| 9 g clutch servo, 180° (SER0049) | DFRobot | 0.05 | 0.2 | — | 4.8-6 | — | 0.8 | — | — | — | PWM | [$5](https://www.dfrobot.com/product-2120.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2120.html) | At 6 V. Blocked for 5 seconds it switches its motor off, says the maker. The SER0053 turns 300° and is weaker |
| 9 g servo that turns without end (SER0043) | DFRobot | — | 0.13 | 130 | 4.8-6 | — | 1 | — | 9 | 22.6 × 12.2 × 27.3 | PWM | [$3.90](https://www.dfrobot.com/product-1579.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-1579.html) | At 6 V. It does not know its angle and cannot be told to go to one |
| 25 kg metal digital servo, 180° | Yahboom | — | 3.14 | 59 | 6-7.4 | — | 6 | — | 70 | — | PWM | [$17](https://www.yahboom.store/products/high-torque-servo), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/high-torque-servo) | Torque, speed and current at 7.4 V. 25 kg in its name, 32 in its table. Two full lithium cells give 8.4 V, more than its limit. IP66 by the maker. Its sister of 20 kg stalls at 2.75 N·m with 3.6 A, $15, and is also made with 270°, $17. The one of 15 kg was sold out |
| HPS-0127 | Hiwonder | — | 0.18 | 200 | 7.4-8.4 | — | 1 | 195 | 9 | 23.9 × 12 × 24 | PWM | [$5.99](https://www.hiwonder.com/products/hps-0127), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hps-0127) | At 7.4 V, by the table of its page; the text says 1.5 kg·cm and 270° in place of 1.8 and 280°. The same with two shafts, HPD-0127, costs as much |
| LFD-01M | Hiwonder | — | 0.18 | 83 | 4.8-6 | — | 1.1 | 324 | 13.5 | 22.3 × 12 × 23.2 | PWM | [$6.99](https://www.hiwonder.com/products/lfd-01m), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/lfd-01m) | At 6 V. Blocked for 5 s it falls to 80 mA, says the maker. With plastic gears, as LFD-01, $4.99: that one switches off |
| HPS-2518 | Hiwonder | — | 2.45 | 50 | 6-8.4 | — | 3 | — | 68 | 40 × 20 × 40.5 | PWM | [$18.99](https://www.hiwonder.com/products/hps-2518mg), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hps-2518mg) | At 7.4 V. Turns 180°. For 270° take the HPS-2527, $1 more |
| HPS-4518SG | Hiwonder | — | 4.41 | 77 | 5-8.4 | — | 5.8 | 342 | 60 | 40 × 20 × 40.5 | PWM | [$28.99](https://www.hiwonder.com/products/hps-4518sg), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hps-4518sg) | At 7.4 V; 3.43 N·m at 5 V. Turns 180°. For 270° take the HPS-4527SG, $1 more |

**Servo adapter**

| Model | Maker | Supply (V) | Channels | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| PCA9685 16-channel servo driver (815) | Adafruit | — | 16 | — | — | I2C, PWM | [$14.95](https://www.adafruit.com/product/815), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/815) | — |
| LSC-16 | Hiwonder | 5-8.4 | 16 | 18 | 58 × 42 | USB, UART, PWM | [$18.99](https://www.hiwonder.com/products/lsc-16), 2026-12-29 | [2026-12-29](https://docs.hiwonder.com/projects/16-Channel-Servo-Controller/en/latest/docs/1_User_Manual_formatted.html) | Its supply goes to the servos: small ones for 6 V do not bear two full cells. Two groups of four plugs are guarded against too much current. 9,600 baud to your board |
| LSC-24 | Hiwonder | 5-8.4 | 24 | 26 | 65 × 50 | USB, UART, PWM | [$25.99](https://www.hiwonder.com/products/lsc-24), 2026-12-29 | [2026-12-29](https://docs.hiwonder.com/projects/24-Channel-Servo-Controller/en/latest/docs/1_User_Manual_formatted.html) | It is guarded against too much current, 1.5 A by the manual. Beeps under 5 or 6.4 V, by a jumper; the shop says 5.6. With a gamepad $35.99 |
| LSC-32 | Hiwonder | 5-8.4 | 32 | 26.2 | 65 × 55 | USB, UART, PWM | [$32.99](https://www.hiwonder.com/products/lsc-32), 2026-12-29 | [2026-12-29](https://docs.hiwonder.com/projects/32-Channel-Servo-Controller/en/latest/docs/1_User_Manual_checked.html) | Only some of the plugs have a fuse. Beeps under 5 or 6.4 V, by a jumper. With a gamepad $42.99 |
| Micro Maestro, 6 channels (1350) | Pololu | 5-16 | 6 | 4.8 | 30.5 × 21.6 | USB, UART, PWM | [$27.95](https://www.pololu.com/product/1350), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/1350/specs) | The supply is that of the board: the servos need their own |
| 24-channel servo control board | Yahboom | 6.5-8.4 | 24 | 43 | 85 × 56 | USB C, UART, PWM, screw terminal | [$28](https://www.yahboom.store/products/24-channel-servo-driver), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/24-channel-servo-driver) | A sale price, $38 before. For two lithium cells: the servos get the voltage of the pack, 8.4 V when it is full. STM32F103RCT6, which you can program. It measures up to 20 A for all together; the maker does not say what it carries. A phone needs a Bluetooth module that is not in the box. With a gamepad $34 |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| SG90 | [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/sg90.step), by sin1’s studio | 32.2 × 11.8 × 2.5 | 2 × Ø2, at (2.1, 5.9), (30.1, 5.9) | 11.4 above, 16 below | This is its flange, not a board, seen from the side of the shaft. The holes and the thickness of the flange are estimated, because the data sheet gives no number for them |
| MG996R | [STEP](https://github.com/sin1n24/electronic-parts-3d/blob/5f497d0518b30734e21be1f43548ae9ce2ee60ec/STEP/mg996r.step), by sin1’s studio | 54 × 20 | 4 × Ø3.9, 48.6 × 10 apart, the first at (2.7, 5) | — | From the maker's drawing. This is its flange, not a board. The body in it is 40.9 x 20 mm, the flange itself is a little narrower and lies 26.8 mm above the bottom. The holes are open to the ends. The shop's page says 40.7 x 19.7 mm: measure yours |
| 9 g servo that turns without end (SER0043) | [STEP](https://img.dfrobot.com.cn/wikicn/5ea64bf6cf1d8c7738ad2881/178f9a4041e670e272c2f4c3e6e8870b.zip), its housing, and the horn as DXF | — | — | — | — |
| PCA9685 16-channel servo driver (815) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/815%20Servo%20Driver%2016%20Channel/815%20Servo%20Driver%2016%20Channel.step) | 62.23 × 25.4 × 1.57 | 4 × Ø2.5, 55.88 × 19.05 apart, the first at (3.18, 3.18) | 8.52 above, 2.01 below | With the terminal block, whose pins reach out below |
| Micro Maestro, 6 channels (1350) | [STEP](https://www.pololu.com/file/0J1318/micro-maestro-6-channel-usb-servo-controller.step) | 30.48 × 21.59 × 1.57 | 2 × Ø2.18, at (2.54, 2.54), (17.14, 19.05) | 8.5 above, 1.43 below | 0.76 past the left edge |
<!-- models:end -->

## Specs

| Figure | SG90 | MG90S | MG996R |
|---|---|---|---|
| Gears | plastic [1] | metal [2] | metal [3] |
| Current | 0.5 to 2 A while moving [1] | not given | stall current in the table above |

Adafruit sells one of each size: a 9 g one [4], a 13.4 g one with metal gears [5] and a standard one of 1 N·m [6].

**The signal:** one pulse of about 1 to 2 ms, 50 times a second. Servos differ: Adafruit's standard one turns 120° on pulses of
1.5 to 2.5 ms, and further on longer ones [6].

**Four kinds that do more:**

- **A fourth wire that tells the angle:** Feetech's FS90-FB and FS5115M-FB, and for less money DFRobot's SER0047 (9 g, metal gears) and SER0044 (standard size, 270°). It carries the voltage of the potentiometer inside, so an analog
  input of the microcontroller reads where the joint is [8]. Good for a leg or a head that must notice that it is blocked.
- **Your own fourth wire needs an amplifier.** The maker of the robot dog [TNY-360](../../robots/tny-360.md) soldered a wire from the potentiometer of twelve MG996R to an ESP32, and the legs shook wildly: the ESP32's input takes a little current and falsifies the voltage for the servo's own controller. A tiny board with an
  op-amp as a voltage follower inside each servo cured it [18]. That is twelve servos to open and solder. For that work a bus servo is the better buy.
- **The SER0047 has its own colours:** black is ground, brown is the feedback and white the pulse [13]. On most small servos brown is ground.
- **A full turn by pulse:** DFRobot's SER0066 has a magnetic encoder inside and goes to any angle of 360° [9]. It still reports nothing.
- **A clutch in place of broken gears:** DFRobot's SER0049 slips when somebody turns the arm by force [12]. For robots in the hands of children. When the force ends it goes back to the angle that was ordered, and blocked for 5 seconds it switches its motor off, says the maker [12]. We did not try it.
- **Two lithium cells without a converter:** most servos want 6 V. Hiwonder's HPS series bears 8.4 V: the HPS-0127 with 9 g and a clutch, the HPS-2518 in standard size, the HPS-4518SG with a coreless motor for speed [16].
- **One that saves itself:** the LFD-01M cuts its current to 80 mA when it has been blocked for 5 seconds, says Hiwonder [16]. For legs and fingers that get stuck. What it held falls.
- **Turning without end:** the SER0043 is a small driven wheel on one pulse wire. It has no angle any more.

## Using it

- **Many servos from two wires:** a PCA9685 board gives 16 pulse outputs over I2C [7]. An ESP32-S3 makes 8 without one. From a PC, Pololu's
  Micro Maestro does 6 over USB, and runs a small program of its own [10].
- **A six-legged robot has 18.** Yahboom's board moves 24 from one serial line and measures what they draw, up to 20 A [14]. It is made for a pack of two lithium cells and passes that voltage on, 6.5 to 8.4 V by its table. **The 25 kg servo of the same maker bears 7.4 V at most** [15], so put a
  [converter](../power/voltage-converter.md) set to 7 V before the board: with 6 V the board has less than the 6.5 V that it asks for.
- **Stored movements without a program:** Hiwonder's LSC-16, 24 and 32 keep up to 230 movements that you put together on a PC, and play them at a button or at a word from your board [17]. They pass their supply on to the servos, 5 to 8.4 V, so two full cells go straight into servos made for 6 V. They bear no more than 8.4 V themselves. For a walker that must balance take a board that you program.
- **Power them apart from the brain.** A few servos that start together pull several amps and reset the microcontroller. Give them their
  own 5 to 6 V supply, join the grounds, and put a large capacitor at the servos.
- **Turn the pulses off** when nothing has to be held. It stops the buzzing and saves the battery.

## Traps

- **You never know where the joint is.** From a normal one nothing comes back, so a blocked leg looks like a good one to your code.
- **They jump at power-on** to whatever the first pulse says. Send the resting angle first, then switch their power on.
- **One name, three servos.** An MG90S is sold as turning 180°, 90° or without end, and they look the same. The price beside the name tells nothing: read the angle.
- **Blocked, a small one takes about 0.7 A** (a shop's measurement on a generic MG90S [11]), three to five times what it takes on the way. Eight of them ask for 5.6 A. Start them one
  after the other, as [Sesame](../../robots/sesame.md) does.
- **The kilograms in the name are not a figure.** DFRobot's "15 kg" has 12 in its table, Yahboom's "25 kg" 32, blocked and at 7.4 V. Compare the tables, and plan with a third.
- **Many are copies.** TowerPro itself warns of fakes [1]. A copy often has less torque and other end stops: test each one.
- **A robot dog on them can learn to walk, half blind.** [Py-Apple Dog](../../robots/py-apple-dog.md) and Petoi's [Bittle](../../robots/petoi-nybble-bittle.md) run policies that see only the motion sensor and their own last orders. No such robot has published a table of speeds or falls that we found. [Which joints for a walking robot](../../guides/choose-the-joints-of-a-small-walking-robot.md).
- **Not for an arm that learns.** Imitation learning needs the joint's measured angle:
  [Feetech STS3215](feetech-sts3215.md) is the cheapest servo that gives it.

## Alternatives

- [Feetech STS3215](feetech-sts3215.md): dearer, but it knows its angle, load and temperature, and needs one bus for all.
- [Dynamixel XL330](robotis-dynamixel-x.md): an 18 g smart servo, dearer again.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

<!-- papers:start -->
## Papers

- **[Directional walking on hobby servos](../../papers/small-walkers.md#directional-walking-on-hobby-servos),** 2025: Learn on the floor without a simulator: give a new random heading at each restart, so the robot learns to turn and stays on its stage.
<!-- papers:end -->

## Sources

1. [TowerPro: SG90, with its answers to customers](https://towerpro.com.tw/product/sg90-7/), accessed 2026-12-23
2. [TowerPro: MG90S](https://towerpro.com.tw/product/mg90s-3/), accessed 2026-12-23
3. [TowerPro: MG996R](https://towerpro.com.tw/product/mg996r/), accessed 2026-12-23
4. [Adafruit: micro servo SG92R](https://www.adafruit.com/product/169), accessed 2026-12-23
5. [Adafruit: micro servo MG90D](https://www.adafruit.com/product/1143), accessed 2026-12-24
6. [Adafruit: standard servo, metal gears](https://www.adafruit.com/product/1142), accessed 2026-12-23
7. [Adafruit: 16-channel PWM and servo driver, PCA9685](https://www.adafruit.com/product/815), accessed 2026-12-23
8. [Pololu: Feetech FS90-FB with position feedback](https://www.pololu.com/product/3436), accessed 2026-12-24
9. [DFRobot: 25 kg digital servo with magnetic encoder](https://www.dfrobot.com/product-2789.html), accessed 2026-12-24
10. [Pololu: Micro Maestro](https://www.pololu.com/product/1350), accessed 2026-12-24
11. [ProtoSupplies: a generic MG90S, 180°](https://protosupplies.com/product/servo-motor-micro-mg90s/), accessed 2026-12-25
12. [DFRobot: 9 g clutch servo](https://www.dfrobot.com/product-2120.html), accessed 2026-12-29
13. [DFRobot: 9 g servo with feedback](https://www.dfrobot.com/product-1971.html), accessed 2026-12-29
14. [Yahboom: 24-channel servo board](https://www.yahboom.store/products/24-channel-servo-driver), accessed 2026-12-29
15. [Yahboom: metal digital servos of 15, 20 and 25 kg](https://www.yahboom.store/products/high-torque-servo), accessed 2026-12-29
16. Hiwonder: [HPS-0127](https://www.hiwonder.com/products/hps-0127), [LFD-01M](https://www.hiwonder.com/products/lfd-01m), [HPS-2518](https://www.hiwonder.com/products/hps-2518mg) and [HPS-4518SG](https://www.hiwonder.com/products/hps-4518sg), accessed 2026-12-29
17. [Hiwonder docs: LSC-32](https://docs.hiwonder.com/projects/32-Channel-Servo-Controller/en/latest/docs/1_User_Manual_checked.html), accessed 2026-12-29
18. [TNY-360: log of the build, "Twitchy Leg Syndrome"](https://hackaday.io/project/205079/logs), accessed 2026-12-30
