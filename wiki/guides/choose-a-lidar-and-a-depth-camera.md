---
type: guide
name: Choose a lidar and a depth camera
summary: Which sensors a robot needs to map a building, avoid what stands in it and pick things up - 2D lidars, 3D lidars and depth cameras compared by range, blind zone, view, price and the computer they need - and where to mount them.
tags: [slam, nav2, lidar, depth-vision]
keywords: [2d-lidar, 3d-lidar, depth-camera, rgb-d, stereo, wrist-camera, realsense, orbbec, zed, oak-d, rplidar, livox, obstacle-avoidance, manipulation, flash-lidar, sen0768, hp60c, nuwa, wlr-722, monocular-depth, depth-anything, stereo-matching, foundationstereo]
question: Which lidar and which depth camera should my robot have?
options: [slamtec-rplidar, ldrobot-ld19, livox-mid-360, realsense-d400, orbbec-gemini-330, stereolabs-zed, luxonis-oak-d]
recommendation: "A 2D lidar to map and find the way (RPLIDAR C1 at $69, an S2 for large or sunny places) and one depth camera at the front for everything outside its plane (Orbbec Gemini 335 at $264 or RealSense D435i at $399); a RealSense D405 or a plain wide camera on the wrist; a Livox Mid-360 only when the robot must see table tops and shelves all round."
evidence: researched
last_verified: 2026-12-29
---

# Choose a lidar and a depth camera

For wheeled robots, arms and small humanoids indoors. A robot that never leaves its table needs only cameras.

## Short answer

| Job | Take | Price |
|---|---|---|
| Map a flat and drive in it | [RPLIDAR C1](../components/sensors/slamtec-rplidar.md) | $69 |
| The same on a robot of a kilogram | [LDROBOT LD19](../components/sensors/ldrobot-ld19.md), or the [T-mini Plus](../components/sensors/2d-lidar.md), which brings its USB adapter | $96, $79 |
| Halls, long corridors, sunny rooms | RPLIDAR S2, 30 m and good to 80,000 lux [1] | $399 |
| Not to hit tables, bags and cables | a depth camera at the front: [Gemini 335](../components/sensors/orbbec-gemini-330.md) or [RealSense D435i](../components/sensors/realsense-d400.md) | $264, $399 |
| The same for the least money, in rooms without sun | [Nuwa-HP60C](../components/sensors/angstrong-nuwa-hp60c.md), best within 2 m. Use its open driver, which is not for Humble: the maker's has faults | $150 |
| Not to hit kerbs, boxes and people outdoors, in full sun | a [flash lidar](../components/sensors/flash-lidar.md), 7 m on dark things. No cables: one pixel is 2.6 cm wide at 2 m. Only the maker's word so far | $299 |
| To stop before a wall, a box or a foot, on a slow robot of a kilogram with a microcontroller | an [8 x 8 or 64 x 8 matrix](../components/sensors/distance-sensor.md#which-one) of distances, indoors. The 8 x 8 one sees a dark thing to 0.8 m, in much light to 0.35 m, and no cables. Neither makes a map | $22; $45, out of stock on 2026-12-29 |
| Pick things up, camera on the wrist | [RealSense D405](../components/sensors/realsense-d400.md), or a cheap wide [USB camera](../components/sensors/usb-camera.md) if a learned policy does the work | $325 |
| Remote control in a headset | [ZED Mini](../components/sensors/stereolabs-zed.md), with an NVIDIA computer | $399 |
| See the whole room in 3D | [Livox Mid-360](../components/sensors/livox-mid-360.md), 200,000 points a second [4] | $979 |

**The usual pair costs about $330 to $470:** a C1 for the map, a depth camera for what the C1 misses.

## Why one is not enough

- **A 2D lidar sees one flat slice,** all round, exactly and far. It misses table tops, open drawers, bags on the floor and cables.
- **A depth camera sees a cone in front,** with height, but only to 3 to 6 m, and it forgets what is beside and behind. Maps made from it
  alone drift more.
- **A 3D lidar sees almost everything** and costs as much as the rest of a small robot. It also gives the computer 200,000 points a
  second to chew.

## Depth cameras side by side

| Camera | Best range | Blind nearer than | View | Works out depth on | Price |
|---|---|---|---|---|---|
| RealSense D405 [2] | 0.07 to 0.5 m | 7 cm | 87 × 58° | itself | $325 |
| RealSense D435i | 0.3 to 3 m | 20 cm | 87 × 58° | itself | $399 |
| RealSense D455 | 0.6 to 6 m | not given | 87 × 58° | itself | $499 |
| Orbbec Gemini 335 [3] | 0.26 to 3 m | 10 cm | 90 × 65° | itself | $264 |
| Orbbec Gemini 336L | 0.25 to 6 m | 17 cm | 90 × 65° | itself | $379 |
| [Angstrong Nuwa-HP60C](../components/sensors/angstrong-nuwa-hp60c.md), indoors only | 0.2 to 4 m, best to 2 m | 20 cm | 74 × 59° | itself | $150 |
| Luxonis OAK-D Lite | 0.8 to 12 m | 20 to 40 cm | 73 × 58° | itself, and runs a small detector | $269 |
| Luxonis OAK-D Pro W | 0.7 to 12 m | 20 to 40 cm | 127 × 80° | itself, and runs a small detector | $529 |
| ZED Mini | 0.1 to 9 m | 10 cm | wide | your NVIDIA chip | $399 |
| ZED 2i | 0.3 to 12 m | 30 cm | wide | your NVIDIA chip | $499 |

Figures and their sources are on the cameras' pages; the makers state them, and nobody here measured them side by side. [What a camera sees](../concepts/what-a-camera-sees.md) computes the
width of the view and the error of the depth at your distance. Prices on
2026-12-23, that of the Nuwa-HP60C on 2026-12-29.

## What decides it

- **The nearest distance, for a hand.** A camera that is blind under 20 cm loses the object when the fingers reach it.
- **The computer.** A ZED needs an NVIDIA chip. RealSense, Orbbec and OAK cameras work with a Raspberry Pi 5.
- **Ready code.** Robot projects and tutorials mostly assume a RealSense. A cheaper camera costs you a day of settings.
- **Light.** Sun drowns projectors. For windows and outdoors take a lidar rated for 80,000 lux, a [flash lidar](../components/sensors/flash-lidar.md) or a ZED 2i.
- **Learned policies mostly want plain pictures.** ACT and most vision-language policies take colour images, not depth. Two cheap cameras
  that never move beat one good depth camera there: [Choose a robot learning policy](choose-a-robot-learning-policy.md).

## Can a network replace the depth camera?

| Your question | Answer |
|---|---|
| **One plain camera and a network** instead of a depth camera | No, not to stop, to dock or to grasp. It guesses distances from what things look like. In a test with a recorded drive through a corridor it found 77 % of what the lidar had, although a depth camera gave it the scale, and half of its extra obstacles were invented [8] |
| The same **beside** a lidar or a depth camera | Yes. It fills in glass and dark things where the camera has nothing, if you tie its scale to the pixels that were measured |
| **Two plain cameras and a network** | Yes, if both take their pictures at the same moment, are calibrated, and you have a Jetson. NVIDIA's ESS makes 32 depth pictures a second of 960 × 576 on an Orin Nano Super, 68 on an AGX Orin [9]. A ZED is just this, ready made |
| A network **on the two infrared pictures of a RealSense** | Yes, when its own depth has holes. It costs you a good part of the Jetson |

A depth camera for $264 to $399 gives metres on any computer, a Raspberry Pi included, so it stays our advice for the first robot. Which networks a product may use, and how fast each one is: [Depth from one or two pictures](../robot-learning/models/depth-from-pictures.md).

## Where to mount them

- **Lidar:** level, 10 to 30 cm above the floor, with a free view all round. Whatever stands on the base, a column or legs, cuts a wedge
  out of its view; put it on the side where the robot seldom drives.
- **Front camera:** at the front edge, level or a little down. With a view of 65° and 20 cm above the floor, it sees the floor from about
  0.3 m on (computed). Something that steps in closer is seen by nobody, so add a
  [bumper](../components/sensors/touch-sensor.md) or a small [distance sensor](../components/sensors/distance-sensor.md).
- **Head camera:** it looks where the arm works, not where the wheels go. It is no replacement for the one in front.
- **Wrist camera:** behind the fingers, looking along them, with the finger tips in the picture.
- **Write down each place to the millimetre** in the robot's model. A camera that is 1° off puts an object at 1 m 17 mm beside itself
  (computed).

## A lidar beside an arm

An arm hides part of the view, and it can hit the lidar. So look where others put it (heights of the lidar's origin over the floor, from their URDF files):

| Robot | Lidar | What it gives up |
|---|---|---|
| [TurtleBot3 with an arm](../robots/turtlebot3.md) | 132 mm, before the arm's foot | the wedge behind it |
| [Innate MARS](../robots/innate-mars.md) | 172 mm, behind the arm, which stands low | nothing is filtered |
| [LoCoBot](../robots/locobot.md) | about 0.5 m, on a tower over the arm's shoulder | low things |
| [LanderPi](../robots/hiwonder-jetrover.md) | 93 mm, in front, under the arm | the view to the back |
| [AlohaMini EDU](../robots/alohamini.md) | in front | half the circle; it does not reverse by itself |
| [ROSMASTER M3 Pro](../robots/yahboom-rosmaster-m3-pro.md) | two at opposite corners | a second lidar and its joining |
| [Stretch 3](../robots/hello-robot-stretch.md) | 166 mm, near the middle | 32° for its mast |

- **Keep it out of the arm's swing first,** then out of its shadow. A post hides little when it stands far away: one of 30 mm at 150 mm hides 11° (computed), at 50 mm 35°.
- **Losing the back is bearable.** The robot drives forward, and maps well with 200° and more. A narrow window is not: Nav2's maintainer writes that some hiding is fine, "just don't give it a little tiny window" [5].
- **Low sees more:** the feet of chairs stand below 100 mm. A lidar at 170 mm sees only the four legs, and Hello Robot's staff say that this cannot be solved with it alone [6].
- **Mask the robot's own parts** with [laser_filters](../../skills/perception-lidar/references/filters.md): a fixed sector for a post, a box in the frame of a link for the arm. **Fold the arm before you drive:** that is simpler than any filter.
- **We found no package that cuts a moving arm out of a flat scan** and is released for ROS 2 Jazzy.

**Is depth worth it?** For driving yes: it sees table edges, bags and open drawers. For a learned grasp not yet: over five tasks of 20 tries each on a real arm, plain colour had 43 % success, colour with depth 41 %, two colour pictures side by side 59 % [7].

## Traps

- **Many robots mount a depth camera and never give it to the obstacle map.** Add it to [Nav2's](../software/navigation/nav2.md) cost map, and test with
  a chair, a table and a bag.
- **Glass doors, mirrors and black furniture** fool all of them. Draw glass walls into the map by hand.
- **USB runs out.** Two depth cameras and two wrist cameras need two separate USB controllers. Look at the board's plan, not at the
  number of plugs.
- **"Up to 20 m"** on a camera's page is what it can report. Plan with the best range.

## When the answer changes

- **No lidar at all:** a depth or stereo camera with [RTAB-Map](../software/perception/rtab-map.md) maps a flat, with more care and a stronger
  computer.
- **Several depth cameras and a Jetson:** [nvblox](../software/perception/nvblox.md) puts them into one 3D map on the graphics chip, for Nav2.
- **It must know what a thing is, not how far away:** [Choose a camera that thinks](choose-a-camera-that-thinks.md).
- **A lidar from a robot that you copy,** such as Hokuyo's or YDLIDAR's: [2D lidars of other makers](../components/sensors/2d-lidar.md).
- **The camera sits metres away from a Jetson,** on a part that shakes, or outdoors in the rain: a depth camera on [GMSL2](../components/sensors/gmsl-camera.md), such as the Orbbec Gemini 335Lg.
- **Stairs in the building:** no lidar sees them from above. Add [cliff sensors](../components/sensors/distance-sensor.md#stairs-and-edges).
- **Legs, stairs, outdoors:** a 3D lidar with its IMU: [Choose a SLAM system](choose-a-slam-system.md).
- **People around it:** none of these is a safety sensor. A machine that can hurt somebody needs a certified safety lidar, which costs more
  than everything on this page, and an emergency stop:
  [Size the power and the emergency stop](size-the-power-and-the-emergency-stop.md).

## Sources

1. [SLAMTEC: RPLIDAR S2, range and sunlight](https://www.slamtec.com/en/s2), accessed 2026-12-23
2. [RealSense: stereo depth cameras](https://www.realsenseai.com/stereo-depth-cameras/), accessed 2026-12-23
3. [Orbbec: Gemini 335 and 335L compared](https://www.orbbec.com/products/stereo-vision-camera/gemini-335/), accessed 2026-12-23
4. [Livox: Mid-360 specifications](https://www.livoxtech.com/mid-360/specs), accessed 2026-12-23
5. [Open Robotics Discourse: where to put a lidar, with Nav2's maintainer (January 2026)](https://discourse.openrobotics.org/t/51703), accessed 2026-12-28
6. [Hello Robot forum: obstacles that the lidar does not see](https://forum.hello-robot.com/t/834), accessed 2026-12-28
7. [StereoPolicy, table 1 of version 3](https://arxiv.org/abs/2605.09989), accessed 2026-12-28
8. [Bootstrap Perception Under Hardware Depth Failure, table II (March 2026)](https://arxiv.org/abs/2603.28890), accessed 2026-12-29
9. [Isaac ROS DNN Stereo Depth 5.2: speeds](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_dnn_stereo_depth), accessed 2026-12-29
