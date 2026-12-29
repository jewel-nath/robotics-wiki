---
type: part
name: LDROBOT LD19
summary: A 47 g spinning 2D lidar with 12 m of range that sends its points down one 3.3 V serial wire; small and light enough for a table-top robot, with the STL-27L (25 m, 21,600 points a second) as the same idea for more money.
tags: [micro-ros, lidar]
keywords: [ldrobot, ld19, ld06, ld14p, stl-19p, stl-27l, stl-06p, d500, 2d-lidar, tof, laserscan, small-robot]
kind: 2d-lidar
alternatives: [slamtec-rplidar, livox-mid-360]
evidence: researched
last_verified: 2026-12-23
---

# LDROBOT LD19

The lidar of small teaching robots: [Makerspet](../../robots/makerspet.md) and [ROSMO](../../robots/rosmo.md) carry this family. It weighs
less than half of an RPLIDAR C1, and a microcontroller can read it directly.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | Points a second | Rate (Hz) | Angle step (°) | Error (mm) | Sunlight (lux) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LD19 | 12 | 0.02 | 4,500 | 5-13 | — | 45 | 30,000 | 0.9 | 5 | 47 | 54.0 × 46.3 × 34.8 | UART | [$95.99](https://www.waveshare.com/dtof-lidar-ld19.htm), 2026-12-23 | [2026-12-23](https://www.waveshare.com/dtof-lidar-ld19.htm), a seller's figures | 10 turns a second are usual; the error is an average. This shop says that it is discontinued, read on 2026-12-24 |
| STL-27L | 25 | 0.03 | 21,600 | 10 | 0.167 | 15-30 | 60,000 | 1.45 | — | 46 | 54.0 × 46.3 × 34.8 | UART | [$167.99](https://www.waveshare.com/dtof-lidar-stl27l.htm), 2026-12-23 | [2026-12-23](https://www.waveshare.com/dtof-lidar-stl27l.htm), a seller's figures | — |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| LD19 | [STEP](https://files.waveshare.com/upload/d/d2/DTOF-LIDAR-LD19-STEP.zip), by Waveshare, a small, simple shape |
<!-- models:end -->

## Specs

| Figure | LD19 | STL-27L |
|---|---|---|
| Range | the shop names no target [1] | on a bright target [2] |
| Angle step at 10 turns a second | 0.8° (computed) | in the table above |
| Error | on average [1] | by distance [2] |
| Serial line | 230,400 baud [1] | 921,600 baud [2] |

## Using it

- **Four wires:** 5 V at 180 mA [1], ground, data out at 3.3 V, and a speed input. Leave the speed wire open or give it nothing, and the lidar holds its
  own speed; a pulse signal sets another one [3].
- **To a PC:** a USB-to-serial adapter and LDROBOT's `ldlidar_stl_ros2`, which covers the LD06, LD19 and STL-27L [4].
- **To an ESP32:** one serial input. Send the points on with [micro-ROS](../../software/firmware/micro-ros.md), as ROSMO and Makerspet do.

## Traps

- **The LD19 is going away.** Waveshare calls it discontinued and points to its D500 kit instead [1]. Check that a shop still has it before you
  design a robot round it. The STL-27L has the same case.
- **Names confuse.** LD06, LD19, STL-19P, D300 and D500 are close relatives in different cases and kits. Compare the size and the baud rate
  before you replace one.
- **The points come clockwise,** while ROS counts angles the other way. A mirrored map means that a driver setting is wrong.
- **30,000 lux is a window, not a garden.** In direct sun it loses points.
- **It is not cheaper than an RPLIDAR C1** in the shop where both were read on the same day. Buy it for its size.

## Alternatives

- [SLAMTEC RPLIDAR C1](slamtec-rplidar.md): cheaper, heavier, stands more sunlight.
- [2D lidars of other makers](2d-lidar.md): the YDLIDAR T-mini Plus is as small.
- [Livox Mid-360](livox-mid-360.md): 3D.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Waveshare: DTOF lidar LD19](https://www.waveshare.com/dtof-lidar-ld19.htm), accessed 2026-12-24
2. [Waveshare: DTOF lidar STL27L](https://www.waveshare.com/dtof-lidar-stl27l.htm), accessed 2026-12-24
3. [Waveshare wiki: DTOF lidar LD19](https://www.waveshare.com/wiki/DTOF_LIDAR_LD19), accessed 2026-12-23
4. [ldlidar_stl_ros2 README](https://github.com/ldrobotSensorTeam/ldlidar_stl_ros2), accessed 2026-12-23
