---
type: concept
name: What a camera sees
summary: How wide a camera sees at a distance, how large one pixel is there, and how far a stereo camera errs in the depth, so that you choose the camera and its place before you buy; with a calculator.
tags: [computer-vision, depth-vision]
keywords: [camera, field-of-view, fov, hfov, pixel, resolution, focal-length, intrinsics, stereo, baseline, disparity, depth-error, apriltag, calculator]
area: perception
calculator: tools/calc/camera_view.py
prerequisites: []
related: [choose-a-lidar-and-a-depth-camera, realsense-d400, usb-camera, perception-camera]
evidence: researched
last_verified: 2026-12-25
---

# What a camera sees

Will the whole table be in the picture? Is a screw larger than one pixel? How deep does the hand reach before it touches? Three short sums answer it before you buy.

## The idea

A camera sees a cone. Twice as far away it sees twice as wide, and each pixel covers twice as much. A wide lens sees more and each thing smaller.

A **stereo camera** has two eyes and looks how far a thing shifts between them. Far things hardly shift, so an error of a tenth of a pixel means little near by and a lot far away. The error of the depth grows with the
**square** of the distance: twice as far, four times as wrong.

## The math

| Symbol | Is | Unit |
|---|---|---|
| D | distance, straight ahead | m |
| W | pixels across the picture | px |
| φ | horizontal angle of view | ° |
| f | focal length in pixels, `fx` in a calibration | px |
| B | baseline, between the two eyes | mm |
| s | error in matching the two pictures | px |

```text
f (px)              = W / 2 / tan(φ / 2)
sees across (m)     = D · W / f
one pixel (mm)      = 1000 · D / f
depth error (mm)    = (1000 · D)² · s / (f · B)
```

The first and the last are printed by RealSense for its own cameras [1]. A good pattern on a flat wall gives s below 0.1 [1].

## Worked example

A [RealSense D435i](../components/sensors/realsense-d400.md) looks at a table 2 m away: 87° wide, 848 × 480 pixels, eyes 50 mm apart [1]:

```bash
python tools/calc/camera_view.py --distance 2 --view-width 87 --pixels-across 848 --pixels-down 480 --baseline 50
```

```text
distance        2 m
view width      87 °
pixels across   848 px
pixels down     480 px
baseline        50 mm
matching error  0.08 px  (assumed)

sees across     3.80 m
sees down       2.15 m
pixel           4.48 mm
focal length    447 px
depth error     14.3 mm
```

At 1 m the depth errs by 3.6 mm, at 4 m by 57 mm. The maker promises less than 2 % at 2 m, which is 40 mm. So do not grasp from 2 m away; go nearer, or put a camera on the wrist.

## In practice

- **To detect a thing, give it pixels:** its size divided by the size of a pixel. A mug of 80 mm at 2 m has 18 pixels here. A few dozen are a fair start for a detector; try it with your own pictures.
- **Try it for nothing:** the stage [Seeing](../education/seeing.md#build-this) finds the focal length of your own webcam with a printed marker and a tape measure.
- **Take the angle of the mode that you use.** Many cameras cut the picture at another size, and shops print the diagonal angle, which is the largest.
- **Calibrate and compare:** `fx` in the calibration file should be near the focal length here. The [skill for cameras](../../skills/perception-camera/SKILL.md) shows how.
- **The matching error is the weakest number.** 0.08 is a good wall. Smooth, dark, shiny or transparent things are far worse, or give no depth at all.

**What the sum leaves out:** a fisheye lens, blur by motion and focus, the border where the two eyes do not both see, the nearest distance, and an error of the calibration, which grows the same way.

## Common mistakes

- **More pixels bought, small picture used.** Most policies shrink the picture to a few hundred pixels.
- **Degrees put into a program's `tan`,** which wants radians.
- **Depth taken for the length of the ray.** Depth cameras give the distance straight ahead, not along the slanted line.
- **A camera that is a degree off.** At 1 m that is 17 mm, more than the depth error. Measure how it is mounted.

## Sources

1. [RealSense: tuning depth cameras for best performance](https://dev.realsenseai.com/docs/tuning-depth-cameras-for-best-performance), accessed 2026-12-25
