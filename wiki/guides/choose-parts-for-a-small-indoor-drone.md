---
type: guide
name: Choose the parts of a small indoor drone
summary: Motors, propellers, battery, chip, sensors and guards for a drone of 25 to 70 g that flies in a room - start from what it should do, add up the weight, compare it with the thrust that is left on a tired cell, and check the flight time with one sum that was held against ten real drones.
tags: [flight-control, power-design, esp32, low-cost, beginner-friendly]
keywords: [drone, quadcopter, micro-drone, nano-drone, whoop, thrust-to-weight, flight-time, hover, battery, coreless-motor, brushless, 8520, 720, 716, 08028, propeller-guard, duct, optical-flow, time-of-flight, imu, esp32-s3, sizing]
question: Which motors, battery, chip and sensors does a small drone need that flies in a room?
options: [small-drone-motor, battery, espressif-esp32-s3, imu, optical-flow, distance-sensor, stampfly, crazyflie]
recommendation: "To learn or to do research, buy a StampFly or a Crazyflie. To build one: an ESP32-S3, a motion sensor on SPI at 16 g, a distance and a flow sensor below, a buck-boost for 3.3 V, one cell of 450 to 750 mAh with a BT2.0 plug, and strong 8520 motors with 55 mm propellers for up to 60 g. Put the motors on a scale before you draw anything."
evidence: researched
last_verified: 2026-12-28
---

# Choose the parts of a small indoor drone

For a quadcopter of 25 to 70 g on one lithium cell, flown in a room by a person or a program. Figures without a number in brackets are computed by the wiki from measured tables and were not flown. Larger drones with GPS are another world: [Holybro X500 V2](../robots/holybro-x500-v2.md).

## Short answer

- **Do not build your first one.** A [StampFly](../robots/stampfly.md) holds height and place on an ESP32-S3 for $49.95 (2026-12-28) [1]; a [Crazyflie](../robots/crazyflie.md) costs five times that and has ready ROS 2. [SparrowFlight](../robots/sparrowflight.md) is a board that you may
  change.
- **Weight decides everything.** Add it up first, then choose motors that lift **twice** that on a half-empty cell.
- **Sensors sideways come before a camera:** cheaper to compute, on board, no fast radio.
- **Fly a brushed one first.** Four transistors drive it. A brushless one flies longer and asks for speed controllers.

## Start from what it should do

Shown on drones under 100 g, most of them a Crazyflie. "Base" is a motion sensor, and a distance and a flow sensor that look down.

| It should | Needs besides the base | Shown |
|---|---|---|
| Hover in one place, fly a path by script | nothing | [StampFly](../robots/stampfly.md), Crazyflie |
| Write with light in the dark | a light | Bitcraze, 2017 [2] |
| Obey hand signs before a laptop's camera | nothing | 88 to 100 % right in 25 tries each (not peer-reviewed) [3] |
| Back off from a hand | four distance sensors sideways | Bitcraze, 2018 [4] |
| Wander without touching anything | **one 8 x 8 distance sensor ahead** | 35 g; 20 flights of 20 without a crash at 0.5 m/s, 80 % at 1 m/s, 10 % at 2 m/s [5] |
| Map a maze by itself | four 8 x 8 sensors and a second processor | 44 g, error of 4.5 cm [6] |
| Explore rooms and come back | four distance sensors, a radio beacon | six drones, 80 % of the rooms seen, four of six back [7] |
| Follow a person, all on board | a camera with its own AI chip | 18 of 18 runs [8] |
| Find the source of a gas | gas sensor, distance sensors, radio beacons | within 2 m in 11 of 12 runs [9] |
| Do what a language model says | camera, PC | 100 real flights with a Tello: the best models did 45 to 55 % [10] |

**An AI agent may fly it only through slow tools.** In 110 trials of "hold for ten seconds" the drone held within two seconds of that in 26 [11]. Put time, fence and stop into the program below the model.

## Weight against thrust

What comes together on a drone with 8520 motors: motors 20 g, cell of 550 mAh 14 g, board with ESP32-S3 12 g, frame with guards 10 g, height and flow sensor 2 g, propellers 2 g: **60 g.** The last three are assumed.

What four motors lift on a **half-empty cell of 550 mAh,** which sags under them:

| Motor, propeller | Full thrust of four | Weight for calm flight (half of it) |
|---|---|---|
| 716, 45 mm | 46 g, measured at 3.48 V [12] | 23 g |
| 720, 51 mm | about 80 g, measured on a fresh cell of 250 mAh [13] | 40 g |
| 8520 without a name, 55 mm | 95 g | 47 g |
| **8520 of a strong make, 55 mm** | **120 g** | **60 g** |
| 08028 brushless, 55 mm | 90 g; 120 on a fresh cell | 45 g |
| 0802 racing motor, 40 mm | about 80 g | 40 g |
| 1102 racing motor, 65 mm | about 97 g | 49 g |

The sum for the strong 8520: the cell has 3.80 V at rest (assumed) and 0.075 Ω with plug and wires. Four motors take 8.2 A, so 3.80 − 8.2 · 0.075 = 3.19 V are left, and there one of them gives 30 g. The thrust of each at a given voltage is on [the page of the motors](../components/motors/small-drone-motor.md#thrust-measured).

- **Twice the weight is the usual rule.** Below 1.7 times little is left to steer with on a tired cell (the wiki's own judgement). A StampFly with 9 g of camera on top needed 0.70 of full power to hover and "could barely climb" [23].
- **The maker's 35 to 50 g never arrive** when four small racing motors share one cell.
- **Each gram costs more than a gram.** The power of a hover grows with the weight to the power of 1.5: 10 % more weight, 15 % more power.

## How long does it fly?

```text
power (W)   = 4 · power of one motor at a quarter of the weight + electronics
time (min)  = capacity (Ah) · voltage · 0.8 · 60 / power
```

0.8 because you land with a fifth of the charge left. **StampFly as the example:** 37 g, so 9.25 g for each motor, which takes 3.3 W on its bench [15]; electronics 0.8 W (assumed). 4 · 3.3 + 0.8 = 14 W. 0.3 Ah · 3.8 V · 0.8 · 60 / 14 W = **3.9 minutes.** Its maker says about 4.

| Drone | This sum | Real |
|---|---|---|
| Crazyflie 2.1, 29 g | 5.7 min | 7 (maker) |
| Crazyflie Brushless, 37 g with guards | 7.3 min | 10 (maker) |
| BETAFPV Air75, 33.5 g | 5.3 min | 5:30 to 6:00, flown by a reviewer [16] |
| BETAFPV Meteor75 Pro II, 56 g | 4.3 min | 4:00 to 4:30, flown by the same [17] |

Against the times of the Crazyflie's maker the sum is 15 to 27 % short: such times empty the cell. **For your design expect 6 to 8 minutes at 45 to 65 g,** with a good motor and a cell of 450 to 750 mAh, and 4 with racing motors.

## The parts

| Part | Take | Why |
|---|---|---|
| Motors | 8520 for exactly 3.7 V, on plugs; 08028 for a longer flight | [the page](../components/motors/small-drone-motor.md). "8520" does not fix the thrust: weigh it |
| Propellers | the size that the motor was measured with; 55 mm for an 8520 | a larger one turns more slowly and [hurts less](test-a-small-drone.md#what-the-blades-do), but can overload the motor |
| Cell | 450 to 750 mAh, 12 to 18 g, BT2.0 plug, charged off the drone | [one cell for a small drone](../components/power/battery.md#one-cell-for-a-small-drone) |
| Chip | **ESP32-S3** | two cores, a floating-point unit and the radio in one part. The only one of its family on which open code with place hold is proven |
| 3.3 V | a buck-boost converter | motors pull the cell below what a [linear regulator](../components/power/voltage-converter.md#33-v-from-one-cell-beside-motors) needs |
| Motion sensor | LSM6DSV16X or BMI270, on SPI, at 16 g | 8 g [clips on a small drone](../components/sensors/imu.md#what-a-drones-vibration-does) |
| Height | VL53L1X, below | [2 cm in a test](../components/sensors/barometer.md#in-flight-none-of-that-counts); a barometer 14 cm |
| Place | PMW3901, below | [10 cm to each side](../components/sensors/optical-flow.md#how-good-it-is) over a good floor |
| Current | INA3221 or alike | flight time, a stuck motor and a weak cell become numbers |

- **Other chips.** An ESP32-S2 is [too slow for place hold](../robots/esp-drone.md#know-before-you-use-it). An ESP32-C3 flies [Flix](../robots/flix.md), and has 15 pins, so no room for a flow sensor. An ESP32-P4 has no radio of its own; we found no open drone that it steers. [The family compared](choose-an-mcu-and-firmware-stack.md#which-esp32).
- **Pins run out with a camera:** it takes 14. A second small board with its own ESP32-S3 is the proven way [14].
- **Which program** then flies it: [flight firmware for an ESP32](choose-a-flight-firmware-for-an-esp32.md).

## Guards

**A ring guards walls and the side of a hand. Do not count on it for thrust, and it does not keep a finger out from above.**

| Test | Result |
|---|---|
| Ten drones flown, 102 mm propellers [18] | without rings 25.5 W at 200 g and 36 W at 240 g. With rings, at 240 g: 18 to 37 % more than the light drone, 3 to 17 % less than the equally heavy one. 3 to 6.5 dB louder. A gap of 1.5 mm beat 1 mm |
| One motor on a stand, 127 mm [19] | a duct gives 6 to 8 % more thrust above 67 % power; a grid on top takes about half of it back |
| DJI Neo, its maker's figures [20] | hovers 18 minutes without guards, 17 with them |

- **Weight of a ring:** π · diameter · wall · height · density. 100 mm wide, 0.8 mm thick and 5 mm high in PLA: 1.6 g. A print service that wants 2 mm walls makes it 3.2 g in nylon.
- **Let it break first.** Bitcraze's guards and legs snap off in a hard hit, so that the arms of the board stay whole [21].

## Learn it from

- [StampFly's workshop](https://m5fly-kanazawa.github.io/stampfly_ecosystem/assets/workshop_slides.pdf): fourteen lessons from one motor to a landing contest.
- [Flying Robots of TU Berlin](https://imrclab.github.io/teaching/flying-robots): a simulator of your own, control, estimation and planning, on a Crazyflie.
- [Introduction to Robotics, Princeton](https://irom-lab.princeton.edu/intro-to-robotics/): videos and assignments, with a Crazyflie.
- **Lesson from a course where students made their own boards:** many did not reach a stable hover. The motion sensor, soldered by hand, failed for 75 % in its last round [22]. Let a factory solder the board, and tune on a stand first.

## When the answer changes

- **Outdoors:** wind asks for more thrust, and the law for papers.
- **The seller of a motor gives no thrust at 3.3 V:** buy four, and measure before you buy more.
- **It should carry a camera from the first day:** go to 65 g and more, or to a second cell and larger motors.
- **You want to know where it is in the room:** [a reference from outside](choose-an-indoor-positioning-system.md).

<!-- papers:start -->
## Papers

- **[DroneServer](../papers/safety.md#droneserver),** 2026: Let the program below the language model hold the clock, the fence and the proof of success, and send a question such as "are you sure?" to a person, not to the model.
<!-- papers:end -->

## Sources

1. [M5Stack shop: Stamp Fly v1.1](https://shop.m5stack.com/products/m5stamp-fly-v1-1-with-m5stamps3a), accessed 2026-12-28
2. [Bitcraze: light painting with the Flow deck, 2017](https://www.bitcraze.io/?p=6701), accessed 2026-12-28
3. [Marshall University: gestures and distance sensors on a Crazyflie, preprint of 2025](https://doi.org/10.20944/preprints202505.1473.v1), accessed 2026-12-28
4. [Bitcraze: push the Crazyflie with your hand, 2018](https://www.bitcraze.io/?p=7471), accessed 2026-12-28
5. [ETH Zurich: obstacle avoidance with an 8 x 8 distance sensor](https://arxiv.org/abs/2208.12624), accessed 2026-12-28
6. [NanoSLAM](https://arxiv.org/abs/2309.12008), accessed 2026-12-28
7. [TU Delft: a swarm that explores and returns, 2019](https://robohub.org/a-swarm-of-autonomous-tiny-flying-robots), accessed 2026-12-28
8. [Frontnet: following a person on a nano-drone](https://arxiv.org/abs/2103.10873), accessed 2026-12-28
9. [Sniffy Bug: a swarm that finds a gas source](https://arxiv.org/abs/2107.05490), accessed 2026-12-28
10. [DroneCATS: language models fly a Tello](https://arxiv.org/abs/2609.01404), accessed 2026-12-28
11. [Agentic Harness for Drone Command and Control](https://arxiv.org/abs/2601.15486), accessed 2026-12-28
12. [Bitcraze: PWM to thrust, table of 2015](https://www.bitcraze.io/documentation/repository/crazyflie-firmware/master/functional-areas/pwm-to-thrust/), accessed 2026-12-28
13. [Bitcraze: thrust upgrade kit, 2022](https://www.bitcraze.io/?p=11644), accessed 2026-12-28
14. [yuiseki: a StampFly with a camera](https://github.com/yuiseki/m5-stampfly-fpv-autonomy), accessed 2026-12-28
15. [stampfly-motor-autotest: bench of one motor](https://github.com/kouhei1970/stampfly-motor-autotest), accessed 2026-12-28
16. [Oscar Liang: BETAFPV Air75](https://oscarliang.com/betafpv-air75/), accessed 2026-12-28
17. [Oscar Liang: BETAFPV Meteor75 Pro](https://oscarliang.com/betafpv-meteor75-pro/), accessed 2026-12-28
18. [Tubed propellers on drones under 250 g, Aerospace 13(2):182, 2026](https://doi.org/10.3390/aerospace13020182), accessed 2026-12-28
19. [Inflatable-arm drone, table 1: duct and grid on a stand](https://arxiv.org/abs/2509.07496), accessed 2026-12-28
20. [DJI: Neo, specifications](https://www.dji.com/global/neo/specs), accessed 2026-12-28
21. [Bitcraze: propeller guards for the 2.1 Brushless](https://www.bitcraze.io/2024/05/the-crazyflie-2-1-brushless-is-getting-optional-propeller-guards/), accessed 2026-12-28
22. [UC San Diego: quadcopters from scratch, 2018](https://arxiv.org/abs/1810.07646), accessed 2026-12-28
23. [tinyflight: cameras on a StampFly](https://github.com/hybridgroup/tinyflight/blob/34d20854c11f0a6f933d54c3404d0c26d5c4dade/docs/camera.md), accessed 2026-12-28
