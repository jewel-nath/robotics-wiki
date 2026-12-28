---
type: part
name: Optical flow sensors
summary: "A tiny camera that looks at the floor and reports how fast it moves past: how a small drone stays in one place without GPS, how good that is when somebody measures it from outside, which floors and light it needs, and which chip is for wheels instead."
tags: [flight-control, sensor-fusion, low-cost]
keywords: [optical-flow, flow-sensor, pmw3901, paa3905, paa5100je, pixart, flow-deck, mtf-01, mtf-02, matek, 3901-l0x, position-hold, hover, squal, indoor, drone, odometry]
kind: optical-flow
alternatives: [distance-sensor, imu]
evidence: researched
last_verified: 2026-12-28
---

# Optical flow sensors

A flow chip is a tiny camera with a small processor. It tells by how much the picture under it moved since it was last asked. **Times the height that gives speed,** so it needs a [distance sensor](distance-sensor.md) beside it. Added up, speed gives place,
and every small error stays: an error of 1 cm/s is 60 cm after a minute (computed).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Range (m) | Nearest (m) | View (°) | Rate (Hz) | Logic (V) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PMW3901MB-TXQT | PixArt Imaging | — | 0.08 | 42 | — | — | — | 1.8-2.1 | — | — | SPI | [$6.12](https://www.lcsc.com/product-detail/C43496881.html), 2026-12-28 | [2026-12-28](https://datasheet.lcsc.com/datasheet/pdf/40d07b36380aa25561832feed9ecfc9c.pdf?productCode=C43496881) | The bare chip, 440 in stock. Its lens has an order number of its own, LN03-ZSZ. Needs 110 lux of light |
| Flow deck v2 | Bitcraze | 4 | — | — | — | — | — | — | 1.6 | 21 × 28 × 4 | SPI, I2C | [$55](https://store.bitcraze.io/products/flow-deck-v2), 2026-12-28 | [2026-12-28](https://www.bitcraze.io/documentation/hardware/flow_deck_2/flow_deck_2-datasheet.pdf) | The range is that of its distance sensor. Out of stock until 2027-01-17, says the shop |
| MTF-02 | MicoAir | 2.5 | 0.08 | — | 50 | 3.3 | 0.2 | 5 | 4.5 | 25 × 10 × 4.5 | UART | — | [2026-12-28](https://micoair.com/optical_range_sensor_mtf-02/) | Speaks MSP and MAVLink. Flow works from 8 cm, distance from 2 cm. Needs more than 60 lux, says its maker |
| PAA5100JE near optical flow breakout (PIM573) | Pimoroni | 0.035 | 0.015 | 42 | — | — | — | 3.3-5 | — | 24 × 24.5 × 5 | SPI | — | [2026-12-28](https://shop.pimoroni.com/products/paa5100je-optical-tracking-spi-breakout) | Only on pre-order on 2026-12-28. Too short-sighted for a drone |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures here.

## Which one

| Property | PMW3901MB | PAA3905E1 | PAA5100JE |
|---|---|---|---|
| Made for | drones | drones, the successor to try | **robots on wheels** |
| Distance | from 8 cm up | from 8 cm up | 15 to 35 mm |
| Light on the floor | 110 lux | 60, 30 or 5 lux, by its mode | brings its own |
| Fastest | 7.4 rad/s times the height | 7.2 | — |
| Supply | 1.8 to 2.1 V, signals up to 3.6 V | the same | the same |
| Source | data sheet v1.00 [1] | a driver's page [2] | data sheet v1.00 of the chip [3] |

- **A module with a serial line,** such as MicoAir's MTF-02, sends finished numbers. That is the quickest start on a table. It wants 5 V, which a drone on one cell does not have, and gives 50 values a second [4].
- **Matek's 3901-L0X** is marked as end of life by its maker [5].

## How good it is

| Test | Error | Measured |
|---|---|---|
| Hover, flow and distance sensor | about 10 cm to each side | from outside, by a user of a Crazyflie Brushless [6] |
| Flying about at 0.2 m/s; at 0.8 m/s | 0.20 m; 0.35 m (rms) | from outside, ETH Zurich [7] |
| Five minutes of flying a course | 42 % within 1 m, 95 % within 2 m | simulated 1,024 times with an error model from 16 measured flights [8] |

Something that knows the room, such as a camera on a shelf, takes the drift away: [choose a way to know the place indoors](../../guides/choose-an-indoor-positioning-system.md).

## Using it

- **Calibrate the scale with a tape measure.** Carry the robot 2 m along it at flying height, ten times. One drone believed 0.5 m and had flown up to 0.84 m [9]; a Crazyflie's estimate was 11 % too large [10].
- **Never judge a hold by the robot's own log.** The log compares the robot with its own belief. Film it from a shelf.
- **Take turning out.** When the drone tilts, the floor moves in the picture too. Subtract the gyroscope's turning.
- **Low and fast is too much.** At 8 cm the PMW3901 follows 0.6 m/s, at 0.5 m 3.7 m/s (computed from 7.4 rad/s). Take off straight up, and switch the hold on from about 30 cm.
- **A free view:** 42° for the PMW3901. At 0.5 m it sees a square of 38 cm (computed).
- **Give it its own SPI bus.** It speaks at 2 MHz at most [1] and would hold up a fast motion sensor.
- **Show its quality number** (SQUAL) to the pilot. It says how much pattern the chip finds, and explains at once why the drone wanders.

## Floors

| Floor | What happens |
|---|---|
| Wood, carpet with a pattern, printed mat | best. Bitcraze: "natural texture like wood flooring is probably the best" [11] |
| Glossy white tiles, room lamp | an ESP32-S3 drone held on for 17 s and wandered by about its own width (estimated from a film [12]) |
| A patterned cloth laid over shiny tiles | within about 6 to 12 cm for 10 s (estimated from a film [13]) |
| One plain colour, black, or a mirror | expect it to fail |

The cure is cheap: a printed mat or a patterned bedsheet. A university laid printed AprilTags on its mats to give the sensor something to see [14].

## Traps

- **Some 75 registers must be written that the maker does not explain.** The data sheet prints the list as something to write "in sequence" [1]. Drivers that have it: Bitcraze's (its firmware is under the GPL) and the StampFly Ecosystem's (MIT) [15].
- **The PMW3901's lens is a part of its own,** LN03-ZSZ [1]. Ask before you order bare chips whether it comes with them.
- **2.1 V is the limit of its supply** [1]. It needs a regulator of its own; only the signals take 3.3 V.
- **It is blind on the ground.** The last 8 cm of each landing go without it.
- **Its own shadow** and the reflection of a lamp move with the drone.
- **The PAA5100JE is not for drones,** though the picture and the pins look the same.

## Alternatives

- **On wheels** an [encoder](encoder.md) is cheaper and does not mind the floor. A flow sensor helps where wheels slip.
- **Outdoors** a [GPS receiver](gps.md) knows the place, to a few metres.

## Sources

1. [PixArt: PMW3901MB, data sheet v1.00, extract at LCSC](https://datasheet.lcsc.com/datasheet/pdf/40d07b36380aa25561832feed9ecfc9c.pdf?productCode=C43496881), accessed 2026-12-28
2. [Kris Winer: PAA3905, driver and figures](https://github.com/kriswiner/PAA3905), accessed 2026-12-28
3. [Pimoroni: PAA5100JE breakout, with the chip's data sheet](https://shop.pimoroni.com/products/paa5100je-optical-tracking-spi-breakout), accessed 2026-12-28
4. [MicoAir: MTF-02](https://micoair.com/optical_range_sensor_mtf-02/), accessed 2026-12-28
5. [Matek: 3901-L0X](https://www.mateksys.com/?portfolio=3901-l0x), accessed 2026-12-28
6. [Bitcraze discussion 2118: hover against motion capture](https://github.com/orgs/bitcraze/discussions/2118), accessed 2026-12-28
7. [ETH Zurich: mapping with a swarm of nano-drones](https://arxiv.org/abs/2309.03678), accessed 2026-12-28
8. [High-speed racing with a nano-drone, error model of the state estimate](https://arxiv.org/abs/2312.08991), accessed 2026-12-28
9. [yuiseki: a StampFly with a camera, notes on flying](https://github.com/yuiseki/m5-stampfly-fpv-autonomy/blob/7bd02fc290d93fd557a224eb3cec774bed1e9279/docs/flying.md), accessed 2026-12-28
10. [NanoSLAM: mapping on board of a nano-drone](https://arxiv.org/abs/2309.12008), accessed 2026-12-28
11. [Bitcraze: positioning with the Flow deck](https://www.bitcraze.io/2023/11/go-with-the-flow-relative-positioning-with-the-flow-deck/), accessed 2026-12-28
12. [TechMon: an ESP32-S3 drone holds its place, film](https://www.youtube.com/watch?v=XpPwWH6_Ggg), accessed 2026-12-28
13. [CircuitDigest: LiteWing with its positioning module, film](https://www.youtube.com/watch?v=SAOXv9A0n1o), accessed 2026-12-28
14. [University of Toronto: UTIL, data set of UWB and flow](https://arxiv.org/abs/2203.14471), accessed 2026-12-28
15. [StampFly Ecosystem: notice on the flow sensor's driver](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/blob/527d736ca04ba65fb7afea937fea37074400c05b/firmware/vehicle/NOTICE.md), accessed 2026-12-28
