---
type: part
name: ROBOTIS Dynamixel Y and P series
summary: "ROBOTIS's 24 V motors for large robots: the round YM070 and YM080 with 14.6 and 26 N·m all day and hardly any play, and the slim PH42 for wrists; precise and well documented, at many times the price of a CAN motor of the same strength."
tags: [torque-control]
keywords: [robotis, dynamixel-y, dynamixel-p, ym070, ym080, ph42, rs485, actuator, backlash, brake, humanoid, ai-worker]
kind: joint-motor
alternatives: [damiao-dm-j, robotis-dynamixel-x]
evidence: vendor-claim
last_verified: 2026-12-24
---

# ROBOTIS Dynamixel Y and P series

Motor, gears, driver and two encoders in one housing, on 24 V and RS485. They move the arms of the
[ROBOTIS AI Worker](../../robots/robotis-ai-worker.md). Take them where a joint must be exact, and where the budget allows it.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Rated torque (N·m) | Peak torque (N·m) | Rated speed (rpm) | No-load speed (rpm) | Supply (V) | Rated current (A) | Gear ratio | Counts a turn | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dynamixel-Y YM070-210-R099-RH | 14.6 | 31.7 | 20.2 | 57.3 | 24 | — | 99 | 51,904,512 | 790 | Ø70 × 71.1 | RS485 | [$2,748.39](https://robotis.us/products/ym070-210-r099-rh), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/y_series/ym070-210-r099-rh/) | Its currents, 11 A and 20.8 A, are those inside the motor, not of the supply |
| Dynamixel-Y YM080-230-R099-RH | 26.0 | 61.4 | 20.2 | 32.2 | 24 | — | 99 | 51,904,512 | 1,200 | Ø80 × 78.1 | RS485 | [$3,070.39](https://robotis.us/products/ym080-230-r099-rh), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/y_series/ym080-230-r099-rh/) | Its currents, 10.7 A and 22.4 A, are those inside the motor, not of the supply |
| Dynamixel-P PH42-020-S300-R | 5.1 | — | 29.2 | 32.7 | 24 | 1.5 | 303.75 | 607,500 | 340 | 42 × 84 × 42 | RS485 | [$1,897.39](https://robotis.us/products/dynamixel-ph42-020-s300-r), 2026-12-24 | [2026-12-24](https://docs.robotis.com/docs/dxl/model_reference/p_series/ph42-020-s300-r/) | — |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Dynamixel-Y YM070-210-R099-RH | [STEP](https://en.robotis.com/service/download.php?no=2175) |
| Dynamixel-Y YM080-230-R099-RH | [STEP](https://en.robotis.com/service/download.php?no=2183) |
| Dynamixel-P PH42-020-S300-R | [STEP](https://en.robotis.com/service/download.php?no=1266) |
<!-- models:end -->

## Reading the name

YM080-230-**R099**-RH: 80 mm wide, 230 W, gears of 99:1. The letter tells more:

| Letter | What is inside the YM080-230 | Good to know |
|---|---|---|
| R | gears, no brake [1] | the ones in the table above |
| A | gears and a spring brake that holds without power [2] | 350 g heavier and 22 mm longer [1][2] |
| B | a brake and no gears [3] | for a gearbox of your own |

Unlike the X series, these have a **rated torque** in their data sheet, so no guess is needed.

## Using it

- **The backup battery comes first.** The Y motors count their turns with a small battery. ROBOTIS asks you to put it in and to set it up
  before the first use [1].
- **RS485 at up to 10.5 Mbaud** [1][4]. The [U2D2](../motor-drivers/servo-adapter.md) reaches 6 Mbaud, and it does not feed the motors.
- **Play:** under 3 arc minutes on the YM080 [1].

## Traps

- **An arm falls without a brake.** The R types have none [1]. For a shoulder above people or a lift take an A type.
- **The current in the sheet is not that of the supply.** ROBOTIS gives the current inside the motor for the Y series [1]. Size the supply by
  power: the YM080 puts out up to 230 W [1], and it takes more than that.
- **The peak is for a moment.** At or near it the motor soon stops itself with an overload error [1].

## Alternatives

- [Damiao DM-J](damiao-dm-j.md): 20 N·m all day from the DM-J8009P for a small part of the price, with more play and thinner documents.
- [Dynamixel X](robotis-dynamixel-x.md): the same software for joints of a few newton metres.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

<!-- papers:start -->
## Papers

- **[Actuator Reality Shaping](../../papers/small-walkers.md#actuator-reality-shaping),** 2026: Turn it round: give each servo a controller of your own that makes it move like the simple motor in the simulator, and train on that.
<!-- papers:end -->

## Sources

1. [ROBOTIS Docs: YM080-230-R099-RH](https://docs.robotis.com/docs/dxl/model_reference/y_series/ym080-230-r099-rh/), accessed 2026-12-24
2. [ROBOTIS Docs: YM080-230-A099-RH](https://docs.robotis.com/docs/dxl/model_reference/y_series/ym080-230-a099-rh/), accessed 2026-12-24
3. [ROBOTIS Docs: YM080-230-B001-RH](https://docs.robotis.com/docs/dxl/model_reference/y_series/ym080-230-b001-rh/), accessed 2026-12-24
4. [ROBOTIS Docs: PH42-020-S300-R](https://docs.robotis.com/docs/dxl/model_reference/p_series/ph42-020-s300-r/), accessed 2026-12-24
