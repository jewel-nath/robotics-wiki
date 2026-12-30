---
type: part
name: DC motor drivers
summary: The H-bridge boards between a microcontroller and brushed motors, from 1 A for small wheels to 21 A for one strong motor, and boards that count the encoders and hold the speed by themselves; leave the old L298N, which burns about 2 V, on the shelf.
tags: []
keywords: [h-bridge, dc-motor-driver, drv8833, tb6612fng, l298n, bts7960, mdd10a, cytron, drv8874, tb9051ftg, g2, at8236, dfr0601, motor-driver-hat, ros-expansion-board, yahboom, hiwonder, dfrobot, pololu, pwm, gear-motor, grove, i2c, dri0042, dri0041, dri0040, hr8833, dfr0513, rc-control]
kind: dc-driver
alternatives: [odrive]
evidence: researched
last_verified: 2026-12-29
---

# DC motor drivers

A microcontroller pin gives milliamps, a motor wants amps. An H-bridge sits between them: two pins or a pin and a pulse set the direction
and the power. Match it to the motor's **stall** current.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Logic (V) | Supply (V) | Channels | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DRV8833 dual carrier (2130) | Pololu | — | 2.7-10.8 | 2 | 1.2 | 2 | — | — | PWM | [$10.95](https://www.pololu.com/product/2130), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/2130) | — |
| TB6612FNG dual carrier (713) | Pololu | — | 4.5-13.5 | 2 | 1 | 3 | — | — | PWM | [$4.95](https://www.pololu.com/product/713), 2026-12-23 | [2026-12-23](https://www.pololu.com/product/713) | — |
| L298N | STMicroelectronics | — | up to 46 | 2 | 2 | 3 | — | — | PWM | [$15.19](https://www.digikey.com/en/products/detail/stmicroelectronics/L298N/585918), 2026-12-25 | [2026-12-23](https://www.st.com/resource/en/datasheet/l298.pdf) | The bare chip costs more than a whole board with a newer one. Loses 1.8 to 3.2 V at 1 A |
| DRV8874 single carrier (4035) | Pololu | — | 4.5-37 | 1 | 2.1 | 4.4 | 0.9 | 18 × 15 | PWM | [$11.94](https://www.pololu.com/product/4035), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4035/specs) | Gives the motor current as a voltage. Out of stock on 2026-12-24 |
| TB9051FTG single carrier (2997) | Pololu | — | 4.5-28 | 1 | 2.6 | 5 | 3.1 | 25 × 25 | PWM | [$12.95](https://www.pololu.com/product/2997), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/2997/specs) | Less current below 8 V |
| G2 high-power driver 18v17 (2991) | Pololu | — | 6.5-24 | 1 | 17 | — | 3.3 | 33 × 20 | PWM | [$44.95](https://www.pololu.com/product/2991), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/2991/specs) | Supply 30 V at the very most, so not for a 24 V battery |
| G2 high-power driver 24v21 (2995) | Pololu | — | 6.5-34 | 1 | 21 | — | 5 | 33 × 20 | PWM | [$56.95](https://www.pololu.com/product/2995), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/2995/specs) | Supply 40 V at the very most. The shop sells few to each buyer |
| Dual DC motor driver, 12 A (DFR0601) | DFRobot | — | 6.5-37 | 2 | 12 | 70 | — | 50 × 50 × 12.5 | PWM | [$29](https://www.dfrobot.com/product-1861.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-1861.html) | The peak is for 0.1 s. It switches off above 37.5 V, below 6.3 V and when too hot |
| Motor Driver HAT | Waveshare | — | 6-12 | 2 | — | — | — | 65 × 30 | I2C | [$13.99](https://www.waveshare.com/motor-driver-hat.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/motor-driver-hat.htm) | With a TB6612FNG and a PCA9685. It feeds the Raspberry Pi too, and has no plugs for encoders |
| 2-channel driver module, AT8236 | Yahboom | — | 5-17 | 2 | 2 | 4 | 22 | 65 × 56 | PWM | [$11.90](https://www.yahboom.store/products/dual-md-module), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/dual-md-module) | The maker names three currents: 2 A and 4 A in its document, which stand here, 3 and 6 A in the table of its shop, 3.6 and 6 A in the text above it. 5 to 12 V recommended, 17 V the limit. Gives 5 V, 3 A, for the controller |
| 4-channel encoder motor driver module | Yahboom | — | 5-12.6 | 4 | 4 | 5.5 | 22.4 | 65 × 56 × 13.4 | I2C, UART, USB C, quadrature encoder, JST PH | [$15](https://www.yahboom.store/products/quad-md-module), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/quad-md-module) | Four AT8236. 4 A is the maker's word; for its 2-channel board with the same chip it writes 2 A. The table says 5 to 12 V, the text asks for a pack of 12.6 V with 520 motors. Address 0x26. The maker's list of commands names no time limit: it may keep its last speed when your program stops |
| 4-channel encoder motor driver | Hiwonder | — | 5-15 | 4 | 2 | 2.5 | 13.4 | 58 × 42 × 10 | I2C, quadrature encoder, JST PH | [$9.99](https://www.hiwonder.com/products/4-channel-encoder-motor-driver), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/4-channel-encoder-motor-driver) | Four SA8870C, or SA8339 on another page of the maker, and a chip that counts. Address 0x34. The shop says 5 to 15 V, its manual 3 to 12 V. On version V1.2 the letters SDA and SCL are swapped, says the maker. Its commands name no time limit |
| Grove I2C Motor Driver, TB6612FNG (108020103) | Seeed Studio | 3.3-5 | 2.5-13.5 | 2 | 1.2 | 3.2 | 13 | 60 × 40 × 12 | Grove, I2C, screw terminal | [$10.98](https://www.seeedstudio.com/Grove-I2C-Motor-Driver-TB6612FNG-p-3220.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove-I2C_Motor_Driver-TB6612FNG/) | Address 0x14, can be changed. No plugs for encoders. We found no time limit in its library: if I2C falls silent, a motor may keep its last order |
| DC Motor Driver HAT for Raspberry Pi, with encoder plugs (DFR0592) | DFRobot | — | 7-12 | 2 | 1.2 | 2 | — | 65 × 30 | I2C, PWM, quadrature encoder, screw terminal | [$14.90](https://www.dfrobot.com/product-1911.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0592) | Address 0x10, the same as DFRobot's IO boards for the Pi: before you use both, give this one another with the maker's library. The shop says 1.2 A all day, the maker's wiki 2 A. Three lithium cells are too much when full, 12.6 V |
| Single DC motor driver, 15 A (DRI0042) | DFRobot | 3.3-5 | 12-36 | 1 | 12 | 110 | 42 | 55 × 55 × 20 | PWM | [$18.90](https://www.dfrobot.com/product-1512.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dri0042) | 12 A without a heat sink, 15 A with one, 20 A with a thick one. 40 V is the limit. Gives 5 V, 0.5 A, for the controller. The maker says nothing of a protection against swapped wires, heat or a short circuit |
| Dual DC motor driver, 7 A (DRI0041) | DFRobot | 3.3-5 | 7-24 | 2 | 7 | 50 | 32 | 55 × 55 | PWM | [$21](https://www.dfrobot.com/product-1534.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dri0041) | 27 V is the limit: too tight for a full 24 V pack that a braking motor lifts. A pin must give 3 to 11 mA, and high begins at 3.0 V. The maker names no protection against heat, a short circuit or swapped wires |
| HR8833 dual driver (DRI0040) | DFRobot | 3.3-5 | 3.3-10 | 2 | 1.5 | — | — | 18 × 13 | PWM | [$4.50](https://www.dfrobot.com/product-1492.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dri0040) | One or two lithium cells, not three. The chip is not TI's DRV8833 but one that is used like it |
| Dual DC motor driver on servo pulses, 3 A (DFR0513) | DFRobot | 3.3-5 | 7-12 | 2 | 3 | 6 | 35 | 90 × 30 | PWM | [$14.90](https://www.dfrobot.com/product-1718.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0513) | Pulses of 1 to 2 ms, 50 times a second; the middle stops. 12 V in the table, 40 V as a limit in the text above it: stay with 12. After more than 6 A it switches off until you take the power away and give it again. The maker does not say what it does when the pulses stop |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| DRV8833 dual carrier (2130) | [STEP](https://www.pololu.com/file/0J1616/drv8833-dual-motor-driver-carrier-step.step) | 12.7 × 20.32 × 1.58 | none for screws | 1.8 above, 0 below | — |
| TB6612FNG dual carrier (713) | [STEP](https://www.pololu.com/file/0J1725/tb6612fng-dual-motor-driver-carrier.step) | 15.24 × 20.32 × 1.02 | none for screws | 1.8 above, 0 below | — |
| DRV8874 single carrier (4035) | [STEP](https://www.pololu.com/file/0J1883/drv887x-single-brushed-dc-motor-driver-carrier.step) | 15.24 × 17.78 × 1.02 | none for screws | 1.8 above, 0 below | — |
| TB9051FTG single carrier (2997) | [STEP](https://www.pololu.com/file/0J1497/tb9051ftg_single_brushed_dc_motor_driver_carrier.step) | 25.4 × 25.4 × 1.58 | 2 × Ø2.18, at (22.86, 2.54), (22.86, 22.86) | 6.1 above, 0.01 below | — |
| G2 high-power driver 18v17 (2991) | [STEP](https://www.pololu.com/file/0J1330/g2-high-power-motor-driver-md31a.step) | 33.02 × 20.32 × 1.57 | 2 × Ø2.18, at (8.25, 2.29), (24.13, 18.03) | 8 above, 0.01 below | Four more holes of this size at the right edge are for the power wires |
| G2 high-power driver 24v21 (2995) | [STEP](https://www.pololu.com/file/0J1277/g2-high-power-motor-driver-md31b.step) | 33.02 × 20.32 × 1.58 | 2 × Ø2.18, at (8.25, 2.29), (24.13, 18.03) | 8 above, 1 below | Four more holes of this size at the right edge are for the power wires |
| Motor Driver HAT | [STEP](https://files.waveshare.com/wiki/Motor-Driver-HAT/3D/Motor-Driver-HAT_3D.zip) | — | — | — | — |
<!-- models:end -->

## Which one

Start from the motor's **stall** current and your battery:

| Motor stalls at | Battery | Take |
|---|---|---|
| up to 2 A: TT, N20 | 1 or 2 lithium cells | DRV8833; DFRobot's HR8833 for half the money |
| up to 3 A | 2 or 3 cells | TB6612FNG, or Yahboom's AT8236 board with plugs for the encoders. Its maker names three currents for it: plan with the lowest, 2 A all day |
| up to 5 A: 25 and 37 mm | 12 or 24 V | TB9051FTG, one for each motor; DRV8874 if the current must be limited |
| two motors, up to 7 A all day | 12 V | DFRobot DRI0041 |
| two strong motors, up to 12 A all day | 12 or 24 V | DFRobot DFR0601 |
| one strong motor, up to 17 A all day | **12 V only** | Pololu G2 18v17 |
| the same, up to 21 A | 24 V | Pololu G2 24v21 |
| the same, up to 12 A, for a third of the money | 12 or 24 V | DFRobot DRI0042. It bears 40 V, and its page names no protection against heat, a short circuit or swapped wires [7]: put a fuse before it |

**Boards that do more than switch:**

- **From a remote control straight to two motors:** DFRobot's DFR0513 takes the pulses of an RC receiver, or of two servo pins [8]. Wheels off the floor first: switch the transmitter off, and see whether the motors stop.
- **Yahboom's 4-channel module** has an STM32 that counts four encoders and holds the speed. Your computer only sends the wanted speeds, over
  I2C or serial [3]. **Hiwonder's 4-channel driver does the same for two thirds of the price,** only over I2C, at the address 0x34, with 2 A a motor all day and 2.5 A at the peak [10]. It knows four motors by number, all of Hiwonder's make: a 520 with 1:90, a TT with 1:84, a 310 with 1:20 and one without an encoder [11].
  Another gear ratio works, but your sums must allow for it: it counts pulses in 10 ms, not turns.
- **Neither names a time limit.** In Hiwonder's own example one order makes the motors turn for the three seconds until the next one comes [12]. Hold the wheels off the floor, pull the I2C plug and see what happens before a robot drives with it.
- **Two plugs for each motor, with two orders.** The small one with 1.25 mm is for Hiwonder's TT motor, the 2.0 mm one for the 520 and 310 motors. The wrong one may short-circuit, says the maker [11].
- **Hiwonder's versions differ.** On V1.2 the letters SDA and SCL are swapped. From V1.4 the pin "5V" beside the serial pins is not connected any more; up to then it could feed your board. Its manual asks for a supply of its own for the controller [11].
- **The whole lower half of a robot car,** with a motion sensor, servo plugs and 5 V for a Raspberry Pi 5: [robot control boards](../microcontrollers/robot-control-boards.md) of Yahboom and Hiwonder.
- **Waveshare's Motor Driver HAT** sits on a Raspberry Pi and takes orders over I2C, but has no plugs for encoders [4]. **DFRobot's** has them, for two motors of about 1 A, and a chip that counts [6]. It wants 7 to 12 V: two lithium cells, not three.
- **A lesson board** gets its motors from [an extra board](../microcontrollers/dfrobot-unihiker.md#make-a-robot-of-it).
- **Seeed's Grove I2C Motor Driver** turns two small motors over two wires, when a board has no pins left. It has no encoders either, and an order stays until the next one comes: we found no time limit in [its library](https://github.com/Seeed-Studio/Grove_Motor_Driver_TB6612FNG). Let the wheels hang free and pull the I2C plug before you trust it with a robot.

**The chips, and two boards that robots here use:**

| Board | Loses | For |
|---|---|---|
| **DRV8833**, with [TI's chip](https://www.ti.com/product/DRV8833) | little (transistors) | TT and N20 motors on 1 or 2 lithium cells |
| **TB6612FNG**, with Toshiba's chip | little (transistors) | N20 and small 37 mm motors on 12 V |
| L298N, with ST's chip; cheap everywhere | 1.8 to 3.2 V at 1 A [2] | nothing new |
| Cytron MDD10A | little | 37 mm motors on a heavier robot: [MOSS](../../robots/moss.md) |
| BTS7960 board, with Infineon's chip; cheap | little | one strong motor, such as a desk column: [YOR](../../robots/yor.md) |

The last two are not in the table above, because their figures have no source yet. Check them before you buy: the MDD10A has 2 channels of
10 A on 5 to 30 V, the BTS7960 board 1 channel on 5.5 to 27 V, with tens of amps for a moment.

## Using it

- **Two PWM pins a motor** at 20 kHz or more, above what people hear. An ESP32 or RP2040 makes them in hardware.
- **Separate the supplies, join the grounds.** Motors on the battery, logic on its own regulator, one common ground.
- **Watch the fault pin.** The DRV8833 pulls it low for too much current or heat [1]. Read it, and stop.
- **Current limit:** the DRV8833 can limit current with two small resistors, which carrier boards leave out [1].

## Traps

- **An L298N on a 6 V battery leaves about 4 V for the motor** [2], and turns the rest into heat. It is a design of the 1980s.
- **The number in the name is not always your battery.** Pololu's G2 **18**v17 bears 30 V at the very most, and a full 24 V battery with its
  ripple can pass that. Pololu itself says not to use it with 24 V batteries [5].
- **A 5.5 A motor on a 1.2 A driver** runs until the first blocked wheel. A Pololu 37 mm motor stalls at 5.5 A
  ([DC gear motor](../motors/dc-gear-motor.md)).
- **The big number on a BTS7960 board** is the chip's limit, not the board's. Its thin copper and small heat sink give out long before.
- **The DRI0041 is no driver for 24 V packs.** Its limit is 27 V [9], a full pack of 6 cells has 25.2 V, and a braking motor lifts that.
- **No feedback.** The plain boards know nothing of speed. Close the loop with the motor's encoder.

## Alternatives

- **A motor that turns one way only,** such as a propeller or a pump, needs [one transistor](../motors/small-drone-motor.md#one-transistor-for-a-brushed-motor) and no H-bridge.
- A wheel with the driver inside: [Waveshare DDSM115](../motors/waveshare-ddsm115.md).
- Brushless motors need another kind of driver: [ODrive S1](odrive.md), or the [SimpleFOCmini](dfrobot-simplefocmini.md) for very small ones. Those of [small drones](../motors/small-drone-motor.md#a-speed-controller-for-a-brushless-one) need a speed controller.

## Sources

1. [Pololu: DRV8833 dual motor driver carrier](https://www.pololu.com/product/2130), accessed 2026-12-23
2. [ST: L298 datasheet](https://www.st.com/resource/en/datasheet/l298.pdf), accessed 2026-12-23
3. [Yahboom: 4-channel encoder motor driver module](https://www.yahboom.store/products/quad-md-module), accessed 2026-12-24
4. [Waveshare: Motor Driver HAT](https://www.waveshare.com/motor-driver-hat.htm), accessed 2026-12-24
5. [Pololu: G2 high-power motor driver 18v17](https://www.pololu.com/product/2991), accessed 2026-12-24
6. [DFRobot wiki: DC Motor Driver HAT](https://wiki.dfrobot.com/dfr0592), accessed 2026-12-29
7. [DFRobot wiki: single driver, 15 A](https://wiki.dfrobot.com/dri0042), accessed 2026-12-29
8. [DFRobot wiki: driver on servo pulses](https://wiki.dfrobot.com/dfr0513), accessed 2026-12-29
9. [DFRobot wiki: dual driver, 7 A](https://wiki.dfrobot.com/dri0041), accessed 2026-12-29
10. [Hiwonder: 4-channel encoder motor driver](https://www.hiwonder.com/products/4-channel-encoder-motor-driver), accessed 2026-12-29
11. [Hiwonder: introduction to the 4-channel driver, with its registers and versions](https://drive.google.com/file/d/1J--bW4xToUa34sdrKbA37-hv7ZQmQj_B), accessed 2026-12-29
12. [Hiwonder: example for an Arduino](https://drive.google.com/file/d/1d1mfizVqj_FA6hnT9kBbrAsUBoLHESC0), accessed 2026-12-29
