---
type: part
name: Current and power monitors
summary: "Small boards that tell the robot how full its battery is and what each branch takes. Which one survives a 24 V or 36 V pack, how much current each can carry, and why four boards and a servo board all want the same address."
tags: [power-design, raspberry-pi, arduino]
keywords: [current-sensor, power-monitor, ina219, ina226, ina228, ina260, ina3221, acs72981, acs724, shunt, hall, battery-level, wattmeter, coulomb-counter, sen0291, dfrobot, gravity]
kind: current-sensor
alternatives: [bms, battery, voltage-converter]
evidence: researched
last_verified: 2026-12-24
---

# Current and power monitors

They sit in the plus wire and report volts and amperes. With one of them a robot drives home before the battery is empty, and a blocked motor is seen
before it burns.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Supply (V) | Voltage limit (V) | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| INA219 board (904) | Adafruit | 3-5 | 26 | 3.2 | — | 25.6 × 20.4 × 4.7 | I2C | [$9.95](https://www.adafruit.com/product/904), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/904) | 26 V is where the chip breaks. Too low for a pack of 8 LiFePO4 cells, and too tight for 6 Li-ion cells. Four addresses |
| INA3221 board (6062) | Adafruit | 2.7-5.5 | 26 | 3.2 | 5.8 | 38.6 × 22.9 × 10.5 | I2C | [$10.95](https://www.adafruit.com/product/6062), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/6062) | 3.2 A on each branch. Two addresses |
| INA260 board (4226) | Adafruit | 3-5 | 36 | 15 | — | 22.9 × 22.8 × 2.7 | I2C | [$9.95](https://www.adafruit.com/product/4226), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/4226) | For a 24 V robot that takes less than 15 A. The size is without its screw terminal. Four addresses |
| INA228 board (5832) | Adafruit | 3-5 | 85 | 10 | 3.3 | 25.8 × 20.2 × 10.1 | I2C | [$14.95](https://www.adafruit.com/product/5832), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/5832) | Address 0x40 at the start. The one for 36 V and 48 V packs |
| INA226 | Texas Instruments | 2.7-5.5 | 36 | — | — | — | I2C | [$2.27](https://www.ti.com/product/INA226), 2026-12-24 | [2026-12-24](https://www.ti.com/lit/ds/symlink/ina226.pdf) | The price is for one chip, rounded. The resistor sets the current. Cheap boards with it differ: read the number on their resistor |
| ACS72981-050B3 carrier (5270) | Pololu | 3-3.6 | — | 50 | — | 35.6 × 30.5 | analog | [$16.95](https://www.pololu.com/product/5270), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/5270) | 1.65 V means no current, then 26.4 mV for each ampere. Only 3.3 V; others go to 200 A or take 5 V. The size is turned from inches |
| INA219 wattmeter (SEN0291) | DFRobot | 3.3-5.5 | 26 | 8 | 4 | 30 × 22 | Gravity, I2C, screw terminal | [$6.90](https://www.dfrobot.com/product-1827.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0291) | 26 V is where the chip breaks. A resistor of 10 mΩ. Calibrate it once by hand. Addresses 0x40, 0x41, 0x44 and 0x45 |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| INA219 board (904) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/904%20INA219%20Stemma/904%20INA219%20Stemma.step) | 25.4 × 20.32 × 1.57 | 4 × Ø2.5, 20.32 × 15.24 apart, the first at (2.54, 2.54) | 2.96 above, 0 below | — |
| INA3221 board (6062) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/6062%20INA3221%20Power%20Monitor/6062%20INA3221%20Power%20Monitor.step), licence MIT | 38.35 × 22.86 × 1.57 | 2 × Ø2.5, at (2.54, 20.32), (35.81, 20.32) | 8.4 above, 1.93 below | With the terminal block, whose pins reach out below |
| INA228 board (5832) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/5832%20INA228%20STEMMA%20QT/5832%20INA228%20STEMMA%20QT.step) | 25.4 × 20.32 × 1.57 | 2 × Ø2.5, at (2.54, 17.78), (22.86, 17.78) | 8.5 above, 2.03 below | With the terminal block, whose pins reach out below |
| ACS72981-050B3 carrier (5270) | [STEP](https://www.pololu.com/file/0J2048/acs72981xlr-current-sensor-large-carriers.step) | 30.48 × 35.56 × 1.58 | 2 × Ø3.2, at (26.67, 3.81), (26.67, 31.75) | 1.6 above, 0 below | Two more holes, 8.4 mm wide, take the cables of the current |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## The voltage comes first

A pack is higher when it is full, and a braking motor lifts it more. Above the limit the chip breaks, and a dead monitor can take the I2C bus with it.

| Pack | Full (computed) | INA219, INA3221 (26 V) | INA260, INA226 (36 V) | INA228 (85 V) |
|---|---|---|---|---|
| 3 Li-ion cells | 12.6 V | yes | yes | yes |
| 6 Li-ion cells | 25.2 V | **too tight** | yes | yes |
| 8 LiFePO4 cells | 29.2 V | **no** | yes | yes |
| 10 Li-ion cells, a hoverboard's pack | 42 V | **no** | **no** | yes |

26 V is the INA219's absolute limit, not a safe working point [1]. For the INA226 that limit is 40 V, and 36 V is where it measures [2]. The full voltages count 4.2 V
for a Li-ion cell and 3.65 V for LiFePO4.

## Which one

| Job | Take | Why |
|---|---|---|
| The computer's or one servo branch, up to 3 A | INA219 | on many robots, [MOSS](../../robots/moss.md) among them |
| The same, up to 8 A | INA219 with a smaller resistor, SEN0291 | cheaper than Adafruit's, with a Gravity plug and screw terminals. Still only 26 V |
| Three branches with one board | INA3221 | one address instead of three |
| The whole of a small robot, up to 15 A | INA260 | the resistor is inside. The [JPL rover](../../robots/jpl-open-source-rover.md) has one |
| 36 V and 48 V packs | INA228 | 85 V, up to 10 A |
| The main cable of a strong robot | ACS72981 | up to 50 A, and to 200 A in other versions; the signal side is isolated |
| Your own circuit board | INA226 with a resistor | you set the range |

**A smart BMS knows it already.** If the pack has one with a data plug, read that first: [BMS](../power/bms.md).

## Using it

- **In the plus wire,** between fuse and load, with the common ground joined. Both a resistor and a fuse stay in that wire: the monitor
  replaces no [fuse](../power/fuse.md).
- **Feed the board with the voltage of your controller's pins.** On these boards the signals follow the supply [3].
- **The resistor costs volts and makes heat:** 0.1 Ω on the INA219 board takes 0.32 V at 3.2 A. The 2 mΩ of the INA260 take 0.03 V at 15 A (both computed).
- **How full is it?** The voltage tells it only at rest. Add up the current over time, and set it to full after each charge.
- **Choose the size of the resistor:** the INA226 measures 81.92 mV at most, so 2 mΩ reach about 41 A (computed) [2].

## Traps

- **They all start at address 0x40:** INA260 [4], INA228 [3], INA3221 [5] and INA219. So does the PCA9685 servo board [6]. Change the jumpers before you connect
  two of them.
- **A program for one INA219 board is wrong for the other.** Adafruit's has 0.1 Ω, DFRobot's 0.01 Ω [7]: with the wrong value the amperes are out by ten times.
- **3.2 A is little.** Two larger servos that start together take more. The board gets hot, and the reading stops at its limit.
- **The ACS72981 has an analog output.** Its zero is half the supply: noise on the 3.3 V becomes amperes. Use a quiet supply and take the zero with the motors off.
- **Copies on marketplaces** carry any resistor. Read the number on it (R100 is 0.1 Ω, R002 is 2 mΩ) and put that in your program.

## Alternatives

- **A voltage divider** of two resistors tells the voltage alone, for a few cents: [OpenBot](../../robots/openbot.md) does it so.
- **The motor driver:** many report their current, such as [ODrive](../motor-drivers/odrive.md).

## Sources

1. [Texas Instruments: INA219 data sheet](https://www.ti.com/lit/ds/symlink/ina219.pdf), accessed 2026-12-24
2. [Texas Instruments: INA226 data sheet](https://www.ti.com/lit/ds/symlink/ina226.pdf), accessed 2026-12-24
3. [Adafruit: INA228 guide, pins](https://learn.adafruit.com/adafruit-ina228-i2c-power-monitor/pinouts), accessed 2026-12-24
4. [Adafruit: INA260 guide, pins](https://learn.adafruit.com/adafruit-ina260-current-voltage-power-sensor-breakout/pinouts), accessed 2026-12-24
5. [Adafruit: INA3221 board](https://www.adafruit.com/product/6062), accessed 2026-12-24
6. [Adafruit: PCA9685 guide, pins](https://learn.adafruit.com/16-channel-pwm-servo-driver/pinouts), accessed 2026-12-24
7. [DFRobot wiki: INA219 wattmeter](https://wiki.dfrobot.com/sen0291), accessed 2026-12-29
