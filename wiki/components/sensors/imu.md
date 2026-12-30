---
type: part
name: Motion sensors (IMU)
summary: "A plain chip that you filter yourself, a chip that gives ready angles, or a closed module on CAN or serial: which motion sensor for a balancing robot, a legged one, a base or a small drone, what vibration does to it, and what to do with the old MPU-6050."
tags: [sensor-fusion, flight-control, can-bus]
keywords: [stale-data, clock-stretching, mounting-tilt, bno055, quadruped, imu, gyroscope, accelerometer, mpu6050, mpu9250, bmi088, bmi270, lsm6dsv16x, icm-45686, icm-42688, vibration, aliasing, clipping, whoami, drone, tokmas, dm-imu-l1, wt901c, witmotion, damiao, hexfellow, y200, canopen, grove, ahrs, drift, balance, madgwick, bmi323, bmm350, bmp581, sen0696, dfrobot, 10dof, yahboom, icm-42670-p, qmc5883p, usb-imu]
kind: imu
alternatives: [ceva-bno085]
evidence: researched
last_verified: 2026-12-30
---

# Motion sensors (IMU)

An IMU feels turning and acceleration, and from both a program works out the tilt. The usual choice for a first robot has its own page: the
[BNO085](ceva-bno085.md) gives ready angles. This page is about the others.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rate (Hz) | Axes | Angle error (°) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MPU-6050 board (3886) | Adafruit | — | 6 | — | — | 3.3-5 | 1.8 | 26 × 17.8 × 4.6 | I2C | [$12.95](https://www.adafruit.com/product/3886), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/3886) | Address 0x68. The signal pins take the voltage of the supply. Out of stock at the maker's shop on 2026-12-24 |
| Grove 6-Axis (BMI088) | Seeed Studio | — | 6 | — | — | 3.3-5 | — | — | I2C | [$28.15](https://www.seeedstudio.com/Grove-6-Axis-Accelerometer-Gyroscope-BMI088.html), 2026-12-24 | [2026-12-24](https://wiki.seeedstudio.com/Grove-6-Axis_Accelerometer%26Gyroscope_BMI088/) | Up to 24 g and 2,000° a second. Two addresses, 0x19 and 0x69. Shown as a sale price |
| DM-IMU-L1 | Damiao | 100-1000 | 6 | — | 0.47 | 5-28 | 11.5 | 36 × 26 × 9 | CAN, RS485, USB | [$35](https://aifitlab.com/products/damiao-dm-imu-l1-bmi088), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/damiao-dm-imu-l1-bmi088), a seller's figures | Its heading drifts 12.7° in an hour, tilt less than 0.1°. Without cables. It heats itself: 2.5 W while it warms up |
| Y200 | HEXFELLOW | up to 200 | 9 | 0.15 | — | 12-60 | — | 60 × 60 × 15 | CAN, USB C, XT30 | [$160](https://www.seeedstudio.com/Hex-Y200-IMU-p-6473.html), 2026-12-29 | [2026-12-29](https://files.seeedstudio.com/products/Hex/Y200_IMU_Specification.pdf) | Speaks CANopen at 500 kbit/s, node 0x10. The angle error is that of both tilts, 0.2° for the heading without a reference. Measures up to 12 g. Two switches turn its end resistor on. On back order on 2026-12-29 |
| WT901C-TTL | WitMotion | up to 200 | 9 | 0.2 | — | 5 | 14.25 | 51.3 × 36 × 15 | UART | [$40](https://aifitlab.com/products/witmotion-wt901c-sensor), 2026-12-24 | [2026-12-24](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/WitMotion-WT901C-TTL-Datasheet.pdf?v=1783331314) | Error of the tilt, lying level. The mass is the shop's. The RS232 and RS485 versions look the same and take up to 36 V: never feed this one with their supply |
| BMI270 | Bosch Sensortec | up to 6400 | 6 | — | — | 1.71-3.6 | — | 2.5 × 3 × 0.83 | SPI, I2C | [$2.26](https://www.lcsc.com/product-detail/C2836813.html), 2026-12-28 | [2026-12-28](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi270-ds000.pdf) | Up to 16 g and 2,000° a second. Needs a file of 8 KB written into it at every start |
| LSM6DSV16XTR | STMicroelectronics | up to 7680 | 6 | — | — | 1.71-3.6 | — | 2.5 × 3 × 0.83 | SPI, I2C | [$2.88](https://www.lcsc.com/product-detail/C5267406.html), 2026-12-28 | [2026-12-28](https://datasheet.lcsc.com/datasheet/pdf/7d66556bb254f99e058243c7371e051d.pdf?productCode=C5267406) | Up to 16 g |
| ICM-42688-P | TDK InvenSense | up to 32000 | 6 | — | — | 1.71-3.6 | — | 2.5 × 3 × 0.91 | SPI, I2C | [$22.38](https://www.lcsc.com/product-detail/C1850418.html), 2026-12-28 | [2026-12-28](https://datasheet.lcsc.com/datasheet/pdf/d5f9e170444ac167b391a8574fc574ca.pdf?productCode=C1850418) | Up to 16 g. Another maker sells a different chip under this name: order by the shop's number |
| 10 DOF IMU, BMI323, BMM350 and BMP581 (SEN0696) | DFRobot | — | 9 | — | — | 3.3-5 | — | 32 × 27 | Gravity, I2C, UART | [$19.90](https://www.dfrobot.com/product-3126.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0696) | Raw values only: the angles are worked out by a program on the PC, not on the board. The tenth is the air pressure. Four addresses, 0x4A to 0x4D. Without the pressure SEN0694, without compass too SEN0692, each cheaper |
| IMU sensor module, 6 axes (YB-MRA02) | Yahboom | 10-100 | 6 | — | — | 3.3-5 | 3.9 | 31 × 24.6 | USB C, UART, I2C | [$15](https://www.yahboom.store/products/yahboom-imu-sensor-modules), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/yahboom-imu-sensor-modules) | Chip ICM-42670-P and a processor of 72 MHz. 25 readings a second as it comes. Up to 16 g and 2,000 °/s. The rows of pins are in the bag, not soldered. The maker promises 0.05° for the tilt at rest and names no figure for the heading |
| IMU sensor module, 10 axes | Yahboom | 10-100 | 9 | — | — | 3.3-5 | 3.9 | 31 × 24.6 | USB C, UART, I2C | [$19](https://www.yahboom.store/products/yahboom-imu-sensor-modules), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/yahboom-imu-sensor-modules) | The tenth axis is the air pressure. Compass QMC5883P, pressure WF280A. With the compass alone $17 |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| DM-IMU-L1 | [STEP](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/DM-IMU-L1_BMI088_-stp.zip), from the shop AIFITLAB |
| 10 DOF IMU, BMI323, BMM350 and BMP581 (SEN0696) | [DXF](https://dfimg.dfrobot.com/wiki/23757/SEN0696_10-dof-imu-sensor_cad_V1.0.zip) |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Robot | Take | Why |
|---|---|---|
| A base that should drive straight | [BNO085](ceva-bno085.md) | ready angles, no filter to write |
| Walks, jumps, shakes | BMI088 | Bosch's chip measures up to 24 g and is made to stand vibration [1]. [Crazyflie](../../robots/crazyflie.md) and [Microban](../../robots/microban.md) have it. A robot dog of 0.4 kg does with a BMI270 at ±16 g, read 200 times a second [22] |
| Has Damiao motors, or a long cable | DM-IMU-L1 | the same chip in a case, on the CAN bus or RS485, from a supply of 5 to 28 V |
| Has a battery of up to 48 V and a dirty place for the sensor | HEXFELLOW Y200 | potted in metal, 12 to 60 V, on the CAN bus with ready angles [16]. Dearer than the others |
| Hangs on a computer by USB, or on a small board, for little money | Yahboom's module with 6 axes | ready angles over USB-C, serial or I2C for half the price of a BNO085 board. 25 readings a second as it comes, 100 at most [21]: enough for a base, too slow for a balancing robot or a drone. The compass costs little more, but [motors spoil it](#traps) |
| Needs a closed box on a serial line | WT901C | sends angles 200 times a second at most |
| A small drone, or a circuit board of your own | a bare LSM6DSV16X or BMI270 on SPI | cheap, quiet, and read thousands of times a second: [the chips compared](#bare-chips-for-your-own-board) |
| Is a small build with Gravity plugs, and wants compass and height too | SEN0696 | BMI323, BMM350 and BMP581 on one board [19]. You get raw values: the angles are only worked out by its program on the PC. The maker measured one board: at rest at most 0.34 °/s and 0.08 m of height in 15 minutes, but a magnet 5 cm away moved the compass by 134 µT [20]. Keep it away from motors |
| Follows an old tutorial | MPU-6050 | it still works. For a new design take a newer chip |
| Has a depth camera or 3D lidar | the IMU inside it | in step with its pictures or points |

- **Six axes or nine?** The compass is the ninth part, and motors and steel spoil it. Indoors six are enough: tilt is exact, and the heading comes from
  the wheels and the lidar.
- **MPU-9250 in a parts list?** Adafruit sells the ICM-20948 as its upgrade: it is on the [BNO085's page](ceva-bno085.md).

## Using it

- **Heading drifts, tilt does not.** The maker of the DM-IMU-L1 gives 12.7° in an hour for the heading, and less than 0.1° for both tilts [2]. Gravity
  corrects tilt; nothing corrects the heading without a compass, wheels or a map.
- **Join it with the wheels:** [what a gyro adds](../../concepts/kalman-filter.md).
- **Hold still at the start.** Read the gyroscope for two seconds and take its mean away. That removes most of the drift.
- **Screw it down hard,** near the middle. Soft tape makes a filter that you do not know.
- **Check the axes:** tip the robot forward, and the pitch in ROS must follow with the right sign.
- **In ROS 2** give angle and turning speed to [robot_localization](../../software/perception/robot-localization.md). The steps are in
  [perception-slam](../../../skills/perception-slam/SKILL.md).

## Bare chips for your own board

Typical figures from the makers' data sheets. All four small ones run from 3.3 V.

| Chip | Gyro noise (thousandths of °/s per √Hz) | Gyro offset with heat (°/s per °C) | Up to | Bus | Size (mm) | Sheet |
|---|---|---|---|---|---|---|
| MPU-6050 | 5 at 10 Hz | ±20 °/s over −40 to 85 °C | 16 g | I2C at 400 kHz only | 4 x 4 | [8] |
| BMI270 | 7 | ±0.015 | 16 g | SPI 10 MHz | 2.5 x 3 | [4] |
| BMI088 | 14 | ±0.015 | 24 g | SPI 10 MHz | 3 x 4.5 | [5] |
| ICM-42688-P | 2.8 | ±0.005 | 16 g | SPI 24 MHz | 2.5 x 3 | [6] |
| LSM6DSV16X | 2.8 | ±0.006 | 16 g | SPI 10 MHz | 2.5 x 3 | [7] |

- **Look at the heat before the noise.** Gravity corrects tilt, nothing corrects the heading. A chip that warms by 20 °C loses 18° of heading in a minute with 0.015, and 7° with 0.006 (computed). Calibrate when it is warm, motors off. If 16 g is not enough, TDK's
  ICM-45686 measures up to 32 g in the same size.
- **The three of 2.5 x 3 mm share their working pins** for supply, SPI and interrupts. A board can be laid out so that another one fits when the first is sold out. Compare pins 2, 3, 7, 10 and 11 in both sheets first.
- **The BMI270 needs a file of 8 KB at every start** [4]. It is in Bosch's driver, under BSD-3-Clause: keep the notice [14].

## What a drone's vibration does

Four small motors shake a sensor more than its own noise ever does. In two public logs of a 37 g drone the hover adds 0.5 to 1.3 °/s above 20 Hz, 6 to 40 times the chip's own noise (computed from the logs [11]). So range, filter and mounting come before the choice of the chip.

1. **Clipping.** At ±8 g the peaks are cut off, and the height goes wrong. Two projects on the same drone found that apart from each other and cured it with ±16 g [9][10]. The log shows only 2 g, because the chip clips before its filter.
   **Test:** in ten seconds of steady hover the mean of the vertical axis must be what it was on the floor. In the two logs it is 0.88 of it, and 0.89 to 0.93 (computed [11]).
2. **Aliasing.** A motor that turns some 560 times a second, read 400 times a second, looks like a slow movement at about 160 Hz (computed). No filter in the program takes that out again. Let the chip sample fast, use its own low-pass, and take every sample. On a Crazyflie
   the chip's 42 Hz filter cured a gyroscope that was good in the hand and bad in flight [12].
3. **Loose motors.** Fix them before you tune anything.

## Look-alike chips

- **"ICM-42688-P(TOKMAS)"** is listed at an eighth of the price of TDK's chip. Its data sheet is that of another one: 9 instead of 2.8 for the gyro noise, SPI at 10 instead of 24 MHz, other data rates [13]. **Order by the shop's part number, not by the name.**
- **An "MPU-6050" that answers 0x70 or 0x98** when asked for its name (WHO_AM_I) is another chip; the true one answers 0x68. Users report it from cheap boards [15].

## Traps

- **Old values that look fresh.** On a robot dog with an MPU-6050 the power of the robot was cut while its ESP32 stayed on USB: the last reading was kept for 7.8 s and marked valid, and then came zeros, valid too, until a restart [23]. Give each reading a time, and let the robot stop when it is old: [Mini Pupper 4](../../robots/mini-pupper.md) takes
  nothing older than 30 ms [22]. All zeros is no reading: gravity is always there.
- **A board that is not level makes a walking robot fall.** Mounted 6° off, the dog tipped over when it lifted a paw; after the level was calibrated it stayed up [23]. Calibrate on a level floor, not by eye.
- **I2C beside working servos.** A BNO055 on a Raspberry Pi 5 fell silent for a third of a second again and again while the dog walked, and never while it stood. The slower bus did not help. On a serial line it was cured on the bench; the walk had still to show it [24].

- **Yahboom's module and its dear brother:** the CMP10A in a metal case costs five times as much and gives 200 readings a second. We found no measurement that says it is better. For that money take a DM-IMU-L1 or a BNO085.
- **WT901C is three products.** The TTL version wants 5 V [3]; those for RS232 and RS485 take a battery's voltage. They look the same: read the label before you
  connect 12 V.
- **5 V on a bare chip kills it.** The boards here have a regulator, a chip on your own circuit board has none.
- **The Y200 speaks CANopen at 500 kbit/s** [17], most joint motors 1 Mbit/s. One bus has one speed, so give it a bus of its own. On Seeed's reComputer Mini and Robotics swap CAN_H and CAN_L, whose pins are the other way round there [17]. Its ROS package was tried by the maker on ROS 1 Noetic and ROS 2 Humble only, and it reaches 12 g, too little for hard landings [16][18].
- **It cannot tell where you are.** Adding up acceleration gives metres of error within seconds.
- **The DM-IMU-L1 heats itself** to a steady temperature, with up to 2.5 W at first [2]. Wait until that is over, and leave air round it.

## Alternatives

- [BNO085](ceva-bno085.md), with its warning about I2C on an ESP32.
- **The board may have one:** many [robot controllers](../microcontrollers/README.md) carry an IMU already.

## Sources

1. [Seeed Studio: Grove BMI088](https://www.seeedstudio.com/Grove-6-Axis-Accelerometer-Gyroscope-BMI088.html), accessed 2026-12-24
2. [AIFITLAB: Damiao DM-IMU-L1](https://aifitlab.com/products/damiao-dm-imu-l1-bmi088), accessed 2026-12-24
3. [WitMotion: WT901C-TTL data sheet](https://cdn.shopify.com/s/files/1/0673/6848/5000/files/WitMotion-WT901C-TTL-Datasheet.pdf?v=1783331314), accessed 2026-12-24
4. [Bosch Sensortec: BMI270 data sheet, DS000-08, 2026-03](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi270-ds000.pdf), accessed 2026-12-28
5. [Bosch Sensortec: BMI088 data sheet, 2024-01](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi088-ds001.pdf), accessed 2026-12-28
6. [TDK InvenSense: ICM-42688-P data sheet r1.2, 2020, at LCSC](https://datasheet.lcsc.com/datasheet/pdf/d5f9e170444ac167b391a8574fc574ca.pdf?productCode=C1850418), accessed 2026-12-28
7. [STMicroelectronics: LSM6DSV16X data sheet DS13510 r4, 2023, at LCSC](https://datasheet.lcsc.com/datasheet/pdf/7d66556bb254f99e058243c7371e051d.pdf?productCode=C5267406), accessed 2026-12-28
8. [TDK InvenSense: MPU-6000 and MPU-6050 data sheet r3.4, 2013, on its page at LCSC](https://www.lcsc.com/product-detail/C24112.html), accessed 2026-12-28
9. [tinyflight: settings of the StampFly board, with notes from its flights](https://github.com/hybridgroup/tinyflight/blob/34d20854c11f0a6f933d54c3404d0c26d5c4dade/boards/stampfly/stampfly.go), accessed 2026-12-28
10. [yuiseki: a StampFly with a camera, notes on flying](https://github.com/yuiseki/m5-stampfly-fpv-autonomy/blob/7bd02fc290d93fd557a224eb3cec774bed1e9279/docs/flying.md), accessed 2026-12-28
11. [StampFly Ecosystem: flight logs](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/tree/527d736ca04ba65fb7afea937fea37074400c05b/analysis/datasets/flightlog), accessed 2026-12-28
12. [TinySense: a lighter sensor set for a Crazyflie](https://arxiv.org/abs/2501.03416), accessed 2026-12-28
13. [LCSC: "ICM-42688-P(TOKMAS)", C54308212, with its data sheet](https://www.lcsc.com/product-detail/C54308212.html), accessed 2026-12-28
14. [Bosch Sensortec: BMI270 driver](https://github.com/boschsensortec/BMI270_SensorAPI), accessed 2026-12-28
15. [Arduino forum: an MPU-6050 that reports 0x98](https://forum.arduino.cc/t/mpu-6050-a-module-problems-who-am-i-reports-0x98-not-0x68-as-it-should-fake-mpu-6050/861956), accessed 2026-12-28
16. [HEXFELLOW: Y200 data sheet](https://files.seeedstudio.com/products/Hex/Y200_IMU_Specification.pdf), accessed 2026-12-29
17. [Seeed wiki: HEXFELLOW Y200](https://wiki.seeedstudio.com/hexfellow_y200/), accessed 2026-12-29
18. [HEXFELLOW: hex_imu, its ROS package](https://github.com/hexfellow/hex_imu), accessed 2026-12-29
19. [DFRobot wiki: 10 DOF IMU](https://wiki.dfrobot.com/sen0696) and [its library](https://github.com/DFRobot/DFRobot_Multi_DOF_IMU), accessed 2026-12-29
20. [DFRobot: test of its IMU boards, 2026-08-06](https://www.dfrobot.com/blog-21746.html), accessed 2026-12-29
21. [Yahboom: IMU sensor modules](https://www.yahboom.store/products/yahboom-imu-sensor-modules), with [lessons for ROS and nine boards](https://github.com/YahboomTechnology/IMU-Sensor), accessed 2026-12-29
22. [minipupper-4-mcu: the robot's firmware](https://github.com/mangdangroboticsclub/minipupper-4-mcu), accessed 2026-12-30
23. [SpotMicroESP32-Leika: public log of the tests on the robot](https://github.com/runeharlyk/SpotMicroESP32-Leika/blob/152a02b/docs/hardware-acceptance.md), accessed 2026-12-30
24. [mcdog: the silent IMU, its cause and the cure](https://github.com/chriremm/mcdog/blob/a37dd8f800d3c5079173367e433fce0bf9d49d58/docs/imu-issue.md), accessed 2026-12-30
