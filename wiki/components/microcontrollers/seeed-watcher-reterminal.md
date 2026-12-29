---
type: part
name: Seeed SenseCAP Watcher, Indicator and reTerminal
summary: "Finished screens with a processor inside: the round Watcher with camera, ear and voice as the head of a robot, the reTerminal D1001 and the Indicator as touch panels, e-paper signs, and the older reTerminals with a Raspberry Pi. Which firmware needs an account, how few wires lead out of a Watcher, and what to save before you flash it."
tags: [faces-screens, voice, esp32, ready-made]
keywords: [sensecap, sensecap-watcher, watcher, w1-a, w1-b, xiaozhi, sensecraft, muse, himax, hx6538, wiseeye2, ov5647, reterminal, reterminal-d1001, reterminal-dm, reterminal-e1001, e1002, e1003, e1004, reterminal-sticky, sensecap-indicator, esp32-s3, esp32-p4, hiwonder, wonderllm, rp2040, cm4, hmi, touch-panel, control-panel, e-paper, epaper, robot-head, robot-face, seeed]
kind: board-with-screen
alternatives: [waveshare-esp32-s3-touch-lcd-1-54, screen, smart-camera]
evidence: researched
last_verified: 2026-12-29
---

# Seeed SenseCAP Watcher, Indicator and reTerminal

Screens that come finished: case, processor, Wi-Fi and mostly a battery. You save the wiring and the printing of a head or a panel, and get fewer free pins for it.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Screen (in) | Pixels | Axes | Cores | Clock (MHz) | Memory (KB) | Flash (KB) | PSRAM (MB) | Logic (V) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SenseCAP Watcher W1-A, clear (113991315) | Seeed Studio | 1.45 | 412 × 412 | — | 2 | 240 | — | 32,768 | 8 | 3.3 | 5 | — | 69 × 65 × 20 | USB C, I2C, Grove, GPIO, Wi-Fi, bluetooth | [$54.90](https://www.seeedstudio.com/SenseCAP-Watcher-W1-A-p-5979.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/watcher_hardware_overview/) | The edition for seeing, not for chatting with xiaozhi. Its cell of 400 mAh is only a reserve |
| SenseCAP Watcher W1-B, white (113991275) | Seeed Studio | 1.45 | 412 × 412 | — | 2 | 240 | — | 32,768 | 8 | 3.3 | 5 | — | 69 × 65 × 20 | USB C, I2C, Grove, GPIO, Wi-Fi, bluetooth | [$49.90](https://www.seeedstudio.com/SenseCAP-Watcher-W1-B-p-5980.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/watcher_hardware_overview/) | On sale, 9 % off the list price |
| SenseCAP Watcher for XiaoZhi (100051523) | Seeed Studio | 1.45 | 412 × 412 | — | 2 | 240 | — | 32,768 | 8 | 3.3 | 5 | — | 69 × 65 × 20 | USB C, I2C, Grove, GPIO, Wi-Fi, bluetooth | [$54.90](https://www.seeedstudio.com/SenseCAP-Watcher-XIAOZHI-EN-p-6532.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/watcher_hardware_overview/) | Clear case. Not for the SenseCraft app; it is bound to an account on Seeed's website |
| reTerminal D1001 (100058144) | Seeed Studio | 8 | 800 × 1280 | 6 | 2 | 400 | — | 32,768 | 32 | — | 5 | — | — | USB C, Wi-Fi, bluetooth, zigbee, thread | [$84.90](https://www.seeedstudio.com/reTerminal-D1001-p-6729.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/getting_started_with_reterminal_d1001/) | ESP32-P4 with an ESP32-C6 for the radio. Cell of 2,500 mAh. Two versions, V1.0 and since week 48 of 2026 V2.0, that need different firmware |
| SenseCAP Indicator D1 (114993068) | Seeed Studio | 3.95 | 480 × 480 | — | 2 | 240 | — | 8,192 | — | — | 5 | — | — | USB C, Grove, I2C, analog, Wi-Fi, bluetooth | [$49](https://www.seeedstudio.com/SenseCAP-Indicator-D1-p-5643.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/SenseCAP_Indicator_Dive_into_the_Hardware/) | ESP32-S3 for the screen, RP2040 for the Grove plugs. No battery, no microphone and no loudspeaker, only a buzzer. The dearer D1S, D1L and D1Pro add air sensors or LoRa |
| reTerminal E1001 (100073581) | Seeed Studio | 7.5 | 800 × 480 | — | 2 | — | — | 32,768 | 8 | — | 5 | — | 176 × 120 × 17 | USB C, UART, I2C, GPIO, Wi-Fi, bluetooth | [$79](https://www.seeedstudio.com/reTerminal-E1001-p-6534.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/getting_started_with_reterminal_e1001/) | 2 to 5 s for a new picture, so never a face. Up to 3 months on 2,000 mAh with a new picture every 6 hours. No touch. Without its stand 17 mm thick |
| WonderLLM, ESP32-S3 | Hiwonder | 2 | — | — | 2 | 240 | 512 | — | — | — | 5 | 46 | 60 × 54 × 22 | USB C, I2C, Wi-Fi, bluetooth | [$39.99](https://www.hiwonder.com/products/wonderllm), 2026-12-29 | [2026-12-29](https://docs.hiwonder.com/projects/WonderLLM/en/latest/docs/1.%20Basic_Course.html) | Hiwonder names 8 and 16 MB for the memory and for the flash, on two of its pages. A second chip, the CI1302, waits for the wake word. More than 5 V may destroy it |
| WonderLLM, ESP32-P4 with ESP32-C5 | Hiwonder | 2 | — | — | 2 | 400 | 768 | 16,384 | 32 | — | 5 | 46 | 60 × 54 × 22 | USB C, I2C, Wi-Fi, bluetooth | [$59.99](https://www.hiwonder.com/products/wonderllm-esp32), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/wonderllm-esp32) | Its program is not open, says the maker, who gives only lessons and the way to talk to it |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| reTerminal D1001 (100058144) | [STEP](https://files.seeedstudio.com/wiki/reTerminal_d10xx/res/D1001_asm.stp) |
| reTerminal E1001 (100073581) | [STEP](https://files.seeedstudio.com/wiki/reterminal_e10xx/res/reTerminal_E1001_E1002_3D.stp), its case, for the E1002 too |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures.

## Which one

| You want | Take | Know before |
|---|---|---|
| **A head that sees, hears and talks** | **Watcher for XiaoZhi** | one microphone and no echo cancellation: it cannot listen while it speaks |
| The same for less, on a board of Hiwonder's | [WonderLLM](#hiwonders-wonderllm) | a camera of 123°, a 2-inch screen, 46 g. As it comes it wants an account at xiaozhi.me |
| An eye that reports what it sees to a robot | Watcher W1-B | the free plan of its service is thin: [below](#which-firmware) |
| Only a talking face | a [board with two microphones](waveshare-esp32-s3-touch-lcd-1-54.md) | a third of the price, and it takes its own voice out |
| **A large face, or a panel with camera and voice** | **reTerminal D1001** | you write the program. xiaozhi has no build for it [5] |
| Buttons and values on the robot or on the wall | Indicator D1 | always on a cable: no battery |
| A sign that says "charging" or shows a QR code | reTerminal E1001 | 2 to 5 s for each new picture [8] |
| A screen for a robot that has a Raspberry Pi or a Jetson | none of these: [a plain touch screen](../displays-audio/screen.md) | the computer is there already |

## The Watcher as a head

- **Inside:** an ESP32-S3 runs the screen, the sound and Wi-Fi. A second chip, the Himax HX6538, looks through the camera and runs one small network, like the [Grove Vision AI V2](../sensors/smart-camera.md). The camera sees 120° wide, with its focus fixed at 3 m [1].
- **Mounting:** 69 x 65 x 20 mm. A foot and an adapter for the 1/4-inch thread of a tripod are in the box, so a pan-tilt bracket for small cameras holds it. Seeed gives the [shell as a STEP file](https://github.com/Seeed-Studio/OSHW-SenseCAP-Watcher/tree/main/Hardware), to draw a neck or ears round it.
- **Power:** 5 V by USB, or on the row of holes at the back. That pin is only an input [2]. **5 V at the back runs it but does not charge the cell:** in the circuit diagram the charger hangs on the USB plugs alone [3]. The cell of 400 mAh bridges a short gap, no more.
  Seeed warns that more than 5 V can burn it [1].
- **Few wires lead out.** The row at the back has ground, 5 V in, 3.3 V out, I2C, and **two free pins,** GPIO19 and 20 [3]. That is enough for the signals of two hobby servos, or for a serial line to the board that drives the body. Take the serial line: then the head may hang without the wheels running on.
  The servos get [their own supply](../power/voltage-converter.md).
- **The Grove plug is on the same I2C bus as the Watcher's own chips.** The addresses 0x14, 0x18 and 0x21 are taken [3][5]. Seeed's Grove motor driver starts at 0x14 too: change its address on another board first. And the plug has power only after the program turns it on, on pin P16 of the port chip [3].

## Which firmware

| Firmware | Account | Where the thinking runs | For a robot |
|---|---|---|---|
| **SenseCraft,** on the W1-A and W1-B | yes, in Seeed's app | the small network on the device, the rest in Seeed's cloud: free are one picture every 15 minutes and 200 answers a month; more is paid by the request. Or on a PC of your own with an RTX 2070 or an Apple M1 [4] | when it sees what you asked for, it sends JSON with 115,200 baud. The boxes around things were not in it yet in version 1.1 [2] |
| **[xiaozhi](../../software/firmware/xiaozhi-esp32.md),** on the edition of that name | yes, bound with six digits on Seeed's website [6] | on a server, or [on your own](../../guides/choose-voice-firmware.md) after a build of your own | the model calls tools on the device (MCP), such as a sensor on the Grove plug |
| Muse, by Meta, to flash yourself | yes, in the Muse app, with a token [7] | in their cloud | hold the wheel and speak; the answer comes as text on the screen [7] |
| Your own | no | as you like | Seeed's SDK is Apache-2.0 [9], and xiaozhi's code for this device is MIT [5] |

- **Seeed sells the editions as two products** and says that the one for seeing does not run the xiaozhi firmware. The hardware table is the same, and xiaozhi's own build names the case "shipped with the SenseCAP firmware" [5]. It is a way for people who can undo it.
- **Before the first flash save the factory data.** One area of the memory holds the identity of your Watcher. Without it the SenseCraft app never knows it again. Take the command from Seeed's page for Muse [7]: it reads slowly, because the Watcher's USB chip spoils data at high speed, and that page also says how to put the data back. The one in xiaozhi's page [5] reads at 2,000,000 baud.
  Read twice and compare the two files before you flash. Of the two serial ports the second is the right one. Never choose "erase flash".
- **How open is it?** The firmware, the circuit diagram and the shape of the shell are published. Files of the circuit board itself we did not find.
- **Open faults in xiaozhi on 2026-12-29:** echo cancellation is asked for since December 2025 and not there, though the sound chip has the second input for it; the face does not fill the round screen, and the change that mends it waits since June 2026 [10].

**A camera and a microphone in a home** need a word with the people there: [what a robot may record](../../guides/what-a-robot-may-record-in-a-home.md).

## Hiwonder's WonderLLM

A square face of 60 x 54 x 22 mm with camera, microphone, loudspeaker and touch screen, that Hiwonder puts on its small dogs and cars. A second chip, the CI1302, waits for the wake word "Hello Hiwonder" [16].

- **Two of them look alike.** The one with the ESP32-S3 comes with the code of all its functions; that of the one with the ESP32-P4 is not open, says the maker, and only the way to talk to it is given [16]. The second sees far more by itself: [compared](../sensors/esp32-camera.md).
- **To talk freely it needs a network and an account:** as it comes the one with the ESP32-S3 is bound with six digits at xiaozhi.me [16], like the Watcher for XiaoZhi. For the P4 the shop names XiaoZhi in a picture and "WonderHUB" in its text: ask which one. If it goes straight to the face when you switch it on, it is still bound to somebody else.
- **Without a network it knows fixed commands and sees colours and faces,** but only after you flash another firmware [16]. Each firmware does its own part; you change by flashing.
- **To the robot** lead four wires: 5 V, ground and I2C, on [Hiwonder's plug](../communication/sensor-plug.md#the-plugs).
- **More than 5 V may destroy it** [16].

## The panels

- **reTerminal D1001:** an ESP32-P4 with 32 MB of extra memory, 8-inch touch, a 2-megapixel camera, two microphones with a chip for the echo, a motion sensor, 2,500 mAh. Good for eyes that fill a head, or for a map with a stop-the-task button. 250 cd/m² is for indoors [11].
  - **Look at the label first.** Devices of week 48 of 2026 and later are V2.0. Firmware for V1.0 does not run on them, nor the other way round, and they want ESP-IDF 5.5.3 or newer [11].
  - **How does it talk to the robot?** By Wi-Fi, Bluetooth or USB. Seeed's overview also names pins, I2C and a serial port, but its pages show no plug for them. Ask before you plan with a wire.
- **Indicator D1:** an ESP32-S3 draws, an RP2040 beside it reads the two Grove plugs, one for I2C and one for a plain or analog signal [12]. [ESPHome and LVGL](../../software/firmware/lvgl.md) run on it. Print a frame to fix it to a robot.
- **E-paper, reTerminal E1001:** at the dock or on the back of a robot, for what changes a few times an hour. Eight pins with 3.3 V, serial and I2C lead out [8], so the robot can write to it by wire. With ESPHome or Arduino it needs no account, with Seeed's own editor it does.
  The E1002 shows colours and takes 15 to 20 s, the E1003 has 10.3 inches and touch, the E1004 13.3 inches [13].

A touch button on any of them may end a task. It is never the [emergency stop](../power/emergency-stop.md).

## reTerminal with a Raspberry Pi inside

Both have a Compute Module 4, the slower processor of the Raspberry Pi 4.

| Device | Sold on 2026-12-29 | Makes sense |
|---|---|---|
| **reTerminal,** 5 inches | with 8 GB. The one with 4 GB is discontinued [14] | hardly: it costs nearly three times as much as a [Raspberry Pi 5](../computers/raspberry-pi.md) with 4 GB and the 5-inch touch screen of Raspberry Pi |
| **reTerminal DM,** 10.1 inches | with 4 GB. The one with 8 GB is discontinued [15] | as the panel of a cart in a factory: front IP65, CAN, RS485, four inputs and four outputs, 9 W at most [15]. Not as the brain that also maps |

The DM takes 12 to 24 V [15]. A full 24 V pack has more, 25.2 to 29.2 V, and an empty 12 V one less. Give it a [converter](../power/voltage-converter.md).

## Alternatives

- [Waveshare's cube with a 1.54-inch screen](waveshare-esp32-s3-touch-lcd-1-54.md), and [more boards for a small talking robot](../../guides/choose-a-desk-pet-board-and-parts.md).
- [Stack-chan](../../robots/stack-chan.md): a head that turns by itself, sold ready.
- [reCamera Gimbal](../sensors/smart-camera.md): when the head must look around and find things, without a face.

## Sources

1. [Seeed Studio wiki: Watcher, hardware](https://wiki.seeedstudio.com/watcher_hardware_overview/), accessed 2026-12-29
2. [Seeed Studio wiki: Watcher, serial output](https://wiki.seeedstudio.com/uart_output/), accessed 2026-12-29
3. [Seeed Studio: circuit diagram of the Watcher, pages 4 and 10](https://github.com/Seeed-Studio/OSHW-SenseCAP-Watcher/blob/main/Hardware/SenseCAP_Watcher_v1.0_SCH.pdf), accessed 2026-12-29
4. Seeed Studio wiki: [plans and prices](https://wiki.seeedstudio.com/watcher_price/) and [the service on your own PC](https://wiki.seeedstudio.com/watcher_local_deploy/), accessed 2026-12-29
5. [xiaozhi-esp32: the board folder of the Watcher](https://github.com/78/xiaozhi-esp32/tree/main/main/boards/sensecap-watcher) and [the list of boards](https://github.com/78/xiaozhi-esp32/blob/main/main/Kconfig.projbuild), accessed 2026-12-29
6. [Seeed Studio wiki: control panel of the Watcher with xiaozhi](https://wiki.seeedstudio.com/watcher_web_control_panel/), accessed 2026-12-29
7. [Seeed Studio wiki: Watcher for Muse](https://wiki.seeedstudio.com/sensecap_watcher_for_muse/), accessed 2026-12-29
8. [Seeed Studio wiki: reTerminal E1001](https://wiki.seeedstudio.com/getting_started_with_reterminal_e1001/) and [its shop page](https://www.seeedstudio.com/reTerminal-E1001-p-6534.html), accessed 2026-12-29
9. [Seeed Studio: SDK of the Watcher](https://github.com/Seeed-Studio/SenseCAP-Watcher-Firmware), accessed 2026-12-29
10. xiaozhi-esp32: [request 1579](https://github.com/78/xiaozhi-esp32/issues/1579) and [change 2038](https://github.com/78/xiaozhi-esp32/pull/2038), accessed 2026-12-29
11. [Seeed Studio wiki: reTerminal D1001](https://wiki.seeedstudio.com/getting_started_with_reterminal_d1001/), accessed 2026-12-29
12. [Seeed Studio wiki: hardware of the Indicator](https://wiki.seeedstudio.com/SenseCAP_Indicator_Dive_into_the_Hardware/), accessed 2026-12-29
13. [Seeed Studio: reTerminal E1003, with a table of the four](https://www.seeedstudio.com/reTerminal-E1003-p-6731.html), accessed 2026-12-29
14. Seeed Studio: reTerminal [with 8 GB](https://www.seeedstudio.com/reTerminal-CM4108032-p-5712.html) and [with 4 GB](https://www.seeedstudio.com/ReTerminal-with-CM4-p-4904.html), accessed 2026-12-29
15. Seeed Studio: reTerminal DM [with 4 GB](https://www.seeedstudio.com/reTerminal-DM-CM4104032-p-5898.html) and [with 8 GB](https://www.seeedstudio.com/reTerminal-DM-p-5616.html), accessed 2026-12-29
16. Hiwonder: [lessons of the WonderLLM](https://docs.hiwonder.com/projects/WonderLLM/en/latest/docs/1.%20Basic_Course.html), and its shop pages with [ESP32-S3](https://www.hiwonder.com/products/wonderllm) and [with ESP32-P4](https://www.hiwonder.com/products/wonderllm-esp32), accessed 2026-12-29
