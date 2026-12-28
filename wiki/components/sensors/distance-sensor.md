---
type: part
name: Distance, line and cliff sensors
summary: "Small sensors that measure one distance by sound or light, for the places a lidar and a camera do not see: close to the bumper, under the edge of a table, at the top of the stairs. Which one stands sun, glass and rain, and which one must not touch a 3.3 V board."
tags: [safety, low-cost, beginner-friendly, arduino]
keywords: [distance-sensor, ultrasonic, sonar, time-of-flight, tof, infrared, hc-sr04, rcwl-1601, a02yyuw, mb7060, vl53l1x, vl53l4cd, vl53l3cx, vl53l4cx, vl53l7cx, vl53l8cx, drone, altitude, vl53l5cx, tf-luna, tfmini, gp2y0a21yk0f, gp2y0d810, qtr, line-follower, cliff-sensor, stairs, obstacle-avoidance]
kind: distance-sensor
alternatives: [touch-sensor, slamtec-rplidar, realsense-d400]
evidence: researched
last_verified: 2026-12-28
---

# Distance, line and cliff sensors

One sensor, one distance. They fill the blind places of the big sensors, and on a small robot they are often the only eyes. For a map take a
[lidar](../../guides/choose-a-lidar-and-a-depth-camera.md).

**None of these is a certified safety device.** They help a robot not to bump into things. Where a machine can hurt somebody, or a fall can, add a
mechanical stop and a certified sensor.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Range (m) | Range on dark (m) | Nearest (m) | View (°) | Pixels | Rate (Hz) | Logic (V) | Error (mm) | Sunlight (lux) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HC-SR04 (3942) | Adafruit | 4 | — | 0.02 | — | — | — | 5 | — | — | — | 5 | 8.7 | 45.5 × 20 × 15.5 | pulse | [$3.95](https://www.adafruit.com/product/3942), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/3942) | Its Echo pin gives 5 V: a 3.3 V board needs the two resistors from the bag. Best from 0.1 to 2.5 m. 15° wide |
| RCWL-1601 (4007) | Adafruit | 4.5 | — | 0.02 | — | — | — | 3-5 | — | — | — | 3-5.5 | 6 | — | pulse | [$3.95](https://www.adafruit.com/product/4007), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/4007) | The signals have the voltage of the supply, so feed it with 3.3 V. Best from 0.1 to 2.5 m. Works with programs for the HC-SR04, its size differs |
| A02YYUW (SEN0311) | DFRobot | 4.5 | — | 0.03 | — | — | 10 | — | — | — | — | 3.3-5 | — | — | UART | [$15.90](https://www.dfrobot.com/product-1935.html), 2026-12-24 | [2026-12-24](https://wiki.dfrobot.com/sen0311/) | IP67, 60° wide. 10 Hz is computed from its answer in 100 ms. To a flat thing |
| MB7060 | MaxBotix | 7.65 | — | 0.2 | — | — | 10 | — | — | — | — | 3-5.5 | — | — | analog, pulse, rs232 | [$99.95](https://maxbotix.com/products/mb7060), 2026-12-24 | [2026-12-24](https://maxbotix.com/products/mb7060) | Steps of 1 cm. Reports 20 cm for all that is nearer. The price is for the plain housing without extra coating |
| VL53L4CD board (5396) | Adafruit | 1.3 | — | 0.001 | — | — | up to 100 | — | — | — | — | 3-5 | 1.8 | 25.5 × 17.7 × 4.6 | I2C | [$14.95](https://www.adafruit.com/product/5396), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/5396) | 18° wide. The signal pins take 3 or 5 V |
| VL53L1X carrier (3415) | Pololu | 4 | — | 0.04 | — | — | up to 50 | — | — | — | — | 2.6-5.5 | 0.5 | 18 × 13 × 2 | I2C | [$22.95](https://www.pololu.com/product/3415), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/3415) | 4 m only in the dark; the short mode reaches about 1.3 m, stands the most light and gives the 50 Hz, the others 30. Same address for each at the start |
| VL53L7CX carrier (3418) | Pololu | 3.5 | — | 0.02 | 60 × 60 | 8 × 8 | up to 15 | — | — | — | — | 2.5-5.5 | — | — | I2C | [$24.95](https://www.pololu.com/product/3418), 2026-12-28 | [2026-12-28](https://www.pololu.com/file/0J1992/vl53l7cx.pdf) | With 8 x 8 zones a grey thing of 17 % is seen to 0.8 m in the dark and to 0.35 m in 5,000 lux; a white one to 2 m and 0.5 m (inner zones, typical) |
| Qwiic ToF Imager VL53L5CX | SparkFun | 4 | — | — | — | — | up to 60 | — | — | — | — | 3.3 | — | — | I2C | [$32.50](https://www.sparkfun.com/sparkfun-qwiic-tof-imager-vl53l5cx.html), 2026-12-24 | [2026-12-24](https://www.sparkfun.com/sparkfun-qwiic-tof-imager-vl53l5cx.html) | 63° from corner to corner. Only 3.3 V |
| TF-Luna | Benewake | 8 | 2.5 | 0.2 | — | — | up to 250 | 3.3 | 60 | 70,000 | 0.35 | 3.7-5.2 | up to 5 | 35 × 21.25 × 12.5 | UART, I2C | [$30.99](https://www.waveshare.com/product/modules/sensors/light-ranging/tf-luna-lidar-range-sensor.htm), 2026-12-24 | [2026-12-24](https://en.benewake.com/uploadfiles/2025/04/20250430174501874.pdf) | 2° wide. The error is up to 3 m, then 2 %. 100 Hz as delivered. Blind under 20 cm. The mass is the shop's |
| TFmini Plus | Benewake | 12 | — | 0.1 | — | — | up to 1000 | 3.3 | 50 | 70,000 | 0.55 | 4.5-5.5 | 11 | 35 × 18.5 × 21 | UART | [$88.95](https://www.sparkfun.com/tfmini-plus-micro-lidar-module.html), 2026-12-24 | [2026-12-24](https://www.sparkfun.com/tfmini-plus-micro-lidar-module.html), a seller's figures | 3.6° wide, IP65. The error is up to 6 m, then 1 %. Takes up to 0.5 A for a moment |
| GP2Y0A21YK0F | Sharp | 0.8 | — | 0.1 | — | — | 26 | — | — | — | — | 4.5-5.5 | 3.5 | 44.5 × 18.9 × 13.5 | analog | [$12.95](https://www.pololu.com/product/136), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/136), a seller's figures | Nearer than 10 cm it reads as if far away. 26 Hz is computed from 38 ms. Its signal goes up to about 3 V |
| GP2Y0A51SK0F, sold by Pololu (2450) | Sharp | 0.15 | — | 0.02 | — | — | 60 | — | — | — | — | — | 2.7 | 27 × 13.2 × 14.2 | analog | [$11.95](https://www.pololu.com/product/2450), 2026-12-28 | [2026-12-28](https://www.pololu.com/product/2450) | 60 Hz is computed from 16.5 ms. Hello Robot's Stretch 2 and 3 carry four of them |
| GP2Y0D810Z0F carrier (1134) | Pololu | 0.1 | — | 0.02 | — | — | 390 | — | — | — | — | 2.7-6.2 | 1.5 | 21.6 × 8.9 × 10.4 | digital | [$13.95](https://www.pololu.com/product/1134), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/1134) | Low means that something is there. 390 Hz is computed from 2.56 ms. Pololu rations it at the end of its life (2026-12-28) |
| QTR-MD-06A (4246) | Pololu | 0.04 | — | — | — | — | — | — | — | — | — | 2.9-5.5 | 2.3 | 45 × 20 × 2.5 | analog | [$8.01](https://www.pololu.com/product/4246), 2026-12-24 | [2026-12-24](https://www.pololu.com/product/4246) | Best 5 mm above the floor. The signals go up to the supply voltage, so feed it with 3.3 V on a 3.3 V board |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| A school robot on 5 V | HC-SR04 | cheapest, and every tutorial has it. [InMoov](../../robots/inmoov.md) has two |
| The same on an ESP32, Pico or Raspberry Pi | RCWL-1601 | the same program, and signals of 3.3 V |
| Glass doors, dark furniture | one that works with sound | light goes through glass or gets lost on black |
| Rain, dust, a wet floor | A02YYUW; MB7060 for more range | both IP67. [OpenAMRobot](../../robots/openamrobot.md) has four MB7060 |
| Beside the wheels, in a gripper | VL53L4CD | exact from the first millimetre |
| Straight ahead, up to 4 m | VL53L1X | tiny, and colour changes only its range |
| A coarse picture of what is in front | VL53L5CX | 64 distances from one chip |
| Far and in the sun | TF-Luna, 8 m; TFmini Plus, 12 m | made for 70,000 lux |
| **Stairs and table edges** | GP2Y0D810Z0F or VL53L4CD, looking down | an answer every 3 to 10 ms |
| **A line on the floor** | QTR-MD-06A | six points tell how far off the line you are |

## Stairs and edges

- **One at each corner, ahead of the wheel,** looking straight down. [Stretch](../../robots/hello-robot-stretch.md) and
  [Vector](../../robots/anki-vector.md) have four.
- **Work out the place:** way to stop = speed × (time of the sensor + time of the program) + braking way. At 0.5 m/s, with 50 ms and a braking way of
  5 cm, that is 7.5 cm (computed). The sensor must look at least so far ahead of the wheel.
- **Let the microcontroller stop the motors,** not ROS on the computer.
- **No answer means stop.** A pulled plug must look like an edge. The GP2Y0D810Z0F gives "low" only when it sees the floor [1]. Turn on the
  pull-up resistor at the controller's pin: without it a loose wire floats and can read as "floor". Then pull the plug and see that the wheels stop.
- **Test on your darkest floor** and in the sun: black carpet can look like a hole.

## Over a dark floor

"4 m" is a white wall in the dark. ST's typical figures with nearly all readings valid, in the dark, about 30 ms a reading (100 ms for the VL53L1X in its long mode) [9]:

| Chip | White | Dark grey, 17 % | Nearest |
|---|---|---|---|
| VL53L4CD | 1.2 m | **0.45 m** | 1 mm |
| VL53L1X, long mode | 3.6 m | 1.7 m | 4 cm |
| VL53L1X, short mode | 1.3 m | 1.3 m | 4 cm |
| VL53L3CX | 3.1 m | 1.7 m | 1 cm |
| VL53L4CX | 5 m | 2.1 m | 1 cm |
| VL53L7CX, 4 x 4 points | 3.5 m | 1.4 m | 2 cm |
| VL53L8CX, 4 x 4 points | 4 m | 4 m | — |

- **The L1X, L3CX, L4CD and L4CX fit the same pads,** says ST [9]: one footprint on your board, four choices.
- **Under a flying drone** a VL53L3CX gave 98 to 100 % valid readings up to 1.8 m and 22 % above 2 m, though it reached 3 m by hand on a white wall [10]. Its medium mode reported 12 cm for a wall at 2.5 m, and called that valid [10]. Doubt every jump.
- **Reading it takes time:** 5.8 ms at 400 kHz on I2C [10]. Keep it out of a fast loop.
- **As the only eye of a small drone:** a VL53L5CX that looks ahead, 2.5 g with its board, flew a Crazyflie through unknown rooms without a crash at 0.5 m/s, 20 flights of 20; at 1 m/s 80 % were free of a crash [11].

## Using it

- **Look at the signal, not only at the supply.** The HC-SR04 runs on 5 V and answers with 5 V. The two resistors in Adafruit's bag bring that down [2].
- **Two or more VL53 sensors** all start with the same address. Hold all but one off with their XSHUT pins and give each a new address
  at every start.
- **The TF-Luna speaks I2C or serial.** Pin 5 decides at power-on: to ground for I2C, open or 3.3 V for serial [3].
- **Sharp's sensors draw current in bursts.** Put a capacitor of 10 µF or more beside them [4].
- **Fire ultrasonic sensors one after the other,** or one hears the echo of the next.

## Traps

- **"4 m" is the best case.** The VL53L1X reaches that in the dark only; its short mode, best against other light, ends near 1.3 m [5].
- **The maximum can mean "nothing there".** MaxBotix's sensors report 765 when they see nothing [6]. Do not take that for a wall.
- **Sharp's analog eye lies up close.** Its voltage falls again nearer than 10 cm, so a hand at 4 cm looks far away. Set it back into the case by
  that much, or take a time-of-flight sensor [7].
- **A wide cone sees the floor.** The A02YYUW looks 60° wide [8]: mount it high, or tilt it up.
- **The TF-Luna is blind under 20 cm** [3]. Something that is already at the bumper is not seen.
- **5.5 V is too much for a TF-Luna.** Its limit is 5.2 V [3], and a weak 5 V converter can overshoot.

## Alternatives

- [An optical flow sensor](optical-flow.md) beside it: together they hold a small drone in its place.
- [Bumpers and touch](touch-sensor.md): the last line, when nothing was seen.
- [A 2D lidar](2d-lidar.md): all round, for the price of a few good single sensors.

## Sources

1. [Pololu: carrier with Sharp GP2Y0D810Z0F](https://www.pololu.com/product/1134), accessed 2026-12-24
2. [Adafruit: HC-SR04 with resistors](https://www.adafruit.com/product/3942), accessed 2026-12-24
3. [Waveshare: TF-Luna, pins and figures](https://www.waveshare.com/product/modules/sensors/light-ranging/tf-luna-lidar-range-sensor.htm), accessed 2026-12-24
4. [Pololu: Sharp GP2Y0A21YK0F](https://www.pololu.com/product/136), accessed 2026-12-24
5. [Pololu: VL53L1X carrier](https://www.pololu.com/product/3415), accessed 2026-12-24
6. [MaxBotix: XL-MaxSonar-WR data sheet](https://maxbotix.com/cdn/shop/files/XL-MaxSonar-WR_Datasheet.pdf), accessed 2026-12-24
7. [Adafruit: VL53L0X, compared with older infrared sensors](https://www.adafruit.com/product/3317), accessed 2026-12-24
8. [DFRobot wiki: A02YYUW](https://wiki.dfrobot.com/sen0311/), accessed 2026-12-24
9. [ST: data sheets VL53L4CD DS13812 r5](https://www.st.com/resource/en/datasheet/vl53l4cd.pdf), [VL53L1X DS12385 r8](https://www.st.com/resource/en/datasheet/vl53l1x.pdf), [VL53L3CX DS13204 r3](https://www.st.com/resource/en/datasheet/vl53l3cx.pdf), [VL53L4CX DS13805 r3](https://www.st.com/resource/en/datasheet/vl53l4cx.pdf), [VL53L7CX DS13865 r6](https://www.st.com/resource/en/datasheet/vl53l7cx.pdf), [VL53L8CX DS14161 r7](https://www.st.com/resource/en/datasheet/vl53l8cx.pdf), accessed 2026-12-28
10. [StampFly Ecosystem: the VL53L3CX measured in 196 flight logs](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/blob/527d736ca04ba65fb7afea937fea37074400c05b/docs/hardware/tof-vl53l3cx.md), accessed 2026-12-28
11. [ETH Zurich: obstacle avoidance with a VL53L5CX on a nano-drone](https://arxiv.org/abs/2208.12624), accessed 2026-12-28
