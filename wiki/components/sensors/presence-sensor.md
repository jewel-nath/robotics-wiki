---
type: part
name: Presence and gesture sensors
summary: "Sensors that notice a person or the sign of a hand and give no picture to anybody: a cheap radar, and two that read gestures. Why a radar works only while the robot stands still, and when the camera that you have is better."
tags: [low-cost, esp32, arduino]
keywords: [presence, human-presence, mmwave, radar, 24ghz, 60ghz, fmcw, ld2410, hlk-ld2410, pir, motion-sensor, gesture, hand-gesture, paj7620u2, paj7660, apds9960, grove, wake-up, privacy, mr60bha2, mr60fda2, mr24hpc1]
kind: presence-sensor
alternatives: [smart-camera, distance-sensor]
evidence: researched
last_verified: 2026-12-29
---

# Presence and gesture sensors

They answer one question: is somebody there, or what does the hand say? No picture leaves the sensor. That suits a robot that sleeps and should wake up when a person comes, and a home that wants no camera.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Range (m) | Nearest (m) | View (°) | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 24 GHz mmWave Human Static Presence for XIAO (101010001) | 6 | 0.75 | 120 | 3.3 | 3.3 | 22 × 18 | UART, digital, bluetooth | [$4.90](https://www.seeedstudio.com/Seeed-Studio-XIAO-24Ghz-mmwave-Human-Static-Presence-Module-p-6266.html), 2026-12-29 | [2026-12-29](https://files.seeedstudio.com/wiki/mmwave-for-xiao/24GHz_mmWave_for_XIAO-Datasheet-V1.00.pdf) | Somebody who sits still is seen to 4 m. Steps of 0.75 m, no direction. 79 mA, from a supply that can give 200 mA. The data sheet and the shop say 3.3 V, the maker's wiki 5 V. Sits on a XIAO, pins D2 and D3; not on the nRF54L15, says the shop |
| Grove Smart IR Gesture Sensor, PAJ7660 (101991067) | 0.3 | 0.15 | 78.3 × 62.9 | — | 3.3-5 | 43 × 21 | Grove, I2C, SPI, USB C | [$17.99](https://www.seeedstudio.com/Grove-Smart-IR-Gesture-Sensor-p-5721.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/grove_gesture_paj7660/) | The maker’s wiki says 15 to 30 cm, and never more than 35; the shop says 5 to 40 cm. More than 15 gestures. Keep 35 cm free behind the hand. An infrared camera is in it. Address 0x68, the same as many motion sensors; 0x60 is the second one in Seeed's library |
| Grove Gesture, PAJ7620U2 (101020083) | 0.1 | 0.05 | — | — | 5 | 20 × 20 | Grove, I2C | [$11.90](https://www.seeedstudio.com/Grove-Gesture-PAJ7620U2.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove-Gesture_v1.0/) | Movements only, no fingers. The maker names 5 V as its supply. Address 0x73 |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures.

## Which one

| Job | Take | Why |
|---|---|---|
| Wake up a robot that stands on a desk or at its dock | the 24 GHz radar | sees somebody who sits still, through a plastic case and in the dark. Its pins fit a [XIAO](../microcontrollers/seeed-xiao.md), except the nRF54L15 |
| A sign with the hand: stop, two, thumb up | PAJ7660 | reads fingers and fists, not only waves |
| Swipe left or right over a small box | PAJ7620U2, or the [APDS9960](distance-sensor.md#colours), which reads colours too | cheaper; movements only |
| **People around a robot that drives** | a [camera](smart-camera.md) or a [lidar](../../guides/choose-a-lidar-and-a-depth-camera.md) | see the first trap |
| The robot has a camera and a computer already | nothing from this page | a network for people or hands runs on what is there, and tells where they are |

**No safety function hangs on any of them.** A hand that says "stop" is a comfort. The stop itself is a [button](../power/emergency-stop.md).

## Using the radar

- **It tells distances apart only in steps of 0.75 m** [1], and gives no direction. "Somebody is about 2 m away" is all that you get.
- **Set each step by itself:** how strong an echo counts as a person who moves or sits [1]. The phone app HLKRadarTool does that over Bluetooth [2]. Bluetooth is on from the start, and every module has the same password, "HiLink" [1]: turn Bluetooth off afterwards, or change the password. The serial line has a command for both [6].
- **A window of plastic, no metal** in front of it. Behind it put a metal plate, or it also sees what moves inside the robot [1].
- **3.3 V and at least 200 mA** for this one part [1]. It draws 79 mA all the time, so a cell of 500 mAh is empty after about six hours (computed). On a battery let something else wake it.

## Traps

- **A radar on a robot that moves sees a person everywhere.** It finds what moves against itself, and from a driving robot the whole room does. Seeed's data sheet asks for a firm place without shaking, and names curtains, large plants and fans as causes of false alarms [1]. Read it
  only while wheels and arms stand still.
- **It cannot tell a person from a dog or a moving curtain.**
- **"6 m" is for somebody who walks.** Seated and still it is 4 m [3].
- **Gestures want a place in front of the sensor:** 15 to 30 cm away, and nothing bright within 35 cm behind the hand, says the maker's wiki of the PAJ7660 [4]. The shop promises 5 to 40 cm.
- **The PAJ7660 has an infrared camera inside,** and can send its picture over USB [4]. In a home say so: [what a robot may record](../../guides/what-a-robot-may-record-in-a-home.md).
- **The sensors for breath and heartbeat,** MR60BHA2, are for a sleeper within 1.5 m. Seeed itself says not to use them at a desk [5]. On a robot they are of no use. The same radar for falls, MR60FDA2, hangs from a ceiling [3].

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
