---
type: part
name: Microphones, loudspeakers and amplifiers
summary: "The parts with which a robot hears and speaks: single I2S and USB microphones, the ReSpeaker arrays compared by chip, direction and echo cancellation, a ring of six and a speakerphone for meetings, small loudspeakers and an I2S amplifier. How to wire them, and which ones bear only 3.3 V."
tags: [voice, esp32, raspberry-pi, jetson, edge-ai]
keywords: [microphone, microphone-array, mems, i2s, sph0645, ics-43434, respeaker, respeaker-lite, respeaker-flex, respeaker-44mm, xvf3800, xvf3000, xu316, xmos, far-field, direction-of-arrival, beamforming, echo-cancellation, aec, wake-word, speaker, loudspeaker, amplifier, max98357a, class-d, usb-audio, speakerphone, jabra, dfu, dfplayer, mp3, offline-voice, voice-commands, sen0539, dfr0299, dfrobot, es7210, yahboom, ci1302, chipintelli, hiwonder, wonderecho]
kind: [speaker, microphone]
alternatives: [waveshare-esp32-s3-touch-lcd-1-54, screen]
evidence: researched
last_verified: 2026-12-29
---

# Microphones, loudspeakers and amplifiers

Which microphones for your robot, what "5 m" is worth, where they go and how the robot does not hear itself: [Choose ears for a robot](../../guides/choose-ears-for-a-robot.md).
The software that understands and speaks: [Give a robot a voice](../../guides/give-a-robot-a-voice.md) on a Raspberry Pi, Jetson or PC, and [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md) on a microcontroller.
This page is about the parts.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Speaker**

| Model | Maker | Logic (V) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| I2S amplifier, MAX98357A (3006) | Adafruit | 3.3-5 | 3.2 | 2.7-5.5 | — | 19.4 × 17.8 × 3 | I2S, screw terminal | [$5.95](https://www.adafruit.com/product/3006), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3006) | 3.2 W into 4 Ω at 5 V with 10 % distortion, 1.8 W into 8 Ω. No loudspeaker under 4 Ω, and neither of its wires to ground |
| Enclosed speaker, 3 W, 4 Ω (3351) | Adafruit | — | 3 | — | 26.4 | 70 × 30 × 17 | JST PH | [$3.95](https://www.adafruit.com/product/3351), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3351) | Out of stock on 2026-12-25. Needs an amplifier |
| Mini USB stereo speaker (3369) | Adafruit | — | 4 | 5 | 73.6 | 84 × 43 × 32 | USB | [$12.50](https://www.adafruit.com/product/3369), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3369) | Two loudspeakers of 2 W. The amplifier is inside |
| Mono Enclosed Speaker, 4 Ω, 5 W (114993346) | Seeed Studio | — | 5 | — | — | 50 × 45 × 22 | — | [$2](https://www.seeedstudio.com/Mono-Enclosed-Speaker-4R-5W-p-5931.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/Mono-Enclosed-Speaker-4R-5W-p-5931.html) | Up to 10 % distortion. The maker names it for the ReSpeaker Lite; the newer arrays ask for the same 4 Ω and 5 W, so compare the plug first |
| DFPlayer Mini (DFR0299) | DFRobot | — | — | 3.2-5 | — | 20 × 20 | UART, GPIO | [$5.90](https://www.dfrobot.com/product-1121.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0299) | Cards up to 32 GB, FAT16 or FAT32. Its signals are 3.3 V: from a 5 V board put 1 kΩ into the line to its RX, says the maker. Not for speech that is made on the way |

**Microphone**

| Model | Maker | Range (m) | Logic (V) | Power (W) | Supply (V) | Channels | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I2S microphone, SPH0645LM4H (3421) | Adafruit | — | 1.6-3.6 | — | 1.6-3.6 | 1 | 0.4 | 16.7 × 12.7 × 1.8 | I2S | [$6.95](https://www.adafruit.com/product/3421), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3421) | Never 5 V. It hears through the hole in its underside. Two can share the wires as left and right |
| Mini USB microphone (3367) | Adafruit | — | — | — | — | — | 2.2 | 22.2 × 18.3 × 7 | USB | [$5.95](https://www.adafruit.com/product/3367), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3367) | Nothing in it removes noise or the robot's own voice |
| ReSpeaker 2-Mics Pi HAT V2.0 | Seeed Studio | 3 | — | — | — | 2 | — | 65 × 30 × 15 | I2S, I2C, SPI | [$11.61](https://www.seeedstudio.com/ReSpeaker-2-Mics-Pi-HAT.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_2_mics_pi_hat_raspberry_v2/) | Reduced from $12.90. 3 m is the maker's claim. The board removes neither echo nor noise: the Pi's own processor must. V2.0 has the chip TLV320AIC3104 and needs only an overlay; older ones have the WM8960. On a Pi 5, kernel 6.18.50 broke it for one user |
| ReSpeaker Lite | Seeed Studio | 3 | — | — | 5 | 2 | — | 86 × 35 | USB C, I2S | [$22.41](https://www.seeedstudio.com/ReSpeaker-Lite-p-5928.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/reSpeaker_usb_v3/) | Reduced from $24.90. Chip XU316, 16 kHz. 3 m is the maker's claim. Tells no direction. Comes with the USB firmware. Loudspeaker of 5 W and 4 Ω on its own plug |
| ReSpeaker Lite with XIAO ESP32S3 | Seeed Studio | 3 | — | — | 5 | 2 | — | 86 × 35 | USB C, I2S, Wi-Fi, bluetooth | [$29.90](https://www.seeedstudio.com/ReSpeaker-Lite-Voice-Assistant-Kit-p-5929.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/xiao_respeaker/) | Comes with the I2S firmware, so a computer sees no sound card. Needs a steady 5 V, not a bare lithium cell. The box with loudspeaker and case is another product |
| ReSpeaker XVF3800 | Seeed Studio | 5 | — | — | 5 | 4 | — | Ø100 × 9 | USB C, I2S, I2C | [$54.90](https://www.seeedstudio.com/ReSpeaker-XVF3800-USB-Mic-Array-p-6488.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_xvf3800_introduction/) | 5 m is the maker's claim. Microphones 66 mm apart. Comes with the USB firmware. With case (Ø108 x 18 mm by its CAD file) it cost $53.91 on the same day. The size is from the maker's drawing and picture; the shop's text mixes up the two |
| ReSpeaker XVF3800 with XIAO ESP32S3 | Seeed Studio | 5 | — | — | 5 | 4 | — | Ø100 × 9 | USB C, I2S, I2C, Wi-Fi, bluetooth | [$60.90](https://www.seeedstudio.com/ReSpeaker-XVF3800-4-Mic-Array-With-XIAO-ESP32S3-p-6489.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_xvf3800_xiao_getting_started/) | Comes with the I2S firmware, so a computer sees no sound card until the USB one is flashed. $64.90 with case. One user who soldered the ESP32 on himself had power drop-outs, and none with two finished boards |
| ReSpeaker XVF3800 44mm | Seeed Studio | 5 | — | — | 5 | 4 | 22.3 | 72 × 71.5 × 11 | USB C, I2S, I2C | [$57.90](https://www.seeedstudio.com/reSpeaker-XMOS-XVF3800-4-Mics-Array-44mm-p-7086.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_44mm_introduction/) | Came out on 2026-12-28 with firmware 1.0.0, and only a 48 kHz image for USB. 5 m is the maker's claim. $62.90 with case; only the cased ones take the maker's base with loudspeaker and battery |
| ReSpeaker XVF3800 44mm with XIAO ESP32S3 Plus | Seeed Studio | 5 | — | — | 5 | 4 | — | 77.5 × 71.5 × 11 | USB C, I2S, I2C, Wi-Fi, bluetooth | [$63.90](https://www.seeedstudio.com/reSpeaker-XMOS-XVF3800-4-Mics-Array-44mm-With-XIAO-ESP32S3-Plus-p-7088.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_44mm_xiao_getting_started/) | Comes with the I2S firmware. $67.90 with case |
| ReSpeaker Flex XVF3800 Circular-4 | Seeed Studio | 5 | — | — | 5 | 4 | — | — | USB C, USB, I2S, I2C | [$54.90](https://www.seeedstudio.com/reSpeaker-Flex-XVF3800-Circular-4-p-6737.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_flex_introduction/) | Core board 70.5 x 52.2 mm and a ring of Ø72.5 mm, by the maker's drawings, with a flat cable of 20 cm. Hears all round, microphones 44 mm apart. Comes with the USB firmware. Runs on 5 V, or on 12 V at a plug of its own; no other voltage is named. Drives 10 W into 4 Ω. 5 m is the maker's claim |
| ReSpeaker Flex XVF3800 Circular-4 with XIAO ESP32S3 | Seeed Studio | 5 | — | — | 5 | 4 | — | — | USB C, USB, I2S, I2C, Wi-Fi, bluetooth | [$60.90](https://www.seeedstudio.com/reSpeaker-Flex-XVF3800-Circular-4-with-XIAO-ESP32S3-p-6739.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_flex_xiao_introduction/) | Comes with the I2S firmware, so a computer sees no sound card until the USB one is flashed. Otherwise as without the ESP32 |
| ReSpeaker Flex XVF3800 Linear-4 | Seeed Studio | 5 | — | — | 5 | 4 | — | — | USB C, USB, I2S, I2C | [$54.90](https://www.seeedstudio.com/reSpeaker-Flex-XVF3800-Linear-4-p-6738.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_flex_introduction/) | Core board 70.5 x 52.2 mm and a bar of 110 x 11 mm, by the maker's drawings, with a flat cable of 20 cm. Hears a half circle, microphones 33 mm apart. Comes with the USB firmware. Runs on 5 V, or on 12 V at a plug of its own; no other voltage is named. Drives 10 W into 4 Ω. 5 m is the maker's claim |
| ReSpeaker Flex XVF3800 Linear-4 with XIAO ESP32S3 | Seeed Studio | 5 | — | — | 5 | 4 | — | — | USB C, USB, I2S, I2C, Wi-Fi, bluetooth | [$54.81](https://www.seeedstudio.com/reSpeaker-Flex-XVF3800-Linear-4-with-XIAO-ESP32S3-p-6736.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_flex_xiao_introduction/) | Reduced from $60.90. Comes with the I2S firmware, so a computer sees no sound card until the USB one is flashed. Otherwise as without the ESP32 |
| ReSpeaker USB Mic Array, XVF3000, with case | Seeed Studio | 5 | — | 0.9 | 5 | 4 | 43.6 | — | USB | [$69](https://www.seeedstudio.com/ReSpeaker-USB-Mic-Array-p-4247.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/respeaker_mic_array_v3.0/) | Dearer than the newer XVF3800, and the maker itself points to that one; only the German warehouse had it for $48.30. 77 mm across. USB only, by a micro-USB plug, 16 kHz. v2.0, v3.0 and v3.2 differ in the sound chip and in a filter. A bare board cost $64 |
| 6-Microphone Far-Field Array Module | Hiwonder | 6 | — | 0.25 | 5 | 6 | — | — | USB | [$89.99](https://www.hiwonder.com/products/6-microphone), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/6-microphone) | 6 m and 1° are the maker's claims. The angle belongs to its wake word and comes over a serial line. No loudspeaker plug on it: with a USB sound card and a loudspeaker it costs $105.99. For the maker's own robots, with ROS source code |
| Speak2 40 UC (2740-209) | Jabra | 2.3 | — | — | — | 4 | 245 | Ø120 × 33 | USB, USB C | [$177](https://www.cdw.com/product/jabra-speak2-40-uc-speakerphone-usb-a-usb-c/7382101), 2026-12-29 | [2026-12-29](https://www.jabra.com/en-apac/business/speakerphones/jabra-speak-series/jabra-speak2-40/buy) | 2.3 m is the maker's own figure for the microphones. CDW had reduced it from $254 and had none in stock: on back order. IP64. Tells no direction. Jabra's own shop showed it as sold out, without a price. Its programs are for Windows and Mac; Linux is not named |
| Offline voice recognition module (SEN0539-EN) | DFRobot | — | — | — | 3.3-5 | — | — | 49 × 32 | Gravity, I2C, UART | [$16.90](https://www.dfrobot.com/product-2665.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0539-en) | 121 English commands are built in, 17 more in any language can be taught by saying each three times. It gives a number, not text. Two microphones. Up to 370 mA. Address 0x64 |
| Voice interaction module, CI1302 | Yahboom | 1-5 | — | — | 5 | — | 10 | 48.1 × 24.1 × 14.3 | I2C, UART, USB C, JST PH | [$19](https://www.yahboom.store/products/voice_module_asr-tts), 2026-12-29 | [2026-12-29](https://github.com/YahboomTechnology/Voice_Module_ASR-TTS) | 5 m in a quiet room, 1 m in a noisy one, says the maker. One microphone. It gives a number, not text. A wake word and 8 commands can be taught by voice, any others only on the chip maker's website, with an account. More than 5 V destroys it |
| WonderEcho | Hiwonder | 1-5 | — | — | 5 | — | 10 | 48 × 24 × 10.5 | I2C, USB C | [$23.99](https://www.hiwonder.com/products/wonderecho), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/wonderecho) | The same chip, the CI1302, as in Yahboom's cheaper module, with only I2C to your board. 5 m in a quiet room, 1 m in a noisy one, says the maker. More than 5 V may destroy it |

**Microcontroller board**

| Model | Maker | Cores | Clock (MHz) | Flash (KB) | PSRAM (MB) | Logic (V) | Supply (V) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ESP32-S3-AUDIO-Board-EN (32185) | Waveshare | 2 | 240 | 16,384 | 8 | 3.3 | 5 | USB, I2C, SPI, Wi-Fi, bluetooth | [$15.99](https://www.waveshare.com/esp32-s3-audio-board.htm?sku=32185), 2026-12-29 | [2026-12-29](https://docs.waveshare.com/ESP32-S3-AUDIO-Board) | Without battery; $17.99 with one. Case and loudspeaker are in the maker's text and pictures, but its part list names only the board. Sound chips ES7210 and ES8311, plugs for a screen, a camera and one lithium cell. The pins of its header belong to the screen, so motors need a board of their own |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| I2S amplifier, MAX98357A (3006) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/3006%20MAX98357/3006%20MAX98357.step) | 17.78 × 19.05 × 1.57 | 2 × Ø2.5, at (2.54, 16.51), (15.24, 16.51) | 1 above, 0 below | — |
| Enclosed speaker, 3 W, 4 Ω (3351) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/3351%20Enclosed%20Speaker%203W%204Ohm/3351%20Enclosed%20Speaker%203W%204Ohm.step), licence MIT | — | — | — | — |
| ReSpeaker Lite | [STEP](https://files.seeedstudio.com/wiki/respeakerv3/ReSpeakerLitev1.1.step) | 82.02 × 34.01 × 1.51 | 2 × Ø2.2, at (2.49, 31.58), (60.2, 2.66) | 6.83 above, 2.59 below | 1.58 past the right edge |
| ReSpeaker XVF3800 with XIAO ESP32S3 | [STEP](https://files.seeedstudio.com/wiki/respeaker_xvf3800_usb/3d/respeaker_mic_array_xvf3800_1_with-xiao-0820.stp), with the XIAO on it | 100.47 × 101.79 × 1.11 | 3 × Ø2.2, at (29.23, 76.3), (50.58, 17.8), (71.93, 76.3) | 6.74 above, 1.18 below | 1 past the left edge, 0.35 past the right edge, 1.18 past the lower edge |
| ReSpeaker XVF3800 44mm | [STEP](https://files.seeedstudio.com/wiki/reSpeaker_44mm/1.step) | 73.74 × 72.49 × 1.11 | 4 × Ø4.4, at (7.73, 50.77), (21.71, 7.73), (50.77, 64.75), (64.75, 21.71) | 9.04 above, 1.38 below | 1.23 past the right edge |
| ReSpeaker Flex XVF3800 Circular-4 | [STEP](https://files.seeedstudio.com/wiki/reSpeaker_flex/reSpeaker_xvf3800_flex_circular_260210.step) | 72.5 × 72.48 × 1.51 | 3 × Ø3.3, at (5, 36.24), (51.87, 9.18), (51.87, 63.3) | 1.39 above, 0.08 below | The board is a ring, open in the middle, 52.5 mm across |
| ReSpeaker Flex XVF3800 Linear-4 | [STEP](https://files.seeedstudio.com/wiki/reSpeaker_flex/reSpeaker_xvf3800_flex_linear.step) | 110 × 11 × 1.51 | 2 × Ø3.3, at (23.75, 5.5), (86.25, 5.5) | 1.39 above, 0.08 below | — |
| ReSpeaker USB Mic Array, XVF3000, with case | [STEP](https://files.seeedstudio.com/wiki/ReSpeaker_Mic_Array_V2/res/RESPEAKER%20MIC-3D%20v2.0.stp.zip) | 70.02 × 68.73 × 1.2 | 3 × Ø2.2, at (15.04, 22.22), (42.71, 60.79), (54.88, 22.22) | 6.5 above, 5.4 below | 1.83 past the lower edge. Seen from the side with the two pin headers |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## The arrays compared

| Array | Chip | Takes out echo and noise | Says from where | Lights |
|---|---|---|---|---|
| ReSpeaker 2-Mics Pi HAT V2.0 | none, only a sound chip [1] | no, the Pi must | no. The shop says that software can do it; Seeed's own guide to its boards says that it cannot [7] | 3 |
| ReSpeaker Lite | XMOS XU316 [8] | yes | no | 1 |
| ReSpeaker USB Mic Array | XMOS XVF3000 [9] | yes | yes | 12 |
| **ReSpeaker XVF3800** | XMOS XVF3800 [2] | yes | yes | 12 |
| ReSpeaker XVF3800 44mm | the same [10] | yes | yes | 24 |
| ReSpeaker Flex | the same, on a board of its own [11] | yes | ring: all round, bar: a half circle | only one for power |
| Hiwonder's ring of six | not named [12] | yes, says the maker | only of its wake word | — |
| Jabra Speak2 40 | not named [13] | yes | no | — |

- **With or without an ESP32?** On a computer take the array without one: it comes with the USB firmware. The versions with a [XIAO ESP32-S3](../microcontrollers/seeed-xiao.md) come with the I2S firmware and are for robots without a computer.
- **With case or without?** A case saves you the sealing of the microphone holes. In December 2026 the XVF3800 with case even cost a little less than the bare board.
- **A single microphone** is enough when the person is near and presses a button: the SPH0645LM4H on an ESP32, the mini USB microphone on a computer.
- **Only a few fixed commands, without a computer or a network:** DFRobot's module SEN0539-EN. It hears its wake word, knows 121 English commands and learns 17 sounds or words of yours, and gives your board a number [15]. No free speech and no direction. **Yahboom's module with a CI1302** does the same for a little more: over 110 commands, each with a spoken answer, and lessons for nine boards and for ROS 1 and 2. By voice it learns only a second wake word and another word for eight of its own commands. For any others you make a new program on the website of the chip's maker. It wants an account there, and Yahboom says that a Chinese phone number is needed for one; it lends one that all its customers share, in which others can change your project [18]. By its own table it hears 5 m in a quiet room and **1 m in a noisy one.** **Hiwonder's WonderEcho** is the same idea with the same chip for a few dollars more, only over I2C: take it when your board has Hiwonder's plugs. By voice it learns one more wake word and other words for four commands; for the rest the same website, with an account that Hiwonder shares among its customers [19]. We found no test of the three beside running motors.
- **Sounds from a memory card:** the DFPlayer Mini plays MP3 files at a word from a serial line [16]. It saves the memory of an Arduino; an ESP32 with an amplifier does it without.
- **An ESP32 with everything on it:** the Waveshare ESP32-S3-AUDIO-Board above, or a [board with a screen](../microcontrollers/waveshare-esp32-s3-touch-lcd-1-54.md).

## Using it

- **The loudspeaker belongs on the array,** on its plug for 4 Ω or on its 3.5 mm jack. With something in the jack the plug is silent [2]. [Why it must be there](../../guides/choose-ears-for-a-robot.md#its-own-voice).
- **Change the firmware** of a ReSpeaker with `dfu-util` over USB. Clone the whole repository first: a file saved from the browser is broken [2].
- **`SAVE_CONFIGURATION`** keeps your settings of an XVF3800 when the power is off. Update to the firmware 2.0.9 or newer first: with older ones several boards no longer showed up on USB after it ([issue 8](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/issues/8)).
- **All six channels silent on Linux?** They are muted or at zero in ALSA. Switch them on, then `sudo alsactl store` [14].
- **I2S has three wires:** bit clock, word clock and data. Microphone and amplifier can share the clocks and need a data pin each.
- **Two microphones on the same wires:** set one to left and one to right with its `SEL` pin [3].
- **The ES7210** turns up to four analog microphones into I2S, and many ESP32 boards have one, often with an input on the loudspeaker for the echo. It is set up over I2C, at 0x40 to 0x43. **Start I2S first, then set it up:** without clocks it stays silent. At 16 kHz its master clock is 4.096 MHz, and each pair of microphones has a data line of its own [17].
  Espressif has a [driver](https://components.espressif.com/components/espressif/es7210) for it, Apache-2.0.
- **The amplifier drives the loudspeaker only.** Neither of its two outputs may touch ground, and nothing under 4 Ω may hang on it [4].
- **Give the amplifier its own supply.** Adafruit asks for at least 800 mA at 5 V [4].
- **A loudspeaker needs a box.** Without one, the sound from its back cancels the low tones from its front.

## Traps

- **More than 5 V kills Yahboom's module** [18]. A 5 V converter that overshoots is enough.
- **5 V kills the SPH0645.** It bears 1.6 to 3.6 V [3].
- **The sound goes in from below.** On the SPH0645 board the hole is in the underside [3], on the ReSpeaker arrays on the side with the logo, away from the plugs [2]. Glued flat onto the shell, they are deaf.
- **The ICS-43434 is no longer made,** and the SPH0645 takes its place [5]. Many guides still name the old one.
- **Two HATs under one name:** old 2-Mics HATs have the chip WM8960, V2.0 the TLV320AIC3104 [1]. They need different overlays. The HATs with four and six microphones are no longer sold, and
  [do not work on a Raspberry Pi 5](../../guides/choose-ears-for-a-robot.md#no-old-microphone-hats-on-a-raspberry-pi-5).
- **"3 W" at 10 % distortion** [6] sounds bad. Plan with half of it.
- **A microphone in a home is a promise.** Say in the manual when it listens and where the sound goes, and give it a switch or a light.

**No longer sold, or not for a robot:** the ReSpeaker Core v2.0, a small computer with six microphones, is gone from Seeed's shop. The ReSpeaker Clip is a recorder that people wear.

## Alternatives

- [Screens and lights](screen.md): to answer without a sound.

## Sources

1. [Seeed Studio: ReSpeaker 2-Mics Pi HAT](https://www.seeedstudio.com/ReSpeaker-2-Mics-Pi-HAT.html), accessed 2026-12-29
2. [Seeed Studio wiki: ReSpeaker XVF3800](https://wiki.seeedstudio.com/respeaker_xvf3800_introduction/), accessed 2026-12-29
3. [Adafruit: I2S microphone SPH0645LM4H](https://www.adafruit.com/product/3421), accessed 2026-12-25
4. [Adafruit: pins of the MAX98357A board](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts), accessed 2026-12-25
5. [Adafruit: I2S microphone ICS-43434](https://www.adafruit.com/product/6049), accessed 2026-12-25
6. [Adafruit: MAX98357A amplifier](https://www.adafruit.com/product/3006), accessed 2026-12-25
7. [Seeed Studio wiki: ReSpeaker product guide](https://wiki.seeedstudio.com/ReSpeaker_Product_Guide/), accessed 2026-12-29
8. [Seeed Studio wiki: ReSpeaker Lite](https://wiki.seeedstudio.com/reSpeaker_usb_v3/), accessed 2026-12-29
9. [Seeed Studio wiki: ReSpeaker Mic Array v3.0 and v3.2](https://wiki.seeedstudio.com/respeaker_mic_array_v3.0/), accessed 2026-12-29
10. [Seeed Studio wiki: ReSpeaker XVF3800 44mm](https://wiki.seeedstudio.com/respeaker_44mm_introduction/), accessed 2026-12-29
11. [Seeed Studio wiki: ReSpeaker Flex](https://wiki.seeedstudio.com/respeaker_flex_introduction/), accessed 2026-12-29
12. [Hiwonder: 6-microphone array](https://www.hiwonder.com/products/6-microphone), accessed 2026-12-29
13. [Jabra: Speak2 40, technical specifications](https://www.jabra.com/en-apac/business/speakerphones/jabra-speak-series/jabra-speak2-40/buy), accessed 2026-12-29
14. [Seeed Studio wiki: questions on the XVF3800](https://wiki.seeedstudio.com/respeaker_xvf3800_faq/), accessed 2026-12-29
15. [DFRobot: offline voice recognition module](https://www.dfrobot.com/product-2665.html), accessed 2026-12-29
16. [DFRobot wiki: DFPlayer Mini](https://wiki.dfrobot.com/dfr0299), accessed 2026-12-29
17. [ES7210 for WLED: README and code, GPL-3.0](https://github.com/phill104/ES7210-I2S-Mic-Usermod-for-WLED), accessed 2026-12-29
18. [Yahboom: voice interaction module, its lessons](https://github.com/YahboomTechnology/Voice_Module_ASR-TTS), with [its shop page](https://www.yahboom.store/products/voice_module_asr-tts), accessed 2026-12-29
19. [Hiwonder docs: WonderEcho](https://docs.hiwonder.com/projects/WonderEcho/en/latest/docs/5_Firmware_Development.html) and [its shop page](https://www.hiwonder.com/products/wonderecho), accessed 2026-12-29
