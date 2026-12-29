---
type: part
name: SLAMTEC RPLIDAR
summary: Spinning 2D lidars from the cheap C1 (12 m, 5,000 points a second) to the S3 (40 m, 32,000), each giving a robot one flat slice of the room; the sensor that most small ROS 2 robots map and navigate with.
tags: [slam, nav2, ros2, lidar]
keywords: [slamtec, rplidar, rplidar-c1, rplidar-a1, rplidar-a2, rplidar-s2, rplidar-s3, 2d-lidar, tof, triangulation, laserscan]
kind: 2d-lidar
alternatives: [ldrobot-ld19, livox-mid-360]
evidence: researched
last_verified: 2026-12-23
---

# SLAMTEC RPLIDAR

A laser on a turntable measures the distance all round, ten times a second, in one flat plane. That is enough to map a flat, find the
robot in it and avoid walls and legs of furniture. It sees nothing above or below its plane.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Range on dark (m) | Points a second | Rate (Hz) | Angle step (°) | Sunlight (lux) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RPLIDAR C1 | 12 | 6 | 5,000 | 10 | 0.72 | 40,000 | 1.15 | 5 | 110 | 55.6 × 55.6 × 41.3 | UART, USB | [$69](https://www.seeedstudio.com/RPLiDAR-C1M1-R2-Portable-ToF-Laser-Scanner-Kit-12M-Range-p-5840.html), 2026-12-29 | [2026-12-23](https://www.slamtec.com/en/c1/spec) | The price is that of the warehouses in China and Germany; from the one in the USA it costs a little more. With USB board and cable. DFRobot asks the same and had none on 2026-12-29 |
| RPLIDAR A1M8 | 12 | — | 8,000 | 5.5 | 1 | — | — | — | 170 | — | UART, USB | [$99](https://www.dfrobot.com/product-1125.html), 2026-12-23 | [2026-12-23](https://www.slamtec.com/en/lidar/a1spec) | The angle step is up to the figure shown |
| RPLIDAR A2M12 | 12 | — | 16,000 | — | 0.225 | — | — | — | 190 | — | UART, USB | [$229](https://www.dfrobot.com/product-1461.html), 2026-12-23 | [2026-12-23](https://www.slamtec.com/en/lidar/a2spec) | — |
| RPLIDAR S2 | 30 | 10 | 32,000 | — | 0.1125 | 80,000 | — | — | — | — | UART, USB | [$399](https://www.dfrobot.com/product-2616.html), 2026-12-23 | [2026-12-23](https://www.slamtec.com/en/s2) | — |
| RPLIDAR S2L | 18 | 8 | — | — | — | — | — | — | — | — | UART, USB | [$299](https://www.dfrobot.com/product-2617.html), 2026-12-24 | [2026-12-23](https://www.slamtec.com/en/s2) | — |
| RPLIDAR S3 | 40 | 15 | 32,000 | — | — | — | — | — | — | — | UART, USB | [$549](https://www.dfrobot.com/product-2732.html), 2026-12-23 | [2026-12-23](https://www.slamtec.com/en/s3) | — |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| RPLIDAR C1 | [STEP](https://www.slamtec.com/en/support/lidar), of the development kit, with its USB board |
| RPLIDAR A1M8 | [IGES](https://files.waveshare.com/wiki/RPLIDAR-C1/RPLIDAR_A1M8_%28iges%29.zip), by Waveshare, surfaces, not a solid |
| RPLIDAR S3 | [STEP](https://www.slamtec.com/en/support/rplidar-s3) |
<!-- models:end -->

## Specs

| Model | How it measures | Good to know |
|---|---|---|
| **C1** | time of flight [1] | the cheapest here |
| A1M8, the old one | triangulation [2] | up to 1° between two points at 5.5 turns a second [2] |
| A2M12 | triangulation [3] | a finer scan than the C1 |
| **S2**, S2L | time of flight [4] | IP65 [4]; the S2L has the shorter range |
| S3 | time of flight [5] | the longest range |

"Range" is on a white thing, "range on dark" on a black one. Sunlight is not given for the A1 and A2.

The C1 is enough for a flat. An S2 costs five times as much: take it for halls, long corridors and sunny rooms.

## Using it

- **Plug:** a serial line at 460,800 baud on the C1 [1], normally through the USB adapter in the box. It takes 230 mA at 5 V [6]; the big
  ones pull much more while they start.
- **ROS 2:** SLAMTEC's `sllidar_ros2` has a launch file for every model [7]. It publishes `/scan` for
  [SLAM Toolbox](../../software/perception/slam-toolbox.md) and [Nav2](../../software/navigation/nav2.md).
- **Height:** put it where its plane meets chair legs, table legs and walls, usually 10 to 30 cm above the floor, with a free view all
  round. Mask the angles that see the robot itself.

## Traps

- **Tables, glass, black sofas.** A flat plane misses a table top; glass and mirrors return nothing or the wrong place; a black surface
  halves the range. Add a depth camera in front, and see
  [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).
- **0.72° is coarse far away.** At 10 m two points of a C1 lie 13 cm apart (computed), so a chair leg can fall between them.
- **It must stand level.** One degree of tilt moves the plane by 17 cm at 10 m (computed).
- **The A1 looks cheap in old lists.** The C1 costs less today, is smaller and works in more light.

## Alternatives

- [LDROBOT LD19](ldrobot-ld19.md): 47 g, for the smallest robots.
- [2D lidars of other makers](2d-lidar.md): YDLIDAR, Hokuyo, SICK and those of known robot kits.
- [Livox Mid-360](livox-mid-360.md): a 3D lidar, ten times the price, that sees table tops too.

## Sources

1. [SLAMTEC: RPLIDAR C1 specification](https://www.slamtec.com/en/c1/spec), accessed 2026-12-23
2. [SLAMTEC: RPLIDAR A1 specification](https://www.slamtec.com/en/lidar/a1spec), accessed 2026-12-23
3. [SLAMTEC: RPLIDAR A2 specification](https://www.slamtec.com/en/lidar/a2spec), accessed 2026-12-23
4. [SLAMTEC: RPLIDAR S2](https://www.slamtec.com/en/s2), accessed 2026-12-23
5. [SLAMTEC: RPLIDAR S3](https://www.slamtec.com/en/s3), accessed 2026-12-23
6. [Waveshare: RPLIDAR C1](https://www.waveshare.com/rplidar-c1.htm), accessed 2026-12-23
7. [sllidar_ros2 README](https://github.com/Slamtec/sllidar_ros2), accessed 2026-12-23
