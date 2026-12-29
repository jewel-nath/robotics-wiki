---
type: part
name: Barometers for height
summary: "A pressure chip tells height to a few centimetres on the bench and to half a metre under spinning propellers: what each chip's noise means in height, what was measured in flight, and when a small drone should trust a distance sensor instead."
tags: [flight-control, sensor-fusion]
keywords: [barometer, pressure-sensor, altitude, height, altimeter, bmp581, bmp390, bmp388, bmp280, dps368, spl07-003, spl06-001, lps22hh, altitude-hold, drone, sen0667, dfrobot]
kind: climate-sensor
alternatives: [distance-sensor, climate-sensor]
evidence: researched
last_verified: 2026-12-28
---

# Barometers for height

Air gets thinner with height: near the ground 1 Pa less means 8.5 cm higher (computed). A pressure chip of 2 x 2 mm feels that. For temperature, humidity and gas see [air and climate sensors](climate-sensor.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| BMP581 | Bosch Sensortec | 1.71-3.6 | 2 × 2 | I2C, SPI | [$2.23](https://www.lcsc.com/product-detail/C5362283.html), 2026-12-28 | [2026-12-28](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp581-ds004.pdf) | A bare chip. In flight the propellers disturb it far more than its own noise |
| BMP581 board (SEN0667) | DFRobot | 3.3 | 19 × 16 × 2.49 | I2C, SPI | [$5.90](https://www.dfrobot.com/product-3072.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0667) | Address 0x47 or 0x46. A row of pins, no plug. With a Gravity plug it is the SEN0665. A sister with the BMP585 costs more |
<!-- models:end -->

## What the chips can do on the bench

| Chip | Noise, typical | As height (computed) | Data sheet |
|---|---|---|---|
| BMP581 | 0.21 Pa at 87 readings a second, 0.11 at 24 | 1.8 cm; 0.9 cm | DS004-13, 2025-04 [1] |
| DPS368 | 0.2 Pa, a reading takes 105 ms | 1.7 cm | v1.1, 2019 [2] |
| SPL07-003 | 0.3 Pa, at most 0.6 | 2.6 cm | Goertek 1.0 [8] |
| BMP390 | 0.9 Pa without its filter | 8 cm | DS002-07, 2021-03 [3] |
| BMP280 | 1.3 Pa | 11 cm | DS001-26, 2021-10 [4] |

**A board to try it with:** DFRobot sells the BMP581 on a board of 19 x 16 mm, the SEN0667 above. The other lines are bare chips.

## In flight none of that counts

| Test | Error of the height |
|---|---|
| StampFly, 37 g, BMP280, 17 flights | the propellers alone shift the reading by 0.2 to 0.9 m in a hover. With an offset learned from a distance sensor 0.2 to 0.25 m (rms) are left [5] |
| A Crazyflie, pressure sensor | 0.136 m (rms), after the first 1.8 s from lift-off were thrown away [6] |
| The same with a VL53L1X distance sensor | **0.021 m** [6] |

- **Over a floor take a [distance sensor](distance-sensor.md).** It was six times better in the same test.
- **A barometer is for heights above 2 to 4 m,** where the small distance sensors end, for several floors of a house, and as a second opinion when the other one jumps.

## Using it

- **Set it to zero at each start,** with the motors still. Weather moves the pressure within hours.
- **Learn the offset of the propellers** while the distance sensor still sees the floor.
- **Cover it with a bit of open foam** and keep it out of the propellers' wind. A ray of sun on the chip moves the value too.
- **Do not steer by it alone.** On one small drone it moved by a metre in 1.4 s while the sun blinded the distance sensor [7].

## Traps

- **A fan, a door or a window** changes the pressure of a room.
- **Old chips run out:** on 2026-12-28 LCSC marked the BMP280, the BMP390 and the SPL06-001 as no longer sold there. That is the shop's word, not the makers'.
- **Look-alike names.** The seller Tokmas has a "BMP388" and a "DPS368" of its own, as it has [motion sensors](imu.md#look-alike-chips).

## Sources

1. [Bosch Sensortec: BMP581 data sheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp581-ds004.pdf), accessed 2026-12-28
2. [Infineon: DPS368 data sheet, on its page at LCSC](https://www.lcsc.com/product-detail/C3232508.html), accessed 2026-12-28
3. [Bosch Sensortec: BMP390 data sheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp390-ds002.pdf), accessed 2026-12-28
4. [Bosch Sensortec: BMP280 data sheet](https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmp280-ds001.pdf), accessed 2026-12-28
5. [StampFly Ecosystem: detailed design, barometer](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/blob/527d736ca04ba65fb7afea937fea37074400c05b/firmware/vehicle/docs/detailed_design.md), accessed 2026-12-28
6. [TinySense: a lighter sensor set for a Crazyflie, tables of errors](https://arxiv.org/abs/2501.03416), accessed 2026-12-28
7. [tinyflight: parameters, with notes from its flights](https://github.com/hybridgroup/tinyflight/blob/34d20854c11f0a6f933d54c3404d0c26d5c4dade/pkg/params/params.go), accessed 2026-12-28
8. [Goertek: SPL07-003 data sheet, on its page at LCSC](https://www.lcsc.com/product-detail/C3253727.html), accessed 2026-12-28
