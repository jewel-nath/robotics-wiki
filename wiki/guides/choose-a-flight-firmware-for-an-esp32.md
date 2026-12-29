---
type: guide
name: Choose a flight firmware for an ESP32
summary: Which open program really flies a small drone on an ESP32 or ESP32-S3 - StampFly Ecosystem, tinyflight, Flix, ESP-Drone, ArduPilot, esp-fc, madflight, Betaflight or PX4 - with the proof of a flight, the loop rate, what each does when the link breaks or the battery runs low, and three licences that are not what they seem.
tags: [flight-control, esp32, rtos, arduino]
keywords: [flight-controller, firmware, esp32-s3, esp-idf, stampfly-ecosystem, tinyflight, tinygo, flix, esp-drone, ardupilot, betaflight, esp-fc, madflight, px4, open32drone, esp-fly, xiao, failsafe, link-loss, loop-rate, position-hold, kalman-filter, licence, gpl]
question: Which open flight firmware runs on an ESP32, and which one may I build on?
options: [stampfly, flix, esp-drone, litewing, sparrowflight, ardupilot, px4]
recommendation: "The StampFly Ecosystem (MIT) for a drone that holds its place, tinyflight (Apache-2.0) to copy a mixer and safety logic from, Flix to read in an evening. ArduPilot for missions, not for learning. Nothing here is safe as it is: add what is missing for a lost link and a low battery."
evidence: researched
last_verified: 2026-12-28
---

# Choose a flight firmware for an ESP32

For drones of 25 to 100 g without a separate flight controller. *All of it was read as source code on 2026-12-28, at the commit in the table. Nothing was built or flown here, so "it does" means "the code says".* For larger craft take [PX4](../software/firmware/px4.md) or
[ArduPilot](../software/firmware/ardupilot.md) on a real flight controller: [choose an MCU](choose-an-mcu-and-firmware-stack.md).

## Short answer

- **It should hold height and place:** StampFly Ecosystem. It flies, with logs to prove it, and MIT lets you build on it.
- **You write your own and want good parts:** tinyflight's mixer and safety logic, each one small file with its tests beside it.
- **You want to understand flight control:** Flix, about 1,000 lines. It has [no licence](../robots/flix.md#what-is-open), so read and do not copy.
- **You need the Crazyflie's PC tools:** ESP-Drone, under the GPL.
- **Waypoints and logs, no interest in the code:** ArduPilot.

## The programs

| Program | Chip | Did it fly? | Loop | Holds | Licence |
|---|---|---|---|---|---|
| **StampFly Ecosystem** [1], 527d736 | ESP32-S3, ESP-IDF 5.5.2 | yes: logs in the repository | 400 Hz | angle, height, place | MIT; parts of Bosch and ST under BSD-3-Clause |
| **tinyflight** [2], 34d2085 | ESP32-S3, in Go with TinyGo | yes: fitted to its own flights | 400 Hz | angle, height, place | Apache-2.0 |
| [Flix](../robots/flix.md) [3], ef4756b | ESP32, S3, C3, Arduino | yes: many builds with films | 1,000 Hz | angle | **none** |
| [ESP-Drone](../robots/esp-drone.md) [4], 9d5a4f8 | ESP32, S2, S3, ESP-IDF 5.5 and 6.1 | older versions, in [LiteWing](../robots/litewing.md) | 1,000 Hz, angle 500 | angle; height and place with its deck | GPL-3.0 |
| [SparrowFlight](../robots/sparrowflight.md) [5], cf2ccd0 | ESP32-S3, Arduino | yes: film and dated tests | 500 Hz | angle, height | GPL-3.0-or-later |
| **ArduPilot** [6], a61cb7a | ESP32, S3 | yes, on a StampFly | 150 Hz | the board's file switches flow off: "too slow" | GPL-3.0 |
| esp-fc [7], 04ad10e | ESP32, S3, Arduino | its page shows builds | up to 4 kHz, says its author | angle. Needs a radio receiver | MIT on the label, **GPL files inside** |
| madflight [8], a92290c | ESP32, S3, RP2040, RP2350, STM32 | larger craft on its page | 1,000 Hz | angle | MIT on the label, **a GPL file inside** |
| Betaflight [9], 2e1a9a9 | S3; P4 and C5 are skeletons | no proof found | 2 kHz | angle. Needs a radio receiver | GPL-3.0 |
| PX4 [10], boards/espressif/esp32 | the first ESP32 only | **no** | — | its build has neither an estimator nor a controller for a multicopter | BSD-3-Clause |

**The loop rate does not decide.** The motor does: with the lag of a small brushed motor, going from 400 to 1,000 Hz wins about 3° of phase margin, while the motor costs some 50 ([the sum](../concepts/pid-control.md#a-drone-with-brushed-motors)).

## What each does when something fails

| Program | The link is silent | The battery is low |
|---|---|---|
| **tinyflight** | after 0.2 s the sticks count as centred; it lands after 0.5 s, or after 2 s when it holds its height | 3.34 V for 2 s: lands |
| StampFly Ecosystem | after 0.5 s a warning, but **3 s more with the last stick,** then lands. Its authors call that a fault | 3.4 V warns, 3.0 V lands |
| SparrowFlight | after 0.5 s it lands level | a light only |
| Flix | after 1 s level, thrust down over up to 10 s | a light only |
| ESP-Drone, LiteWing | after 0.5 s level, after 2 s **no thrust: it falls** | a sound only |
| esp-fc | after 0.4 s **motors off** | — |
| madflight | nothing for 3 s, then **motors off** | — |
| ArduPilot's file for the StampFly | failsafe switched off (`FS_THR_ENABLE 0`) | no action (`BATT_FS_LOW_ACT 0`) |

**In none of them a hardware timer stops the motors when the flight task hangs.** PWM goes on at its last value. Open32Drone comes nearest: a software timer stops the motors when no pass has ended for 100 ms; its authors have not tested that yet [11]. Add one of your own, and
[try each fault with the propellers off](test-a-small-drone.md#ten-tests-in-order).

## Three licences to look at twice

- **Flix has none.** Copies with an MIT or GPL file of their own cannot give what its author has not given.
- **esp-fc and madflight say MIT and contain GPL code:** a blackbox from Betaflight and three attitude filters in esp-fc [7], `src/tbx/maths.cpp` in madflight [8]. Treat a product built on them as GPL.
- **Open32Drone** is Apache-2.0 for its own files. Its flight core comes from Flix, and its README says so [11].

## Others that were read

No page of their own here, for the reason given:

- **Open32Drone** [11]: [XIAO ESP32-S3 Sense](../components/microcontrollers/seeed-xiao.md), 8520 motors, a flow and distance module, 81 g by its makers, very good guides and a ROS 2 driver. No film or log of a flight was found, and the licence of its core is open.
- **XIAO S3 Drone** [12]: an ESP-Drone with a protected input and landing by itself on a lost link or a low battery, all in one short file. Board under CERN-OHL-S-2.0, code GPL-3.0. New in November 2026, and no film or log was found.
- **ESP-FLY** [13]: 25 g, closed printed body, sold by Seeed. The firmware is GPL-3.0; board and body have no licence and are not in the repository.

## When you write your own

- **Let the motion sensor start each pass** by its interrupt, on a core without Wi-Fi. More on this, with measured times: [a fast loop on an ESP32-S3](../../skills/fw-mcu/references/esp-idf.md#a-fast-control-loop-on-the-s3).
- **In the mixer level comes first, then thrust, then turning.** A mixer that cuts each motor off by itself loses the level when one is at its limit; ESP-Drone's and the StampFly Ecosystem's do that.
- **Only one place may arm,** and it says in words why it refuses.
- **Keep the flight core free of ESP-IDF headers.** Then it runs on a PC too, in tests and in a simulator. StampFly, tinyflight and Flix do so.

## When the answer changes

- **An ESP32-P4:** nobody has shown a flight with open code on one, as far as we found.
- **Flix gets its board and its licence:** look again.
- **Betaflight's ESP32 part leaves "experimental":** then for brushless racing drones with a receiver.

## Sources

1. [StampFly Ecosystem at commit 527d736](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/tree/527d736ca04ba65fb7afea937fea37074400c05b), accessed 2026-12-28
2. [tinyflight at commit 34d2085](https://github.com/hybridgroup/tinyflight/tree/34d20854c11f0a6f933d54c3404d0c26d5c4dade), accessed 2026-12-28
3. [Flix at commit ef4756b](https://github.com/okalachev/flix/tree/ef4756b5407a3fa33f6866b188ceb266ca6bc6f2), accessed 2026-12-28
4. [ESP-Drone at commit 9d5a4f8](https://github.com/espressif/esp-drone/tree/9d5a4f85199ea056f40472b2248e10dcb6988b5c), accessed 2026-12-28
5. [SparrowFlight at commit cf2ccd0](https://github.com/lileetung/SparrowFlight/tree/cf2ccd0670f4630827e3ad017ca45280a8501a91), accessed 2026-12-28
6. [ArduPilot: board file of the StampFly](https://github.com/ArduPilot/ardupilot/tree/master/libraries/AP_HAL_ESP32/hwdef/esp32s3m5stampfly), accessed 2026-12-28
7. [esp-fc](https://github.com/rtlopez/esp-fc), accessed 2026-12-28
8. [madflight](https://github.com/qqqlab/madflight), accessed 2026-12-28
9. [Betaflight: README and the folder src/platform/ESP32](https://github.com/betaflight/betaflight), accessed 2026-12-28
10. [PX4: board of the ESP32](https://github.com/PX4/PX4-Autopilot/tree/main/boards/espressif/esp32), and [the state of the work in NuttX issue 17809](https://github.com/apache/nuttx/issues/17809), accessed 2026-12-28
11. [Open32Drone at commit ef49c69](https://github.com/npu-ius-lab/open32drone/tree/ef49c69eb1fd2e7c7b9b929621793c299b34de50), accessed 2026-12-28
12. [XIAO S3 Drone](https://github.com/AmeyaUpalanchi/xiao-s3-drone), accessed 2026-12-28
13. [Seeed: ESP-FLY firmware](https://github.com/Seeed-Projects/Co-Create_ESP-FLY), accessed 2026-12-28
