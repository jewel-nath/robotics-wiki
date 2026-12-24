---
type: part
name: GPS receivers
summary: "Receivers for robots outdoors, from 3 m of error to one centimetre: why a plain one cannot keep a robot on a path, what RTK needs besides the receiver, and which board to take first."
tags: [outdoor, sensor-fusion, slam]
keywords: [gps, gnss, rtk, ntrip, rtcm, base-station, zed-f9p, lg290p, lc29h, max-m10s, mtk3339, u-blox, quectel, centimetre, antenna, navsat]
kind: gps
alternatives: [livox-mid-360, slamtec-rplidar]
evidence: researched
last_verified: 2026-12-24
---

# GPS receivers

Satellites give a position on the earth, outdoors and with a free sky. Indoors a robot needs a map: [Choose a SLAM system](../../guides/choose-a-slam-system.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rate (Hz) | Logic (V) | Position error (m) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ultimate GPS (746) | Adafruit | up to 10 | 3.3 | 3 | 3-5.5 | 8.5 | 25.5 × 35 × 6.5 | UART | [$29.95](https://www.adafruit.com/product/746), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/746) | Only GPS satellites. Its inputs stand 5 V |
| MAX-M10S breakout | SparkFun | up to 10 | 3.3 | 1.5 | 3.3 | — | 44.2 × 30.5 | I2C, UART | [$45.95](https://www.sparkfun.com/sparkfun-gnss-receiver-breakout-max-m10s-qwiic.html), 2026-12-24 | [2026-12-24](https://www.sparkfun.com/sparkfun-gnss-receiver-breakout-max-m10s-qwiic.html) | The antenna is bought apart. The size is turned from inches |
| LC29H GPS HAT | Waveshare | 1-10 | 3.3 | 1 | 5 | — | 65 × 30.5 | UART, I2C | [$39.99](https://www.waveshare.com/lc29h-gps-hat.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/lc29h-gps-hat.htm) | The lowest price, for one of three versions. AA has no RTK, DA is the one for the robot with 1 cm and once a second, BS is the base station. Antenna in the box |
| Quadband RTK breakout LG290P | SparkFun | up to 20 | — | 0.7 | — | — | 43.2 × 43.2 | USB, UART | [$189.95](https://www.sparkfun.com/sparkfun-quadband-gnss-rtk-breakout-lg290p-qwiic.html), 2026-12-24 | [2026-12-24](https://www.sparkfun.com/sparkfun-quadband-gnss-rtk-breakout-lg290p-qwiic.html) | 0.8 cm with corrections. The antenna is bought apart |
| GPS-RTK-SMA breakout ZED-F9P | SparkFun | up to 20 | 3.3 | 2.5 | 3.3-5 | 6.8 | 43.5 × 43.2 | USB, UART, I2C, SPI | [$259.95](https://www.sparkfun.com/sparkfun-gps-rtk-sma-breakout-zed-f9p-qwiic.html), 2026-12-24 | [2026-12-24](https://www.sparkfun.com/sparkfun-gps-rtk-sma-breakout-zed-f9p-qwiic.html) | 1 cm with corrections. The antenna is bought apart |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Two classes

| What | Plain | RTK |
|---|---|---|
| Error | 1 to 3 m | about 1 cm [1] |
| Good for | which field, which street, the way home | mowing, rows of plants, a path one metre wide |
| Needs too | a small antenna | corrections all the time, and an antenna for several bands |
| Here | Ultimate GPS, MAX-M10S | LC29H, LG290P, ZED-F9P |

**RTK is a system, not a part.** A second receiver that stands still, or a service on the internet, sends corrections, and the robot must get them without a break:

- **Your own base:** the same board once more, a fixed antenna and a radio. SparkFun saw about 14 mm with its own base [2].
- **A service over the internet** (NTRIP): no second board, but a phone network in the field. With a station farther than 10 km away SparkFun
  often saw about 30 mm [2].

## Which one

| Job | Take | Why |
|---|---|---|
| Log where the robot was | Ultimate GPS | antenna on the board, a serial line, done |
| A battery that must last | MAX-M10S | four families of satellites for little power |
| First steps with RTK, slow robot | LC29H (DA) on a Raspberry Pi | the cheapest, but its exact position comes once a second [3] |
| A field robot | LG290P | up to 20 positions a second, four bands, cheaper than the ZED-F9P |
| Ready code and many examples | ZED-F9P | the one that most guides use |

[AutoRally](../../robots/autorally.md) races with RTK at 20 Hz.

## Using it

- **The antenna decides.** ArduSimple says of its ZED-F9P board that a standard antenna will not do; it takes one for several bands [4]. Put it on
  top, on a metal plate, away from the computer, cameras and USB 3 cables.
- **A single receiver does not know where the robot looks,** only where it moves. Join it with wheels and an [IMU](imu.md) in
  [robot_localization](../../software/perception/robot-localization.md), or use two antennas.
- **Read the quality with the position.** "Fixed" is centimetres, "float" is decimetres. Slow down when it changes.
- **Write down the antenna's place** on the robot. It is that point which the receiver reports.

## Traps

- **Trees, walls and greenhouses** turn centimetres into metres, sometimes without a warning. Keep a lidar or a camera for what is near.
- **It is no fence and no brake.** A position that jumps must not send the robot onto a road: add limits that do not hang on satellites.
- **The price of the board is a part of the price.** Count the antenna, the corrections and the radio.
- **Not to every country.** Waveshare may not ship the LC29H to Iran and Russia, because its maker forbids it [3].

## Alternatives

- **A 3D lidar with a map:** works under trees too. [Livox Mid-360](livox-mid-360.md).
- **Markers and cameras** for the last metre to a charger.

## Sources

1. [SparkFun: GPS-RTK-SMA breakout ZED-F9P](https://www.sparkfun.com/sparkfun-gps-rtk-sma-breakout-zed-f9p-qwiic.html), accessed 2026-12-24
2. [SparkFun Learn: What is GPS RTK?](https://learn.sparkfun.com/tutorials/what-is-gps-rtk/all), accessed 2026-12-24
3. [Waveshare: LC29H GPS HAT, its versions compared](https://www.waveshare.com/lc29h-gps-hat.htm), accessed 2026-12-24
4. [ArduSimple: simpleRTK2B Budget](https://www.ardusimple.com/product/simplertk2b/), accessed 2026-12-24
