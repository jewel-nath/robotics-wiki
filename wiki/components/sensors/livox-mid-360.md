---
type: part
name: Livox Mid-360
summary: A 265 g 3D lidar that sees all round and up to 52° above the horizon, 200,000 points a second out to 40 m on dark things, with an IMU inside; $979 before tariffs, the eye of humanoids, dogs and robots that must see table tops.
tags: [lidar, point-cloud, sensor-fusion]
keywords: [livox, mid-360, mid-360s, mid-360l, 3d-lidar, imu, lidar-inertial, fast-lio, unitree-g1, ethernet]
kind: 3d-lidar
maker: livox
model: Mid-360
specs: {range_m: "40 at 10 % reflectivity, 70 at 80 %", points_per_s: 200000, fov_deg: "360 x 59 (-7 to 52)", blind_m: 0.1, supply_v: "9-27", power_w: 6.5, mass_g: 265, size_mm: "65 x 65 x 60", protection: IP67}
interfaces: [ethernet]
cost: {usd: 979, qty: 1, as_of: 2026-09-21, source: "https://dronexl.co/2026/09/21/livox-mid-360l-lidar-half-point-rate-robots/"}
where_to_buy: []
datasheet: "https://www.livoxtech.com/mid-360/specs"
alternatives: [slamtec-rplidar, realsense-d400]
evidence: researched
last_verified: 2026-12-23
---

# Livox Mid-360

A 3D lidar the size of a tennis ball. Its rays go all round and upwards, never along the same path twice, so a standing robot sees more
of the room every second. [Unitree's G1](../../robots/unitree-g1.md) and [Pixel](../../robots/cmu-pixel.md) carry one.

## Specs

| Spec | Value | Source |
|---|---|---|
| View | 360° round, 7° below to 52° above the horizon | [1] |
| Range | 40 m on a dark surface (10 %), 70 m on a bright one, nothing nearer than 0.1 m | [1] |
| Points | 200,000 a second, 10 frames a second | [1] |
| Error | 2 cm at 10 m, 3 cm at 0.2 m (one standard deviation) | [1] |
| Inside | an IMU, model ICM40609 | [1] |
| Supply | 9 to 27 V, 6.5 W; up to 14 W while it heats itself below 0 °C | [1] |
| Body | 65 × 65 × 60 mm, 265 g, IP67 | [1] |

**The family in 2026.** The Mid-360S is the newer model, with the same view and weight [2]. The Mid-360L, announced in September, gives half
the points for less money [3]. Livox lists the Mid-360 at $979 before US tariffs [3].

## Using it

- **Ethernet, not USB.** The robot's computer needs a free port and a fixed address in the lidar's network.
- **ROS 2:** `livox_ros_driver2` builds on Humble and Jazzy [4]. From there use its points and IMU together, for example with RKO-LIO or
  [RTAB-Map](../../software/perception/rtab-map.md): [Choose a SLAM system](../../guides/choose-a-slam-system.md).
- **For Nav2,** cut a slice of the points at the robot's height into a flat scan, or feed all of them to a 3D cost map.

## Traps

- **It looks up, not down.** On a base 30 cm high, mounted upright, it first sees the floor 2.4 m away (computed). Mount it upside down on a
  mast, tilt it, or add a camera for the ground in front.
- **Everything above it is in the picture.** A column, arms or a head fill its view with the robot itself. Mask them.
- **27 V is the limit** [1]. A full 24 V LiFePO4 pack has 29.2 V: feed it through a converter.
- **Glass and mirrors stay invisible,** as for every lidar.

## Alternatives

- [SLAMTEC RPLIDAR](slamtec-rplidar.md) and a depth camera: a third of the price for a robot on flat floors.
- Unitree's 4D lidars L1 and L2, $249 and $419 [5]: less range and fewer points, but all round and 3D.
- Compared in [Choose a lidar and a depth camera](../../guides/choose-a-lidar-and-a-depth-camera.md).

## Sources

1. [Livox: Mid-360 specifications](https://www.livoxtech.com/mid-360/specs), accessed 2026-12-23
2. [Livox: Mid-360S](https://www.livoxtech.com/mid-360s), accessed 2026-12-23
3. [DroneXL: Livox halves the point rate to cut the cost, 2026-09-21](https://dronexl.co/2026/09/21/livox-mid-360l-lidar-half-point-rate-robots/), accessed 2026-12-23
4. [livox_ros_driver2 README](https://github.com/Livox-SDK/livox_ros_driver2), accessed 2026-12-23
5. [Unitree shop: 4D lidar L1 and L2](https://shop.unitree.com/products/unitree-4d-lidar-l2), accessed 2026-12-23
