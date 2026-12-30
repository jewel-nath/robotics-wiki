---
type: part
name: UNIHIKER M10 and K10
summary: "Two lesson boards of one shape with a 2.8-inch screen: the K10 sees faces and hears commands by itself and can move a robot, the M10 is a small Linux computer for Python. What each teaches well, what runs without a network, how to power it, and which board makes a robot of it."
tags: [esp32, python, computer-vision, voice, low-cost]
keywords: [unihiker, unihiker-m10, unihiker-k10, dfrobot, dfr0706, dfr0992, mind-plus, blocks, scratch, jupyter, pinpong, micropython, tinyml, rk3308, gd32vf103, debian, esp32-s3, gc2145, micro-bit, edge-connector, lesson, school, stem, classroom, dfr1216, dfr1136, dfr1231, dfr0548, xiaozhi, esp-claw]
kind: board-with-screen
alternatives: [waveshare-esp32-s3-touch-lcd-1-54, seeed-watcher-reterminal, raspberry-pi]
evidence: researched
last_verified: 2026-12-29
---

# UNIHIKER M10 and K10

Two boards of 83 x 52 mm with screen, buttons and sensors, on which a lesson begins without a wire. They look alike and are not: the K10 is a microcontroller, the M10 a Linux computer.
From behind: the K10 has a camera, the M10 a large USB socket [1].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Board with a screen**

| Model | Screen (in) | Pixels | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Pins | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNIHIKER K10 (DFR0992-EN) | 2.8 | 240 × 320 | 2 | 240 | 512 | 16,384 | 8 | 17 | 3.3 | 3-6 | 83 × 51.6 × 11 | USB C, Wi-Fi, bluetooth, Gravity, I2C, GPIO, JST PH | [$28.90](https://www.dfrobot.com/product-2904.html), 2026-12-29 | [2026-12-29](https://www.unihiker.com/wiki/K10/HardwareReference/hardwarereference_specs/) | An ESP32-S3, no Linux. 3 to 6 V at the plug for a battery, 5 V by USB-C. The maker names no charger. Pins only on the edge plug, which wants an extra board, and on two plugs |

**Sensor plugs**

| Model | Logic (V) | Supply (V) | Channels | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| Robotics & Power IO Extender for UNIHIKER K10 and micro:bit (DFR1231) | 3.3 | 5 | 30 | 66 × 50 × 12 | Gravity, I2C, PWM, USB C, digital, analog | [$7](https://www.dfrobot.com/product-2963.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1231) | 19 pins, four more on plugs C0 to C3, four servos, three I2C. Those for servos and C0 to C3 work only with the K10, the buzzer only with a micro:bit. Never both USB plugs at once |

**Single-board computer**

| Model | Screen (in) | Pixels | Memory (GB) | Cores | Clock (MHz) | Pins | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNIHIKER M10 (DFR0706-EN) | 2.8 | 240 × 320 | 0.5 | 4 | 1,200 | 19 | 3.3 | 5 | 83 × 51.6 × 13 | USB, USB C, Wi-Fi, bluetooth, Gravity, I2C, SPI, UART, analog, PWM, GPIO | [$89.90](https://www.dfrobot.com/product-2691.html), 2026-12-29 | [2026-12-29](https://www.unihiker.com/wiki/HardwareReference/hardware_reference_specification/) | Chip RK3308, 512 MB of memory, 16 GB of flash. No camera and no speaker. Runs only from USB-C, with no plug for a battery. The pins hang on a second small chip |

**DC motor driver**

| Model | Logic (V) | Supply (V) | Channels | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| Multi Function Expansion Board for UNIHIKER K10 and micro:bit (DFR1216) | 3.3 | 3.7 | 4 | — | 200 | 88 × 65 | Gravity, I2C, PWM, USB C, screw terminal | [$14.90](https://www.dfrobot.com/product-2974.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1216) | Holds and charges one 18650 cell, which is not in the box. The maker names no current for the motors. The servos get the cell's own 3.0 to 4.2 V, less than most are made for. For the M10 take the DFR1216-1, $16.50, with its cable |
| 2x3A Motor Driver Carrier Board for UNIHIKER M10 (DFR1136) | 3.3 | 6-12 | 2 | 3 | 70 | 98 × 58.5 | Gravity, I2C, PWM, USB C, barrel plug, screw terminal | [$13.90](https://www.dfrobot.com/product-2852.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1136) | The current is the one in its name. Motors run only from the round plug or the terminal, not from USB. Three lithium cells are too much when full, 12.6 V |
| micro:Driver for micro:bit and UNIHIKER (DFR0548) | 3.3 | 3.5-5.5 | 4 | 1.5 | — | 63 × 58 | Gravity, I2C, PWM, barrel plug, screw terminal | [$11.90](https://www.dfrobot.com/product-1738.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0548) | Two stepper motors in place of the four. Two lithium cells in a row give 8.4 V when full, far too much |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| UNIHIKER K10 (DFR0992-EN) | [STEP](https://dfimg.dfrobot.com/62b2fb5caa613609f271523c/wiki/0e1a9576dddf1e4a435683e2633d21cb.zip) | 51.4 × 83 × 1.59 | 1 × Ø3, at (25.7, 68.9) | 5.57 above, 4.02 below | 0.99 past the left edge. This is no hole but one M3 nut on the back, 4 mm high. Seen from the back. The screen is on the other side |
| UNIHIKER M10 (DFR0706-EN) | [STEP](https://dfimg.dfrobot.com/64228321aa9508d63a42c28b/wiki/4821f046ff9b4d5fe7c7cb12740b06cd.zip) | 51.6 × 83 × 1.57 | 3 × Ø3, at (15.8, 14.4), (25.8, 68.9), (35.8, 14.4) | 5.53 above, 5.52 below | 0.5 past the left edge, 0.5 past the right edge. These are no holes but three M3 nuts on the back, 4 mm high. Seen from the back. The screen is on the other side |
<!-- models:end -->

A line below without a source number is the wiki's own advice, or follows from the figures.

## M10 or K10

| What | K10 | M10 |
|---|---|---|
| Inside | ESP32-S3, 8 MB PSRAM [2] | RK3308 with four slow cores, 512 MB, Linux; a second chip for the pins [3] |
| Price | **a third of the M10's** | |
| Programmed in | blocks (Mind+), Arduino, PlatformIO, MicroPython [1] | **Python,** in the browser with Jupyter, or by SSH, VS Code and Mind+ [4] |
| Screen | 240 x 320; its figures name no touch | 240 x 320, **touch** |
| Sees and hears | camera of 2 megapixels, two microphones, speaker | one microphone, a buzzer. A USB camera can be added |
| Feels | acceleration, light, temperature, humidity | acceleration, turning, light |
| Starts | at once | like a computer: first Linux, then your program |
| Runs from | USB-C, or 3 to 6 V at a plug: one lithium cell or three dry ones [2] | **only USB-C, 5 V 2 A** [3]: a power bank |

**Take the K10** for a class that moves things, sees faces or gives spoken commands, and for a robot. **Take the M10** for lessons in real Python, for data that a class collects and looks at in the browser, and where a pupil's own library is needed.
For a robot with maps and ROS 2 take neither, but a [Raspberry Pi 5](../computers/raspberry-pi.md).

## What works without a network

- **K10, on the board itself:** finding and knowing faces, cats and dogs, QR codes, movement, and set commands after a wake-up phrase [5]. A command needs two syllables: "Go" is never heard [6].
- **K10, only with Wi-Fi and a service behind it:** a talk with a language model [5]. That means an account with somebody, and voices of children on a stranger's computer: [what a robot may record](../../guides/what-a-robot-may-record-in-a-home.md).
- **Writing programs:** the M10 brings its tools and a small server for data with it [4], and makes a Wi-Fi of its own, so a class with it needs no internet. For the K10, Mind+ runs on each PC. Its "offline mode" [6] only means that the program is loaded onto the board, not that it works without internet: load the package for the K10 before the lesson and try it with the network off.
- **Teach it something new:** lightweight networks of your own can be put on the K10, trained elsewhere [5].

## ROS 2?

- **M10: not in a useful way.** 512 MB are too little for ROS 2 with a map or a camera, its system is Debian 12 since version 0.5.0 [7] and not the Ubuntu of the ready packages, and we found nobody who runs it. Let it send its values over MQTT or a plain socket to a computer that has ROS 2.
- **K10:** its chip can be a [micro-ROS](../../software/firmware/micro-ros.md) node. We found no ready example with its screen, which already needs much of the memory [6].

## Make a robot of it

The pins are gold strips at the lower edge, as on a micro:bit. They need a board with a slot.

| Board | Motors | Battery | For |
|---|---|---|---|
| **Multi Function Expansion Board** | four, and six servos | **holds and charges an 18650 cell** | a driving K10. The maker names no motor current, so small gear motors only |
| Motor Driver Carrier Board | two with 3 A | 6 to 12 V from outside | an M10 on wheels: it feeds the M10 too |
| micro:Driver | four with 1.5 A, eight servos | 3.5 to 5.5 V from outside | many servos over two pins |
| IO Extender | four servos | 5 V by USB-C | sensors on a table. Its servo plugs work only with the K10 [8] |

- **An M10 must get its power through its own USB-C plug,** also on these boards: with the cable that comes with the carrier board. Buy the edition of the expansion board for the M10, or that cable is missing.
- **Servos on the Multi Function board** get the voltage of the cell, 3.0 to 4.2 V. Most small servos are made for 4.8 V and are weak on it.
- **Two lithium cells in a row** are too much for the micro:Driver, and three when full (12.6 V) for the carrier board.
- **Gravity plugs, not Grove:** [the wires lie in another order](../communication/sensor-plug.md).

## Traps

- **The K10 restarts by itself** when a program draws on the screen inside an event or a second task. Store the value there and draw in the main program [6]. A bad memory card does the same together with the AI blocks [6].
- **"Hi" and "Go" are too short** for its ears [6].
- **The camera of the K10 stops** when a program switches it between tasks again and again. Switch once at the start [6].
- **In the Arduino IDE the screen stays black** when a second TFT_eSPI library is installed. Remove that one [6].
- **A K10 does not find the Wi-Fi of an M10** before version 0.3.7 of the M10's system, and only with WPA2 [6].
- **Old lessons for the M10** were written for Debian 10 and an older Python. Version 0.5.0 brought Debian 12 and Python 3.12, and needs a new program to load it [7]. Take the same version for the whole class, and try your lessons on it first.
- **No case, no lid.** The back is open, with bare contacts. Cases are cheap extras: get them for children.

## Alternatives

- **micro:bit V2:** cheaper than a K10, more lessons than for any other board, no camera, and 25 lights for a screen: [boards for school](../../applications/education.md).
- [Boards with two microphones](waveshare-esp32-s3-touch-lcd-1-54.md): for a talking desk pet, half the size, with a battery.
- [Watcher and reTerminal](seeed-watcher-reterminal.md): a finished head or a large panel.
- [Smart cameras](../sensors/smart-camera.md): an eye for a board that is there already, such as DFRobot's HUSKYLENS 2.

## Sources

1. [UNIHIKER wiki: K10](https://www.unihiker.com/wiki/K10/), accessed 2026-12-29
2. [UNIHIKER wiki: K10, figures](https://www.unihiker.com/wiki/K10/HardwareReference/hardwarereference_specs/), accessed 2026-12-29
3. [UNIHIKER wiki: M10, figures](https://www.unihiker.com/wiki/HardwareReference/hardware_reference_specification/), accessed 2026-12-29
4. [DFRobot: UNIHIKER M10](https://www.dfrobot.com/product-2691.html), accessed 2026-12-29
5. [DFRobot: UNIHIKER K10](https://www.dfrobot.com/product-2904.html), accessed 2026-12-29
6. [UNIHIKER wiki: K10, questions](https://www.unihiker.com/wiki/K10/faq/), accessed 2026-12-29
7. [UNIHIKER wiki: M10, versions of its system](https://www.unihiker.com/wiki/SystemAndConfiguration/UnihikerOS/unihiker_os_image/), accessed 2026-12-29
8. [DFRobot wiki: IO Extender](https://wiki.dfrobot.com/dfr1231), accessed 2026-12-29
