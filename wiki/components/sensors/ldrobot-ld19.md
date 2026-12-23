---
type: part
name: LDROBOT LD19
summary: A 47 g spinning 2D lidar with 12 m of range that sends its points down one 3.3 V serial wire; small and light enough for a table-top robot, with the STL-27L (25 m, 21,600 points a second) as the same idea for more money.
tags: [ldrobot, ld19, ld06, ld14p, stl-19p, stl-27l, stl-06p, d500, 2d-lidar, tof, laserscan, micro-ros, small-robot]
category: sensor
subcategory: 2d-lidar
maker: LDROBOT
model: LD19
specs: {range_m: 12, points_per_s: 4500, scan_hz: "5-13, 10 typical", supply_v: 5, current_ma: 180, mass_g: 47, size_mm: "54.0 x 46.3 x 34.8", sunlight_lux: 30000, baud: 230400}
interfaces: [uart]
cost: {usd: 95.99, qty: 1, as_of: 2026-12-23, source: "https://www.waveshare.com/dtof-lidar-ld19.htm"}
where_to_buy:
  - {seller: Waveshare, url: "https://www.waveshare.com/dtof-lidar-ld19.htm", as_of: 2026-12-23}
datasheet: "https://www.waveshare.com/wiki/DTOF_LIDAR_LD19"
alternatives: [slamtec-rplidar, livox-mid-360]
evidence: researched
last_verified: 2026-12-23
---

# LDROBOT LD19

The lidar of small teaching robots: [Makerspet](../../robots/makerspet.md) and [ROSMO](../../robots/rosmo.md) carry this family. It weighs
less than half of an RPLIDAR C1, and a microcontroller can read it directly.

## Specs

| Figure | LD19 | STL-27L |
|---|---|---|
| Range | 0.02 to 12 m [1] | 0.03 to 25 m on a bright target [2] |
| Points a second | 4,500 [1] | 21,600 [2] |
| Angle step at 10 turns a second | 0.8° (computed) | 0.167° [2] |
| Error | 45 mm on average [1] | 15 to 30 mm [2] |
| Sunlight | 30,000 lux [1] | 60,000 lux [2] |
| Mass, power | 47 g, 0.9 W [1] | 46 g, 1.45 W [2] |
| Serial line | 230,400 baud [1] | 921,600 baud [2] |
| Price | $95.99 [1] | $167.99 [2] |

## Using it

- **Four wires:** 5 V, ground, data out at 3.3 V, and a speed input. Leave the speed wire open or give it nothing, and the lidar holds its
  own speed; a pulse signal sets another one [3].
- **To a PC:** a USB-to-serial adapter and LDROBOT's `ldlidar_stl_ros2`, which covers the LD06, LD19 and STL-27L [4].
- **To an ESP32:** one serial input. Send the points on with [micro-ROS](../../software/firmware/micro-ros.md), as ROSMO and Makerspet do.

## Traps

- **Names confuse.** LD06, LD19, STL-19P, D300 and D500 are close relatives in different cases and kits. Compare the size and the baud rate
  before you replace one.
- **The points come clockwise,** while ROS counts angles the other way. A mirrored map means that a driver setting is wrong.
- **30,000 lux is a window, not a garden.** In direct sun it loses points.
- **It is not cheaper than an RPLIDAR C1** in the shop where both were read on the same day ($95.99 against $79.99). Buy it for its size.

## Alternatives

- [SLAMTEC RPLIDAR C1](slamtec-rplidar.md): cheaper, heavier, stands more sunlight.
- [Livox Mid-360](livox-mid-360.md): 3D.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Waveshare: DTOF lidar LD19](https://www.waveshare.com/dtof-lidar-ld19.htm), accessed 2026-12-23
2. [Waveshare: DTOF lidar STL27L](https://www.waveshare.com/dtof-lidar-stl27l.htm), accessed 2026-12-23
3. [Waveshare wiki: DTOF lidar LD19](https://www.waveshare.com/wiki/DTOF_LIDAR_LD19), accessed 2026-12-23
4. [ldlidar_stl_ros2 README](https://github.com/ldrobotSensorTeam/ldlidar_stl_ros2), accessed 2026-12-23
