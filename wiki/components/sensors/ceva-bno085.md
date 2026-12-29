---
type: part
name: CEVA BNO085 IMU
summary: A motion sensor that works out its own orientation and sends a ready angle, right to about 2° at rest and 3.5° in motion; the usual tilt and heading sensor of open robots, now that Bosch no longer recommends the older BNO055.
tags: [sensor-fusion]
keywords: [bno085, bno086, bno080, bno08x, bno055, ceva, bosch, imu, ahrs, orientation, balance, heading, uart-rvc]
kind: imu
alternatives: [imu]
evidence: researched
last_verified: 2026-12-23
---

# CEVA BNO085 IMU

Accelerometer, gyroscope, compass and a small processor in one chip. Plain sensors give you raw numbers to filter; this one gives the
angle itself. Robots use it to stay upright, to notice that they tip, and to correct the heading of wheel odometry.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rate (Hz) | Axes | Angle error (°) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| BNO085 | CEVA | — | 9 | 2.0-3.5 | 3.3 | — | I2C, SPI, UART | [$15.38](https://www.digikey.com/en/products/detail/ceva-technologies-inc/BNO085/9445940), 2026-12-25 | [2026-12-23](https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf) | The price is that of the bare chip. Error at rest and in motion, with the compass |
| BNO086 | CEVA | up to 1000 | — | — | — | — | — | [$15.79](https://www.digikey.com/en/products/detail/ceva-technologies-inc/BNO086/14114190), 2026-12-25 | [2026-12-23](https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf) | — |
| BNO085 board (4754) | Adafruit | — | 9 | — | 3.3-5 | — | I2C, SPI, UART | [$29.50](https://www.adafruit.com/product/4754), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/4754) | — |
| BNO055 board (2472) | Adafruit | — | — | — | — | — | — | [$34.95](https://www.adafruit.com/product/2472), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/2472) | — |
| LSM6DSOX board (4438) | Adafruit | — | 6 | — | 3.3-5 | 25.6 × 17.8 × 4.6 | I2C, SPI | [$11.95](https://www.adafruit.com/product/4438), 2026-12-23 | [2026-12-24](https://www.adafruit.com/product/4438) | Out of stock at the maker's shop on 2026-12-24 |
| ICM-20948 board (4554) | Adafruit | — | 9 | — | 3.3-5 | 25.7 × 17.7 × 4.6 | I2C | [$19.95](https://www.adafruit.com/product/4554), 2026-12-23 | [2026-12-24](https://www.adafruit.com/product/4554) | — |
| BNO055 board (SEN0374) | DFRobot | — | 9 | — | 3.3-5.5 | 19 × 21 | I2C | [$17.90](https://www.dfrobot.com/product-2142.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0374) | Address 0x28. The other pins bear 3.3 V only. A row of pins, no plug. The chip is not for new designs, says Bosch |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| BNO085 board (4754) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/4754%20BNO085%20STEMMA%20QT/4754%20BNO085%20STEMMA%20QT.step) | 25.4 × 22.86 × 1.57 | 4 × Ø2.5, 20.32 × 17.78 apart, the first at (2.54, 2.54) | 2.96 above, 0 below | — |
| BNO055 board (2472) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/2472%20BNO055%20Breakout/2472%20BNO055%20Breakout.step), licence MIT | 26.67 × 20.32 × 1.57 | 4 × Ø2.5, 21.59 × 15.24 apart, the first at (2.54, 2.54) | 2.66 above, 0 below | — |
<!-- models:end -->

## Specs

| Output | What it uses | Error | Take it for |
|---|---|---|---|
| Rotation vector | all three sensors | 2.0° at rest, 3.5° moving; in practice about 5° [1] | which way is north, outdoors |
| **Game rotation vector** | no compass | 1.5° and 2.5° of tilt; the heading drifts 0.5° a minute [1] | **indoor robots:** balance, tilt, turning |
| Gyro rotation vector | mostly the gyroscope | | fast balance, up to 1,000 times a second on the BNO086 [1] |

The angle is 3.7 ms old at 200 readings a second [1]. The chip is built on Bosch hardware: Adafruit says that
it uses the same hardware as the BNO055, by an agreement between the two firms, with very different firmware [2].

## Using it

- **Take the game rotation vector indoors.** Motors, batteries and steel in the floor turn a compass by tens of degrees.
- **I2C, SPI or a serial line.** The simplest is the UART-RVC mode: heading, tilt and acceleration, streamed with no set-up [3].
- **Mount it stiffly, near the middle, away from motors.** Write down which way its axes point, and check: tilt the robot forward, and the
  number in ROS must say forward.
- **In ROS 2** give it to [robot_localization](../../software/perception/robot-localization.md) with the wheel odometry.

## Traps

- **It does not get on with an ESP32 over I2C.** The chip breaks the I2C rules in places. Adafruit names the ESP32, the ESP32-S3 and I2C
  multiplexers as trouble, and the RP2040, STM32F4 and nRF52840 as fine [3]. On an ESP32 use the serial mode or SPI.
- **The BNO055 is on its way out.** Bosch marks it "not recommended for new designs", with no stock of its own [4]. Boards are still sold,
  and many robots here have one. DFRobot's costs half of Adafruit's, so take that one for a repair. Do not start a new design with it.
- **It calibrates itself while it moves.** After power-on, the first minute is worse. Do not zero your robot in that minute.
- **It cannot tell you where you are.** Adding up acceleration gives metres of error within seconds.

## Alternatives

- **A plain 6-axis chip** such as the LSM6DSOX or the 9-axis ICM-20948, with a filter on your microcontroller:
  cheaper, faster, and yours to tune. Good for balancing robots.
- **For shaking robots, for the CAN bus, or in a closed box:** [Motion sensors](imu.md) compares the BMI088, Damiao's and WitMotion's modules
  and the old MPU-6050.
- **The IMU inside a depth camera** or a [Livox Mid-360](livox-mid-360.md): already paid for, and in step with the pictures or points.

## Sources

1. [CEVA: BNO08X data sheet v1.17](https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf), accessed 2026-12-23
2. [Adafruit: BNO085 board](https://www.adafruit.com/product/4754), accessed 2026-12-23
3. [Adafruit: BNO085 guide, with its warning on I2C](https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085/overview), accessed 2026-12-23
4. [Bosch Sensortec: BNO055](https://www.bosch-sensortec.com/products/smart-sensor-systems/bno055/), accessed 2026-12-23
