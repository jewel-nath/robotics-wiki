---
type: part
name: Presence and gesture sensors
summary: "Sensors that notice a person or the sign of a hand and give no picture to anybody: cheap radars, and small sensors that read gestures, poses and where a face is. Why a radar works only while the robot stands still, and when the camera that you have is better."
tags: [low-cost, esp32, arduino]
keywords: [presence, human-presence, mmwave, radar, 24ghz, 60ghz, fmcw, ld2410, hlk-ld2410, pir, motion-sensor, gesture, hand-gesture, paj7620u2, paj7660, apds9960, grove, wake-up, privacy, mr60bha2, mr60fda2, mr24hpc1, c4001, c4002, c1001, sen0691, sen0610, sen0626, sen0670, dfrobot, gravity, face-tracking, pose, fall-detection]
kind: presence-sensor
alternatives: [smart-camera, distance-sensor]
evidence: researched
last_verified: 2026-12-29
---

# Presence and gesture sensors

They answer one question: is somebody there, or what does the hand say? No picture leaves the sensor. That suits a robot that sleeps and should wake up when a person comes, and a home that wants no camera.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Range (m) | Nearest (m) | View (°) | Rate (Hz) | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 GHz mmWave Human Static Presence for XIAO (101010001) | Seeed Studio | 6 | 0.75 | 120 | — | 3.3 | 3.3 | 22 × 18 | UART, digital, bluetooth | [$4.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-24Ghz-mmwave-Human-Static-Presence-Module-p-6266.html), 2026-12-29 | [2026-12-29](https://files.seeedstudio.com/wiki/mmwave-for-xiao/24GHz_mmWave_for_XIAO-Datasheet-V1.00.pdf) | Somebody who sits still is seen to 4 m. Steps of 0.75 m, no direction. 79 mA, from a supply that can give 200 mA. The data sheet and the shop say 3.3 V, the maker's wiki 5 V. Sits on a XIAO, pins D2 and D3; not on the nRF54L15, says the shop |
| Grove Smart IR Gesture Sensor, PAJ7660 (101991067) | Seeed Studio | 0.3 | 0.15 | 78.3 × 62.9 | — | — | 3.3-5 | 43 × 21 | Grove, I2C, SPI, USB C | [$17.99](https://www.seeedstudio.com/Grove-Smart-IR-Gesture-Sensor-p-5721.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/grove_gesture_paj7660/) | The maker’s wiki says 15 to 30 cm, and never more than 35; the shop says 5 to 40 cm. More than 15 gestures. Keep 35 cm free behind the hand. An infrared camera is in it. Address 0x68, the same as many motion sensors; 0x60 is the second one in Seeed's library |
| Grove Gesture, PAJ7620U2 (101020083) | Seeed Studio | 0.1 | 0.05 | — | — | — | 5 | 20 × 20 | Grove, I2C | [$11.90](https://www.seeedstudio.com/Grove-Gesture-PAJ7620U2.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove-Gesture_v1.0/) | Movements only, no fingers. The maker names 5 V as its supply. Address 0x73 |
| C4002 24 GHz presence radar (SEN0691) | DFRobot | 11 | — | 120 × 120 | — | — | 3.6-5.5 | 22 × 26 | UART, digital | [$8.90](https://www.dfrobot.com/product-3081.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0691) | 11 m for somebody who walks, 10 m for one who sits still. Steps of 0.8 or 0.2 m can be set. Follows one person only. Not from 3.3 V. Measures the light up to 50 lux too. A row of pins, no plug |
| C4001 24 GHz presence radar, 12 m (SEN0610) | DFRobot | 12 | 1.2 | 100 × 80 | — | — | 3.3-5 | 22 × 30 | Gravity, I2C, UART | [$12.90](https://www.dfrobot.com/product-2795.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0610) | 12 m for somebody who moves, 8 m for one who sits still. Distance and speed only from 1.2 m on. Address 0x2A or 0x2B. The one for 25 m (SEN0609) has a serial line only |
| AI pose and gesture sensor (SEN0670) | DFRobot | 4 | — | 89 | 10 | 3.3 | 3.3-5 | 37 × 37 | Gravity, I2C, UART, USB C | [$29.90](https://www.dfrobot.com/product-3135.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0670) | It has a camera. Bodies from 2 to 4 m at 10 a second, hands to 1 m at 5 a second, not both at once. Poses held still, no movements. Teaching needs Windows. The view is from corner to corner. Gives 17 points of a body, 21 of a hand. Address 0x3A |
| Gesture and face sensor (SEN0626) | DFRobot | 3 | 0.5 | 85 | — | 3.3 | 3.3-5 | 42 × 32 | Gravity, I2C, UART | [$14.90](https://www.dfrobot.com/product-2914.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0626) | It has a camera. Place in the picture only of the clearest face, up to ten are counted. Thumb up, OK, stop, V and "call me". The view is from corner to corner. 100 mA. Address 0x72. The maker gives no rate |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures.

## Which one

| Job | Take | Why |
|---|---|---|
| Wake up a robot that stands on a desk or at its dock | the 24 GHz radar | sees somebody who sits still, through a plastic case and in the dark. Its pins fit a [XIAO](../microcontrollers/seeed-xiao.md), except the nRF54L15 |
| Wake up only when somebody **comes nearer** | C4002, SEN0691 | tells speed, distance, and towards or away [7]. It wants 3.6 V or more, so not the 3.3 V pin |
| Presence on the I2C bus, or from 3.3 V | C4001, SEN0610 | as far as 8 m for somebody who sits still [8] |
| **A head that turns to a face** | gesture and face sensor, SEN0626 | gives the place of the clearest face, and five signs of the hand from 0.5 to 3 m [9]. No program for pictures to write |
| A sign with the hand: stop, two, thumb up | PAJ7660 | reads fingers and fists, not only waves |
| Signs or poses of your own, "both arms up" | pose sensor, SEN0670 | show it each one, eight of each kind [10]. Poses that are held, not movements |
| Swipe left or right over a small box | PAJ7620U2, or the [APDS9960](distance-sensor.md#colours), which reads colours too | cheaper; movements only |
| **People around a robot that drives** | a [camera](smart-camera.md) or a [lidar](../../guides/choose-a-lidar-and-a-depth-camera.md) | see the first trap |
| The robot has a camera and a computer already | nothing from this page | a network for people or hands runs on what is there, and tells where they are |

**No safety function hangs on any of them.** A hand that says "stop" is a comfort. The stop itself is a [button](../power/emergency-stop.md).

## Using the radar

- **It tells distances apart only in steps of 0.75 m** [1], and gives no direction. "Somebody is about 2 m away" is all that you get.
- **Set each step by itself:** how strong an echo counts as a person who moves or sits [1]. The phone app HLKRadarTool does that over Bluetooth [2]. Bluetooth is on from the start, and every module has the same password, "HiLink" [1]: turn Bluetooth off afterwards, or change the password. The serial line has a command for both [6].
- **The C4002** is finer: steps of 0.8 or 0.2 m [11], and it can learn the empty room first. It follows only one person, the nearest or the fastest [7].
- **A window of plastic, no metal** in front of it. Behind it put a metal plate, or it also sees what moves inside the robot [1].
- **3.3 V and at least 200 mA** for this one part [1]. It draws 79 mA all the time, so a cell of 500 mAh is empty after about six hours (computed). On a battery let something else wake it.

## Traps

- **A radar on a robot that moves sees a person everywhere.** It finds what moves against itself, and from a driving robot the whole room does. Seeed's data sheet asks for a firm place without shaking, and names curtains, large plants and fans as causes of false alarms [1]. Read it
  only while wheels and arms stand still.
- **It cannot tell a person from a dog or a moving curtain.**
- **"6 m" is for somebody who walks.** Seated and still it is 4 m [3].
- **Gestures want a place in front of the sensor:** 15 to 30 cm away, and nothing bright within 35 cm behind the hand, says the maker's wiki of the PAJ7660 [4]. The shop promises 5 to 40 cm.
- **The PAJ7660 has an infrared camera inside,** and can send its picture over USB [4]. The SEN0626 and the SEN0670 have a camera too. They send your board only results [9][10], but the SEN0670 shows its picture to a PC over USB [12]. In a home say so: [what a robot may record](../../guides/what-a-robot-may-record-in-a-home.md).
- **The sensors for breath and heartbeat,** MR60BHA2, are for a sleeper within 1.5 m. Seeed itself says not to use them at a desk [5]. On a robot they are of no use. The same radar for falls, MR60FDA2, hangs from a ceiling [3].

- **The SEN0670 is taught with a program for Windows,** and reads hands or bodies, never both at once [10].
- **The PAJ7660 answers at 0x68,** as do the MPU-6050 and other motion sensors. Give one of them its second address, or put a [multiplexer](../communication/sensor-plug.md#how-long-and-how-many) between. The PAJ7620U2 sits at 0x73.

## Alternatives

- [Smart cameras](smart-camera.md): tell who or what is there, and where.
- [Microphone arrays](../displays-audio/microphone-speaker.md): somebody who speaks is there too.
- [Distance sensors](distance-sensor.md): enough when any thing, not only a person, should wake the robot.

## Sources

1. [Seeed Studio: data sheet of the 24 GHz radar for XIAO, V1.00](https://files.seeedstudio.com/wiki/mmwave-for-xiao/24GHz_mmWave_for_XIAO-Datasheet-V1.00.pdf), accessed 2026-12-29
2. [Seeed Studio wiki: 24 GHz mmWave for XIAO](https://wiki.seeedstudio.com/mmwave_for_xiao/), accessed 2026-12-29
3. [Seeed Studio wiki: its radar sensors compared](https://wiki.seeedstudio.com/mmwave_radar_Intro/), accessed 2026-12-29
4. [Seeed Studio wiki: Grove Smart IR Gesture Sensor](https://wiki.seeedstudio.com/grove_gesture_paj7660/), accessed 2026-12-29
5. [Seeed Studio wiki: MR60BHA2](https://wiki.seeedstudio.com/getting_started_with_mr60bha2_mmwave_kit/), accessed 2026-12-29
6. [Seeed Studio: serial commands of the radar, V1.00](https://files.seeedstudio.com/wiki/mmwave-for-xiao/24GHz_mmWave_for_XIAO-Usermanual-V1.00.pdf), accessed 2026-12-29
7. [DFRobot: what the C4002 tells, and its limits, 2026-04-15](https://www.dfrobot.com/blog-20229.html), accessed 2026-12-29
8. [DFRobot: its radar sensors compared, 2026-09-03](https://www.dfrobot.com/blog-22042.html), accessed 2026-12-29
9. [DFRobot wiki: gesture and face sensor](https://wiki.dfrobot.com/sen0626), accessed 2026-12-29
10. [DFRobot: pose and gesture sensor](https://www.dfrobot.com/product-3135.html), accessed 2026-12-29
11. [DFRobot: library of the C4002](https://github.com/DFRobot/DFRobot_C4002), accessed 2026-12-29
12. [DFRobot wiki: pose and gesture sensor](https://wiki.dfrobot.com/sen0670), accessed 2026-12-29
