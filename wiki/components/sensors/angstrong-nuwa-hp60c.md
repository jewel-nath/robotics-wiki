---
type: part
name: Angstrong Nuwa-HP60C depth camera
summary: "The cheap depth camera on many kit robots of Yahboom and Hiwonder: 0.2 to 4 m, for rooms without sun. The maker's driver for ROS 2 is closed and has faults, an open one was written by an owner. When to take it, and when to pay more for an Orbbec or a RealSense."
tags: [depth-vision, ros2, low-cost]
keywords: [nuwa-hp60c, hp60c, hp60, angstrong, ascamera, yahboom, hiwonder, ydlidar, structured-light, monocular, rgb-d, usb-2, ai-view, astra-sv1301s, mentorpi, kit-robot, libangstrongcamerasdk]
kind: depth-camera
alternatives: [orbbec-gemini-330, realsense-d400, 2d-lidar]
evidence: researched
last_verified: 2026-12-29
---

# Angstrong Nuwa-HP60C depth camera

A projector throws dots, one infrared camera looks where they land, and the camera works out the distance itself. You meet it on kit robots such as [MentorPi](../../robots/hiwonder-mentorpi.md). Yahboom, Hiwonder and YDLIDAR sell it under the same name [1][2][3].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | View (°) | Pixels | Rate (Hz) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nuwa-HP60C | 0.2-4 | 0.2 | 73.8 × 58.8 | 640 × 480 | 20 | up to 2 | 4.75-5.25 | 56.2 | 90 × 19 × 25 | USB | [$150](https://www.yahboom.store/products/hp60c), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/hp60c), a seller's figures | One infrared eye and a projector. USB 2.0. Indoors only. The maker's driver for ROS 2 is closed; an open one exists. With a bracket $170 |
<!-- models:end -->

## Take it or not

| You | Then |
|---|---|
| have a kit with it | use it, with [the open driver](#the-driver) |
| build your first robot with ROS 2, indoors, and every dollar counts | it does the job: tables, bags and legs before the wheels, best within 2 m, says the seller [1] |
| want code that runs at once, or support | an [Orbbec Gemini 335](orbbec-gemini-330.md) for three quarters more money, or a [RealSense](realsense-d400.md) |
| have sun on the floor, or drive outdoors | not this one. The seller names indoor use only [1] |
| have two robots that look at each other | not this one, unless you have tried it: two patterns of dots disturb each other (a weakness of this kind of camera; we found no test of this one) |

## The driver

- **The maker's package `ascamera` is a shell round finished libraries** without a licence to pass them on [4]. It comes from the seller, for ROS 1 and ROS 2, on Google Drive.
- **An owner took it apart and found three faults** (version 1.2.28 on a Jetson Orin Nano): the depth stays at 0 pictures a second and reports a "wrong size", the colour picture shrinks when you lower the depth, and then its calibration is wrong too. The patches are MIT, and fit that one version only [5].
- **An open driver:** [hp60c_driver](https://github.com/jcfurey/hp60c_driver), Apache-2.0, written without the maker's files, for ROS 2 Jazzy, Kilted and Lyrical. The work of one person, last changed on 2026-12-20. **Not for Humble,** by its own list [6].
- **For LeRobot** there is a [camera backend](https://github.com/baekeunho/lerobot-nuwa-hp60c-camera), Apache-2.0. It needs the maker's libraries, which you must get yourself [4].

**Measured on a Jetson Orin Nano** by the author of the open driver [6]:

| What | Open driver | Maker's driver |
|---|---|---|
| Depth pictures a second that arrive | about 20.7 | 12 |
| One processor core, with colour, depth and the depth laid over the colour | 32 % with the help of the graphics chip, 56 % without | about 50 %, colour and depth only |
| The depth of a still scene jitters by | 18.5 mm raw, 8.7 mm filtered | |

## Traps

- **A dark room stays dark.** The camera sets its own exposure and lets nobody else: a room lit by a television came out at 5 to 20 of 255 [6]. The depth does not need the light, a network that looks for things does.
- **The two drivers exclude each other.** The maker's takes the camera away from Linux. If `/dev/video*` is missing afterwards, pull the plug and put it in again [6].
- **One picture in five gets lost** on its way over USB in the same test, whatever the driver [6].
- **USB 2.0 only.** That saves the fast sockets for others, and it means 640 x 480 for depth and no more.
- **No motion sensor inside.** For mapping by camera add an [IMU](imu.md).

## Not to be confused

**Yahboom's "AI VIEW" depth camera** costs a third more and is another thing: by its table an Astra SV1301S U3, and its software links lead to Orbbec [7]. It has two infrared eyes and sees 0.25 to 2.5 m. For a third more a Gemini 335 is newer, sees farther and is sold by Orbbec itself.

## Sources

1. [Yahboom: Nuwa-HP60C](https://www.yahboom.store/products/hp60c), figures in its pictures, accessed 2026-12-29
2. [Hiwonder: Angstrong Nuwa-HP60C](https://www.hiwonder.com/products/ros-real-sense-depth-camera), with [the lesson of the MentorPi](https://wiki.hiwonder.com/projects/MentorPi/en/latest/docs/6.depth_camera_basic_lesson.html), accessed 2026-12-29
3. [YDLIDAR: HP60C user manual, at SOS electronic](https://cdn.soselectronic.com/productdata/b2/ce/d33a1db8/hp60c.pdf), accessed 2026-12-29
4. [A LeRobot backend for the HP60C, with what it says about the maker's licence](https://github.com/baekeunho/lerobot-nuwa-hp60c-camera), accessed 2026-12-29
5. [ascamera-hp60c-ldpreload-fix: three faults and their patches](https://github.com/kimi26yg/ascamera-hp60c-ldpreload-fix), accessed 2026-12-29
6. [hp60c_driver: README with measurements](https://github.com/jcfurey/hp60c_driver), accessed 2026-12-29
7. [Yahboom: AI VIEW depth camera](https://www.yahboom.store/products/aiview-depth-camera), with [its software links](https://github.com/YahboomTechnology/AIVIEW_DepthCamera/blob/main/Official_Information_Website.txt), accessed 2026-12-29
