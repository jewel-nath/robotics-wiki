---
type: part
name: CEVA BNO085 IMU
summary: A motion sensor that works out its own orientation and sends a ready angle, right to about 2° at rest and 3.5° in motion, for $30 on a board; the usual tilt and heading sensor of open robots, now that Bosch no longer recommends the older BNO055.
tags: [bno085, bno086, bno080, bno08x, bno055, ceva, bosch, imu, ahrs, orientation, sensor-fusion, balance, heading, uart-rvc]
category: sensor
subcategory: imu
maker: CEVA, on a chip made by Bosch Sensortec
model: BNO085
specs: {axes: 9, error_static_deg: 2.0, error_dynamic_deg: 3.5, heading_drift_deg_per_min: 0.5, latency_ms: "3.7 at 200 Hz", supply_v: "3.3, 5 on breakout boards"}
interfaces: [i2c, spi, uart]
cost: {usd: 29.5, qty: 1, as_of: 2026-12-23, source: "https://www.adafruit.com/product/4754"}
where_to_buy:
  - {seller: Adafruit, url: "https://www.adafruit.com/product/4754", as_of: 2026-12-23}
datasheet: "https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf"
alternatives: []
evidence: researched
last_verified: 2026-12-23
---

# CEVA BNO085 IMU

Accelerometer, gyroscope, compass and a small processor in one chip. Plain sensors give you raw numbers to filter; this one gives the
angle itself. Robots use it to stay upright, to notice that they tip, and to correct the heading of wheel odometry.

## Specs

| Output | What it uses | Error | Take it for |
|---|---|---|---|
| Rotation vector | all three sensors | 2.0° at rest, 3.5° moving; in practice about 5° [1] | which way is north, outdoors |
| **Game rotation vector** | no compass | 1.5° and 2.5° of tilt; the heading drifts 0.5° a minute [1] | **indoor robots:** balance, tilt, turning |
| Gyro rotation vector | mostly the gyroscope | | fast balance, up to 1,000 times a second on the BNO086 [1] |

The angle is 3.7 ms old at 200 readings a second [1]. Adafruit's board costs $29.50 [2].

## Using it

- **Take the game rotation vector indoors.** Motors, batteries and steel in the floor turn a compass by tens of degrees.
- **I2C, SPI or a serial line.** The simplest is the UART-RVC mode: heading, tilt and acceleration, streamed with no set-up [3].
- **Mount it stiffly, near the middle, away from motors.** Write down which way its axes point, and check: tilt the robot forward, and the
  number in ROS must say forward.
- **In ROS 2** give it to [robot_localization](../../software/perception/robot-localization.md) with the wheel odometry.

## Traps

- **It does not get on with an ESP32 over I2C.** The chip breaks the I2C rules in places. Adafruit names the ESP32, the ESP32-S3 and I2C
  multiplexers as trouble, and the RP2040, STM32F4 and nRF52840 as fine [3]. On an ESP32 use the serial mode or SPI.
- **The BNO055 is on its way out.** Bosch marks it "not recommended for new designs", with no stock of its own [4]. Boards are still sold
  ($34.95 [5]), and many robots here have one. Do not start a new design with it.
- **It calibrates itself while it moves.** After power-on, the first minute is worse. Do not zero your robot in that minute.
- **It cannot tell you where you are.** Adding up acceleration gives metres of error within seconds.

## Alternatives

- **A plain 6-axis chip** such as the LSM6DSOX ($11.95 [6]) or the 9-axis ICM-20948 ($19.95 [7]), with a filter on your microcontroller:
  cheaper, faster, and yours to tune. Good for balancing robots.
- **The IMU inside a depth camera** or a [Livox Mid-360](livox-mid-360.md): already paid for, and in step with the pictures or points.

## Sources

1. [CEVA: BNO08X data sheet v1.17](https://www.ceva-ip.com/wp-content/uploads/BNO080_085-Datasheet.pdf), accessed 2026-12-23
2. [Adafruit: BNO085 board](https://www.adafruit.com/product/4754), accessed 2026-12-23
3. [Adafruit: BNO085 guide, with its warning on I2C](https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085/overview), accessed 2026-12-23
4. [Bosch Sensortec: BNO055](https://www.bosch-sensortec.com/products/smart-sensor-systems/bno055/), accessed 2026-12-23
5. [Adafruit: BNO055 board](https://www.adafruit.com/product/2472), accessed 2026-12-23
6. [Adafruit: LSM6DSOX board](https://www.adafruit.com/product/4438), accessed 2026-12-23
7. [Adafruit: ICM-20948 board](https://www.adafruit.com/product/4554), accessed 2026-12-23
