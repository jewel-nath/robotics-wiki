---
type: part
name: SLAMTEC RPLIDAR
summary: Spinning 2D lidars from the $80 C1 (12 m, 5,000 points a second) to the S3 (40 m, 32,000), each giving a robot one flat slice of the room; the sensor that most small ROS 2 robots map and navigate with.
tags: [slamtec, rplidar, rplidar-c1, rplidar-a1, rplidar-a2, rplidar-s2, rplidar-s3, 2d-lidar, tof, triangulation, laserscan, slam, nav2]
category: sensor
subcategory: 2d-lidar
maker: SLAMTEC
model: RPLIDAR C1, A1, A2, S2, S3
specs: {range_m: "12 (C1) to 40 (S3)", range_black_m: "6 (C1) to 15 (S3)", points_per_s: "5000 to 32000", scan_hz: 10, angle_step_deg: "0.72 to 0.1125", supply_v: 5, power_w: 1.15, mass_g: "110 to 190"}
interfaces: [uart, usb]
cost: {usd: 79.99, qty: 1, as_of: 2026-12-23, source: "https://www.waveshare.com/rplidar-c1.htm"}
where_to_buy:
  - {seller: Waveshare, url: "https://www.waveshare.com/rplidar-c1.htm", as_of: 2026-12-23}
datasheet: "https://www.slamtec.com/en/c1/spec"
alternatives: [ldrobot-ld19, livox-mid-360]
evidence: researched
last_verified: 2026-12-23
---

# SLAMTEC RPLIDAR

A laser on a turntable measures the distance all round, ten times a second, in one flat plane. That is enough to map a flat, find the
robot in it and avoid walls and legs of furniture. It sees nothing above or below its plane.

## Specs

| Model | How it measures | Range, white / black | Points a second | Angle step | Sunlight | Mass | Price |
|---|---|---|---|---|---|---|---|
| **C1** | time of flight | 12 / 6 m | 5,000 | 0.72° | 40,000 lux | 110 g [1] | $79.99 [6] |
| A1M8, the old one | triangulation | 12 m | 8,000 | up to 1° at 5.5 Hz | not given | 170 g [2] | $99 [8] |
| A2M12 | triangulation | 12 m | 16,000 | 0.225° | not given | 190 g [3] | $229 [9] |
| **S2** (S2L: 18 / 8 m) | time of flight | 30 / 10 m | 32,000 | 0.1125° | 80,000 lux, IP65 [4] | | $399 [10] |
| S3 | time of flight | 40 / 15 m [5] | 32,000 | | | | $549 [11] |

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
- [Livox Mid-360](livox-mid-360.md): a 3D lidar, ten times the price, that sees table tops too.

## Sources

1. [SLAMTEC: RPLIDAR C1 specification](https://www.slamtec.com/en/c1/spec), accessed 2026-12-23
2. [SLAMTEC: RPLIDAR A1 specification](https://www.slamtec.com/en/lidar/a1spec), accessed 2026-12-23
3. [SLAMTEC: RPLIDAR A2 specification](https://www.slamtec.com/en/lidar/a2spec), accessed 2026-12-23
4. [SLAMTEC: RPLIDAR S2](https://www.slamtec.com/en/s2), accessed 2026-12-23
5. [SLAMTEC: RPLIDAR S3](https://www.slamtec.com/en/s3), accessed 2026-12-23
6. [Waveshare: RPLIDAR C1](https://www.waveshare.com/rplidar-c1.htm), accessed 2026-12-23
7. [sllidar_ros2 README](https://github.com/Slamtec/sllidar_ros2), accessed 2026-12-23
8. [DFRobot: RPLIDAR A1M8](https://www.dfrobot.com/product-1125.html), accessed 2026-12-23
9. [DFRobot: RPLIDAR A2M12](https://www.dfrobot.com/product-1461.html), accessed 2026-12-23
10. [DFRobot: RPLIDAR S2](https://www.dfrobot.com/product-2616.html), accessed 2026-12-23
11. [DFRobot: RPLIDAR S3](https://www.dfrobot.com/product-2732.html), accessed 2026-12-23
