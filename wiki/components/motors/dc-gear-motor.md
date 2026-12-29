---
type: part
name: Small DC gear motors (TT, N20, 25 and 37 mm)
summary: Brushed motors with a gearbox, from the yellow TT for a few dollars to the 37 mm motor with an encoder; the wheels of most teaching robots, enough for about 1, 2 and 6 kg, driven by an H-bridge and a PID loop on a microcontroller.
tags: [beginner-friendly]
keywords: [gear-motor, tt-motor, n20, jgb37-520, md520, 520-motor, 310-motor, 25d, 37d, micro-metal-gearmotor, brushed, encoder, hall, pololu, dfrobot, yahboom, hiwonder, waveshare, education, mobile-base, integrated-driver, brushless, worm-gear, self-locking, fit0441, dfr1114, dfr1277, modbus]
kind: gear-motor
alternatives: [waveshare-ddsm115, feetech-sts3215]
evidence: researched
last_verified: 2026-12-29
---

# Small DC gear motors (TT, N20, 25 and 37 mm)

A brushed motor, a box of small gears and, if you choose well, an encoder on the back. Buy them **with an [encoder](../sensors/encoder.md)**: without one a robot
cannot drive straight, measure its way or make a map.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rated torque (N·m) | Stall torque (N·m) | Peak torque (N·m) | Rated speed (rpm) | No-load speed (rpm) | Supply (V) | Rated current (A) | Stall current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TT motor, 200 rpm (3777) | Adafruit | — | — | — | — | 185 | 3-6 | — | 1.2 | 48 | — | 30.6 | 70 × 22 × 18 | PWM | [$2.95](https://www.adafruit.com/product/3777), 2026-12-24 | [2026-12-23](https://www.adafruit.com/product/3777) | Speed and current at 4.5 V |
| N20 with encoder, 6 V, 1:50 (4638) | Adafruit | — | — | — | — | — | 6 | — | — | 50 | — | — | 30.5 × 18.5 | PWM, quadrature encoder | [$12.50](https://www.adafruit.com/product/4638), 2026-12-24 | [2026-12-23](https://www.adafruit.com/product/4638) | Size without the shaft |
| Micro metal gearmotor HPCB 12 V, 100:1 | Pololu | — | 0.13 | — | — | 330 | 12 | — | 0.75 | 100 | — | — | — | PWM | [$26.45](https://www.pololu.com/product/3041), 2026-12-24 | [2026-12-23](https://www.pololu.com/category/60/micro-metal-gearmotors) | — |
| 37D gearmotor with encoder, 12 V, 30:1 (4752) | Pololu | — | 1.4 | — | — | 330 | 12 | — | 5.5 | 30 | 1,920 | — | Ø37 × 68 | PWM, quadrature encoder | [$60.95](https://www.pololu.com/product/4752), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4752) | — |
| 12 V metal gear motor with encoder, 43.8:1 (FIT0186) | DFRobot | — | 1.77 | — | — | 251 | 12 | — | 7 | 43.8 | 700 | 205 | — | PWM, quadrature encoder | [$16.50](https://www.dfrobot.com/product-634.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-634.html) | — |
| TT motor with encoder, 120:1 (FIT0450) | DFRobot | 0.02 | 0.08 | — | — | 160 | 3-7.5 | — | 2.8 | 120 | — | 50 | — | PWM, quadrature encoder | [$7.40](https://www.dfrobot.com/product-1457.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-1457.html) | Speed at 6 V |
| TT motor with encoder, 1:45 | Yahboom | — | — | — | — | 355 | 6 | 0.3 | 1.4 | 45 | 2,340 | 41.3 | — | PWM, quadrature encoder | [$6.40](https://www.yahboom.store/products/encoder-tt-motor), 2026-12-29 | [2026-12-24](https://www.yahboom.store/products/encoder-tt-motor) | Yahboom calls 0.12 N·m its rated torque, which does not fit 6 V and 0.3 A |
| DCGM-N20-12V-EN-200RPM | Waveshare | — | 0.12 | — | — | 200 | 12 | — | 1.1 | 150 | 4,200 | — | — | PWM, quadrature encoder | [$6.99](https://www.waveshare.com/dcgm-n20-12v-en-200rpm.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/dcgm-n20-12v-en-200rpm.htm) | Counts computed: 7 x 4 x 150 |
| N20 with encoder, 6 V, 100:1 (FIT0483) | DFRobot | 0.07 | — | 0.15 | 90 | 155 | 6 | 0.17 | — | 100 | 1,400 | 18 | — | PWM, quadrature encoder | [$11.90](https://www.dfrobot.com/product-1433.html), 2026-12-24 | [2026-12-24](https://www.dfrobot.com/product-1433.html) | — |
| Micro metal gearmotor HPCB 12 V with encoder, 100:1 (5217) | Pololu | — | 0.13 | — | — | 330 | 12 | — | 0.75 | 100.37 | 1,204 | 11 | 32 × 12 × 10 | PWM, quadrature encoder | [$32.45](https://www.pololu.com/product/5217), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/5217/specs) | Counts computed: 12 x 100.37. Size without shaft and encoder |
| 310 motor with encoder, 1:20 (MD310Z20) | Yahboom | 0.04 | 0.1 | — | — | 450 | 4.2-8.4 | 0.65 | 1.4 | 20 | 1,040 | 70 | — | PWM, quadrature encoder | [$6.90](https://www.yahboom.store/products/310motor), 2026-12-29 | [2026-12-24](https://www.yahboom.store/products/310motor) | Made for 7.4 V: the figures are at that |
| 25D gearmotor HP 12 V with encoder, 47:1 (4845) | Pololu | — | 1.47 | — | — | 220 | 12 | — | 5 | 46.85 | 2,249 | 101 | Ø25 × 67 | PWM, quadrature encoder | [$56.95](https://www.pololu.com/product/4845), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4845/specs) | Its gearbox bears 0.39 N·m all day |
| 520 motor with encoder, 1:30 (MD520Z30) | Yahboom | — | 0.47 | — | — | 333 | 11-16 | 0.3 | 3 | 30 | 1,320 | 150 | — | PWM, quadrature encoder | [$7.90](https://www.yahboom.store/products/md520), 2026-12-29 | [2026-12-24](https://www.yahboom.store/products/md520) | Made for 12 V. Yahboom calls 0.32 N·m its rated torque, which does not fit 12 V and 0.3 A. Counts computed: 11 x 4 x 30. The same money buys it with 1:19, 550 rpm, or 1:56, 205 rpm |
| DCGM-3865-12V-EN-240RPM | Waveshare | 0.39 | 0.83 | — | 125 | 240 | 12 | 1 | 3.5 | 42 | 2,184 | — | — | PWM, quadrature encoder | [$9.99](https://www.waveshare.com/dcgm-3865-12v-en-240rpm.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/dcgm-3865-12v-en-240rpm.htm) | Counts computed: 13 x 4 x 42 |
| JGB37-520R90-12, 1:90 | Hiwonder | 0.25 | 1.47 | — | 85 | 110 | 12 | 0.36 | 3.2 | 90 | 3,960 | 152 | — | PWM, quadrature encoder | [$12.99](https://www.hiwonder.com/products/hall-encoder-dc-geared-motor), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/hall-encoder-dc-geared-motor) | Counts computed: 11 x 4 x 90. A sale price, $13.99 before; four cost $38.99. The same money buys it with 1:30 or 1:60 |
| 37D gearmotor with encoder, 12 V, 70:1 (4754) | Pololu | — | 2.65 | — | — | 150 | 12 | — | 5.5 | 70 | 4,480 | 205 | Ø37 × 70 | PWM, quadrature encoder | [$60.95](https://www.pololu.com/product/4754), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4754/specs) | Its gearbox bears 0.98 N·m all day |
| 37D gearmotor with encoder, 24 V, 50:1 (4693) | Pololu | — | 2.26 | — | — | 200 | 24 | — | 3 | 50 | 3,200 | 205 | Ø37 × 70 | PWM, quadrature encoder | [$60.95](https://www.pololu.com/product/4693), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4693/specs) | — |
| N20 encoder motor, 12 V, 200 rpm (JGA12-N20B) | Maker's Pet | — | — | — | — | 200 | 12 | — | 0.9 | 150 | 4,140 | 11.7 | — | quadrature encoder | [$10](https://makerspet.com/product/n20-encoder-motor-12v-200rpm/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/n20-encoder-motor-12v-200rpm/) | Counts as the maker's firmware takes them. The shop puts a question mark behind its torques, so none stand here |
| N20 with drive on servo pulses, 150:1 (DFR1114) | DFRobot | — | 0.1 | — | — | 133 | 3-6 | — | 0.64 | 150 | — | 10 | 40 × 12 × 20 | PWM, Gravity | [$7.90](https://www.dfrobot.com/product-2796.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1114) | At 6 V. 0.5 to 1.4 ms forward, 1.6 to 2.5 ms backward, between them stop. No encoder. 18 pieces in stock on the day |
| N20 with drive on a serial line, 150:1 (DFR1277) | DFRobot | — | 0.1 | — | — | 133 | 3.7-5 | — | — | 150 | — | 11 | 41.2 × 13 × 20.6 | UART, Gravity | [$5.90](https://www.dfrobot.com/product-3175.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1277) | Modbus. No encoder: you set the power, not the speed. We found no time limit in its list of registers, so it goes on when the program dies. The same with two PWM pins is the DFR1276, without a driver the DFR1278 |
| Brushless gear motor with driver, 12 V, 45:1 (FIT0441) | DFRobot | — | 0.24 | — | — | 159 | 12 | — | 0.7 | 45 | 270 | — | — | PWM, hall | [$19.90](https://www.dfrobot.com/product-1364.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/fit0441) | The speed pin works backwards: 0 is full speed, 255 is stop, so a pin that is low at the start lets it run. It wants 0 to 5 V at 20 to 30 kHz. The pulses do not tell the direction. Their wire needs a resistor of 5 kΩ to the 3.3 or 5 V of your board, never to 12 V |
| Worm gear motor, 12 V, 150:1 (FIT0489-D) | DFRobot | 0.22 | 0.78 | — | 32 | 40 | 6-15 | 0.18 | 1 | 150 | — | 167 | — | PWM | [$18.90](https://www.dfrobot.com/product-1484.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-1484.html) | A plain motor with two wires: it needs an H-bridge. The shaft cannot be turned from outside, says the maker. No encoder. Do not let it stand blocked |
| L-type 520 motor with encoder, 1:40 | Yahboom | — | 0.98 | — | — | 300 | 12 | 0.5 | 4 | 40 | 1,760 | 161 | 64.4 × 38 × 66 | PWM, quadrature encoder, JST PH | [$7.90](https://www.yahboom.store/products/l-type-encoder-dc-reduction-motor), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/l-type-encoder-dc-reduction-motor) | Yahboom calls 0.43 N·m its rated torque, which does not fit 12 V and 0.5 A. Counts computed: 11 x 4 x 40. Its plug has encoder B before A. So has Yahboom's 2-channel board; its ROS, MicroROS and 4-channel boards have A before B, and there it may count backwards. The 66 mm are with the shaft |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| TT motor, 200 rpm (3777) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/3777%20TT%20Motor/3777%20TT%20Motor.step), licence MIT |
| Micro metal gearmotor HPCB 12 V, 100:1 | [STEP](https://www.pololu.com/file/0J2042/Pololu%20Micro%20Metal%20Gearmotor%203D%20%28STEP%29%20Models.zip), in it `mmgm-cb.step`, a zip of all micro metal gearmotors |
| 37D gearmotor with encoder, 12 V, 30:1 (4752) | [STEP](https://www.pololu.com/file/0J1868/37d-gearmotor-3d-models.zip), in it `37d-gearmotor-19-30-encoder.step` |
| Micro metal gearmotor HPCB 12 V with encoder, 100:1 (5217) | [STEP](https://www.pololu.com/file/0J2042/Pololu%20Micro%20Metal%20Gearmotor%203D%20%28STEP%29%20Models.zip), in it `mmgm-cb-enc-side-con.step` |
| 25D gearmotor HP 12 V with encoder, 47:1 (4845) | [STEP](https://www.pololu.com/file/0J1647/25d-gearmotor-3d-models.zip), in it `25d-metal-gearmotor-34-47-encoder.step` |
| 37D gearmotor with encoder, 12 V, 70:1 (4754); 37D gearmotor with encoder, 24 V, 50:1 (4693) | [STEP](https://www.pololu.com/file/0J1868/37d-gearmotor-3d-models.zip), in it `37d-gearmotor-50-70-encoder.step` |
| N20 encoder motor, 12 V, 200 rpm (JGA12-N20B) | [STEP](https://github.com/makerspet/store/blob/main/N20-ENC/N20-ENC.step), licence Apache-2.0 |
| N20 with drive on a serial line, 150:1 (DFR1277) | [DXF](https://dfimg.dfrobot.com/wiki/25083/DFR1277_n20-uart-motor_cad_V1.0.zip) |
<!-- models:end -->

## Three sizes

| Figure | TT, the yellow one | N20, micro metal | 37 mm, "JGB37" or "37D" |
|---|---|---|---|
| Supply | 3 to 6 V | 6 or 12 V | 12 or 24 V |
| Safe, all day | very little | about a quarter of stall [1] | 1.0 N·m, whatever the gear ratio [2] |
| Encoder | usually none | yes, on the better ones | yes, 1,920 counts a turn at 30:1 [2] |
| Gear ratios | not given | 5:1 to 1000:1 [1] | not given |
| Price | the cheapest | in between | the dearest; DFRobot's costs about a quarter of Pololu's |
| Robot | about 1 kg, for the table | about 2 kg: [Makerspet](../../robots/makerspet.md), [ROSMO](../../robots/rosmo.md) | up to about 6 kg: [MOSS](../../robots/moss.md) |

**Between the sizes:** the 25 mm motors, such as Pololu's 25D and Yahboom's 310. The 25D bears 0.39 N·m all day [3].

## Which one with an encoder

| You build | Look at | Why |
|---|---|---|
| the cheapest robot that drives straight | a TT motor with an encoder: DFRobot FIT0450 | plastic gears, but it counts |
| 1 to 2 kg on 12 V | Waveshare DCGM-N20 | a fifth of Pololu's price; Pololu gives a full data sheet and brushes that last longer |
| 1 to 2 kg on 2 lithium cells | Yahboom 310 | made for 7.4 V. DFRobot's FIT0483 is made for 6 V, so it wants a converter or a limit on its PWM |
| a car of 3 to 4 kg | Yahboom 520 1:30: its [microROS car](../../robots/yahboom-microros-cars.md) uses it | cheap, 333 rpm |
| tracks, or a slow strong robot | Hiwonder JGB37-520 1:90 or Pololu 37D 70:1 | about 110 and 150 rpm |
| a robot on 24 V | Pololu 37D 24 V | about half the current of the 12 V one, thinner wires |
| a narrow robot | Waveshare DCGM-3865 or Yahboom's L-shaped 520 | the shaft stands beside the motor. The second costs less and stalls with more, 0.98 N·m |

The torques of the Chinese makers and Pololu are converted from kg·cm (1 kg·cm = 0.0981 N·m).

## With the driver on the motor

For a small robot whose board has no H-bridge. The figures are the maker's, and nobody here ran one.

| You have | Take | Know this |
|---|---|---|
| a free servo socket | DFR1114, N20 | one wire sets speed and direction, like a servo that turns without end [6] |
| one serial line and up to four wheels | DFR1277, N20 | each has an address. **It goes on with its last order when your program stops:** we found no time limit in the maker's list of registers [7] |
| 12 V, and a motor that runs for hours | FIT0441, brushless | no brushes to wear. **Its speed pin works backwards: 0 is full speed, 255 is stop** [10]. Hold the pin high from the first line of your program, and test with the wheels off the floor. Its pulses tell how fast, not which way [8] |

**Neither N20 has an encoder.** For a robot that must drive straight take one [with an encoder](#which-one-with-an-encoder).

**A joint that must stay up without current:** the worm gear motor FIT0489-D. It has two wires and **no driver on it**, so it needs an H-bridge. Its shaft cannot be turned from outside [9], so do not use it for a wheel that you want to push by hand, and expect a hard stop.

## Using it

- **Pick speed first, then torque.** Wheel speed in m/s = π × wheel diameter in m × rpm ÷ 60. A 65 mm wheel at 100 rpm does 0.34 m/s, a
  good indoor speed (computed).
- **Driver:** an H-bridge that carries the motor's **stall** current: [small DC motor drivers](../motor-drivers/dc-motor-driver.md).
- **Counting an encoder:** a sheet says 11 "lines" or "PPR" for each turn of the motor. With both edges of both signals that makes 4 x 11 x the
  gear ratio for each turn of the wheel: 1,320 at 1:30. Pololu's "CPR" has the 4 in it already [3].
- **Encoder:** two signals a quarter turn apart. A microcontroller with counters reads them without losing any:
  [Choose an MCU and firmware stack](../../guides/choose-an-mcu-and-firmware-stack.md).
- **Speed loop:** a PID loop at about 50 to 100 times a second on the microcontroller, never on the computer over WiFi.

## Traps

- **Stall torque is not for use.** Pololu's stall figures are extrapolated; it advises a quarter of the stall current or less for a
  running motor [1], and 1.0 N·m at most on its 37 mm gearboxes [2]. A 150:1 motor "with 4.8 N·m" breaks its own gears.
- **Check a "rated torque" against the current.** Yahboom gives its 520 motor 0.32 N·m rated at 0.3 A and 12 V [4]. That is 3.6 W going in, but
  0.32 N·m at 300 rpm would be 10 W coming out (computed). Hiwonder rates its 1:30 motor of the same kind at 1.2 kg·cm, a third of that [5].
  Plan with a quarter of stall.
- **The wheel turns forward and the count goes down?** Then A and B of the encoder are swapped. Yahboom's L-shaped 520 has B before A on its plug, its 4-channel driver expects A before B and has a setting for the other order [11][12]. Swap the two in the program, not in the plug.
- **A blocked wheel burns the motor in seconds** [1]. Watch the encoder: full power and no counts means stop.
- **Cheap copies differ.** The same "JGB37-520" comes with many windings and ratios. Measure rpm and stall current on the one you got.
- **Gear play** of a few degrees makes the first centimetre after a stop uncertain.

## Alternatives

- [Waveshare DDSM115](waveshare-ddsm115.md): no gears, no H-bridge, closed loop inside; from 5 kg up it is the better buy.
- [Feetech STS3215](feetech-sts3215.md) in wheel mode: one cable for all motors, but slow.
- Compared in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

## Sources

1. [Pololu: micro metal gearmotors, table and limits](https://www.pololu.com/category/60/micro-metal-gearmotors), accessed 2026-12-23
2. [Pololu: 30:1 37D gearmotor with encoder, with the table of all ratios](https://www.pololu.com/product/4752), accessed 2026-12-23
3. [Pololu: 47:1 25D gearmotor with encoder](https://www.pololu.com/product/4845), accessed 2026-12-24
4. [Yahboom: 520 motor with encoder](https://www.yahboom.store/products/md520), accessed 2026-12-24
5. [Hiwonder: 520 motor with encoder, all ratios](https://www.hiwonder.com/products/hall-encoder-dc-geared-motor), accessed 2026-12-24
6. [DFRobot wiki: N20 with drive on servo pulses](https://wiki.dfrobot.com/dfr1114), accessed 2026-12-29
7. [DFRobot wiki: N20 on a serial line, its registers](https://wiki.dfrobot.com/dfr1277/docs/25091), accessed 2026-12-29
8. [DFRobot wiki: brushless motor with driver](https://wiki.dfrobot.com/fit0441), accessed 2026-12-29
9. [DFRobot: worm gear motor, 12 V, 40 rpm](https://www.dfrobot.com/product-1484.html), accessed 2026-12-29
10. [DFRobot wiki: sample program of the FIT0441](https://wiki.dfrobot.com/fit0441/docs/18196), accessed 2026-12-29
11. [Yahboom: L-type 520 motor, with its plug](https://www.yahboom.store/products/l-type-encoder-dc-reduction-motor), accessed 2026-12-29
12. [Yahboom: commands of the 4-channel driver, motor type](https://github.com/YahboomTechnology/4-Channel-Motor-Drive-Module), accessed 2026-12-29
