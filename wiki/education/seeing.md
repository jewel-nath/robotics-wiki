---
type: stage
name: Seeing
summary: How a robot finds a thing with a camera and says how far away it is, from the first picture to a calibrated camera, first with the webcam of a laptop and a printed marker and then with a camera that turns after it.
tags: [computer-vision, calibration, depth-vision, python]
keywords: [learn, course, camera, webcam, opencv, picture, pixel, focal-length, marker, apriltag, aruco, distance, object-detection, detector, perception]
picks: [opencv-python-tutorials, robotics-and-perception, first-principles-vision]
build: Let the webcam of a laptop find a printed marker of known size and tell from its width in the picture how far away it is, then let a servo turn the camera after it
build_with: [components/sensors/usb-camera, components/motors/pwm-servo, software/perception/opencv, software/perception/apriltag]
evidence: researched
last_verified: 2026-12-25
---

# Seeing

Here a robot gets eyes. You need a little Python from [Computer](computer.md) and no robot: the webcam of a laptop will do.

## What to know

- **A picture is a table of numbers,** three for each pixel. In it a program looks for edges, for colours, or for a pattern that it learned.
- **Twice as far away, half as large.** So one eye knows the direction of a thing at once, but its distance only when it knows the real size. [The sums](../concepts/what-a-camera-sees.md).
- **Two eyes, or a depth camera,** measure the distance of things whose size nobody knows. [Which one](../guides/choose-a-lidar-and-a-depth-camera.md).
- **Marker:** a printed square with a wide black border and a pattern inside that is its number [1]. A program finds it far more easily than
  a thing. On robots it is mostly an [AprilTag](../software/perception/apriltag.md): on a dock, a shelf or a tool.
- **Calibration:** a lens bends straight lines, most of all near the edge of the picture. You photograph a chessboard from many sides, and the program takes the error out [2].
- **Detector:** a network that says "a cup, here". It knows only what its training pictures showed, and it errs. [YOLO](../robot-learning/models/yolo.md)
  is quick, but mind its licence; [Grounding DINO](../robot-learning/models/grounding-dino.md) looks for what you name in words.
- **Light decides.** A lamp helps more than a cleverer program. In the dark a camera looks longer, and all that moves is blurred.
- **Frames:** the camera says where a thing is as the camera sees it. The robot needs it as seen [from its base](../concepts/frames-units-and-rotations.md).

<!-- index:start -->
## Learn it from

- **Start with [OpenCV-Python Tutorials](https://docs.opencv.org/5.x/py_tutorials/py_tutorials.html)** by The OpenCV project. Open, change and measure pictures in Python, from colours, edges and shapes to motion and a calibrated camera. Take it when you know a little Python, and your program shall see something today. *Tutorial; intermediate; free; no robot; from 2026.* Take these pages, for version 5, which pip installs. Guides for version 4 use cascades and cv2.ml, which its package 5.1 no longer has.
- **Then, or instead: [Introduction to Robotics and Perception](https://www.roboticsbook.org/)** by Frank Dellaert and Seth Hutchinson, Georgia Tech. Sensors, doubt, planning and learning with six robots, from a machine that sorts trash to a drone, in notebooks that run. Take it when you want to see how a robot decides although its sensors are never sure. *Interactive; intermediate; free; a simulated robot; from 2026.* A whole book, which runs in Google Colab with a Google account. Its authors call it preliminary, so expect small mistakes.
- **Then, or instead: [First Principles of Computer Vision](https://www.youtube.com/@firstprinciplesofcomputerv3258)** by Shree Nayar, Columbia University. How a picture comes about and what can be measured in it, from the lens over edges to depth from two eyes, in short films. Take it when you want to know why a calibration, an edge or a depth picture goes wrong. *Videos; advanced; free; no robot; from 2021.* The course's own site, fpcv.cs.columbia.edu, did not answer on 2026-12-25; the films are on YouTube.

[2 more for this stage](courses/README.md#seeing) in the list of courses.
<!-- index:end -->

## Build this

**How far away is it?** You need a laptop, a sheet of paper and a ruler. Install OpenCV with `pip install opencv-python`, and make a marker:

```python
import cv2
import numpy

marks = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11)
paper = numpy.full((1000, 1000), 255, numpy.uint8)    # all white
paper[100:900, 100:900] = cv2.aruco.generateImageMarker(marks, 0, 800)
cv2.imwrite("marker.png", paper)
```

Print it and glue it on something flat, or show it on a phone. Measure the black square. The white round it belongs to it: on a black screen the program
does not find the marker without it. Now let the camera look:

```python
import cv2

SIDE = 100    # mm: the black square, measured on your paper
FOCAL = 900   # pixels: yours comes from the first measurement

marks = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11)
finder = cv2.aruco.ArucoDetector(marks)
camera = cv2.VideoCapture(0)
while cv2.waitKey(1) != 27:    # the Esc key ends it
    good, picture = camera.read()
    if not good:
        break
    squares, names, _ = finder.detectMarkers(picture)
    for square in squares:
        corners = square[0]
        side = max(cv2.norm(corners[i] - corners[i - 1]) for i in range(4))
        away = FOCAL * SIDE / side
        middle = corners[:, 0].mean() - picture.shape[1] / 2
        print(f"side {side:.0f} px, away {away:.0f} mm, middle {middle:+.0f}")
    cv2.imshow("camera", picture)
```

It prints the side of the square in pixels, how far away it is, and how many pixels it stands to the right of the middle.

**Your own FOCAL comes first.** Hold the marker straight before the camera, 500 mm away, and read its side. FOCAL is that side times 500, divided by SIDE:
179 pixels and a square of 100 mm give 895. Then move the marker, and compare the program with a tape measure.

We ran both programs on 2026-12-25 with OpenCV 5.1, on computed pictures of a camera with 1280 × 720 pixels, not with a real one. Up to 1 m the distance
was right within 1.1 %, and at 2 m within 2.3 %. A marker turned to the side by 45° seemed 4 % too near.

**Then something moves.** Put the camera on the servo from the stage [Electronics](electronics.md). After each picture turn it by a twentieth of the angle that is
missing, which is `atan(middle / FOCAL)`. That is the P of [Motion](motion.md) again. We computed it for 30 pictures a second, each 0.1 s old when the servo hears of
it: from 30° away the camera arrives in less than two seconds and does not swing. With a fifth of the angle it swings 13° too far.

**Then on a robot:** the skill [perception-camera](../../skills/perception-camera/SKILL.md) holds the drivers, the calibration and the marker's node for ROS 2.

**A camera sees people too.** Tell them, and keep no picture that you do not need.

## Ready when

These marks are our own judgement, not a standard:

- At five distances between 30 cm and 1.5 m your program and the tape measure agree within 5 %.
- Without the marker the program says nothing for a minute. With it, it finds the marker ten times out of ten.
- You turn the marker to the side, the number changes, and you can say why.
- You know the distance and the light at which it stops finding the marker.

## Sources

1. [OpenCV: detection of ArUco markers](https://docs.opencv.org/5.x/tutorials/objdetect/aruco_detection/aruco_detection.html), accessed 2026-12-25
2. [OpenCV: camera calibration](https://docs.opencv.org/5.x/py_tutorials/py_calib3d/py_calibration/py_calibration.html), accessed 2026-12-25
