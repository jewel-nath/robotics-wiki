---
type: guide
name: Choose ears for a robot
summary: "Which microphones a robot needs so that it understands somebody across the room and not itself: one pick each for a Raspberry Pi, a Jetson and an ESP32, what a maker's \"5 m\" is worth, how to wire the loudspeaker so that echo cancellation works, where the microphones go on a robot with motors, and why the old microphone HATs do not work on a Raspberry Pi 5."
tags: [voice, raspberry-pi, jetson, esp32, ros2, edge-ai]
keywords: [microphone, microphone-array, ears, hearing, respeaker, xvf3800, xvf3000, xu316, xmos, respeaker-flex, respeaker-lite, seeed-voicecard, 4-mic, 6-mic, hat, tdm, far-field, direction-of-arrival, doa, beamforming, echo-cancellation, aec, barge-in, ego-noise, motor-noise, word-error-rate, speakerphone, jabra, audio_common, respeaker_ros, usb-audio, i2s, wake-word]
question: Which microphones should my robot have, and how do I stop it from hearing itself?
options: [microphone-speaker, "ReSpeaker XVF3800 on USB", "ReSpeaker Flex on USB", "ReSpeaker Lite on USB", "Waveshare ESP32-S3-AUDIO-Board", "a speakerphone for meetings", "a button and one microphone"]
recommendation: "An array on USB with echo cancellation inside, and the robot's loudspeaker on that array: the ReSpeaker XVF3800 for a Raspberry Pi, the ReSpeaker Flex for a Jetson in a larger body. For an ESP32 the Waveshare ESP32-S3-AUDIO-Board. No microphone HAT with four or six microphones on a Raspberry Pi 5."
evidence: researched
last_verified: 2026-12-29
---

# Choose ears for a robot

For a robot that people talk to. Hearing is harder than speaking: the person stands far away, the motors are near, and the robot's own voice is the loudest of all.

## Short answer

| The robot's computer | Take | Why | Price |
|---|---|---|---|
| **Raspberry Pi** | [ReSpeaker XVF3800](../components/displays-audio/microphone-speaker.md) on USB, with case or bare | a sound card without a driver, on every Pi. Its chip takes out echo and noise and says from where somebody speaks [1] | $53.91, $54.90 |
| **Jetson** | ReSpeaker Flex on USB: the ring if people call from all sides, the bar if they stand in front | the same chip on two boards: the microphones sit in the head, the electronics 20 cm away in the body. A plug that locks, and a 12 V input [2] | $54.90 |
| **ESP32** | Waveshare ESP32-S3-AUDIO-Board, with [ESP-SR](../software/firmware/esp-sr.md) for the echo | the cheapest one whose echo cancellation somebody has measured: in recordings the wake word over its own music went from 0 of 8 to 8 of 8, and live it woke 12 times in 13 tries [3]. One board, one room; in noise the same person would still take the ReSpeaker, but wrote so before this firmware existed [8]. No direction | $15.99 |

- **Both arrays work on a Raspberry Pi and on a Jetson.** The size of the body decides, not the computer: one round board for a small robot, two boards on a cable for a large one.
- **It only talks with somebody at the same table:** ReSpeaker Lite on USB, $22.41. It takes out echo and noise too, and tells no direction [4].
- **A demo in a loud hall, or a class:** a button to talk and a microphone in the hand. This beats every array here, and it is the wiki's own advice.
- **An ESP32 with a face:** a board with a screen, two microphones and the same echo wire: [Choose a desk pet board](choose-a-desk-pet-board-and-parts.md).
- **Only "come", "stop" and "light on", and no network:** a [module with fixed commands](../components/displays-audio/microphone-speaker.md): DFRobot's for $16.90, or Yahboom's for $19, which also answers in words. Hiwonder's WonderEcho for $23.99 has the same chip as Yahboom's and does no more. It gives a number for each command and understands nothing else. DFRobot's learns 17 words of your own by voice, Yahboom's eight and a wake word. Beside running motors stand close: Yahboom's own table says 1 m in a noisy place.
- **On an ESP32, but across a room or with a direction:** the XVF3800 with the ESP32 soldered on, $60.90. Read [its traps](#traps) first.

Prices on 2026-12-29, without shipping. All models: [microphones, loudspeakers and amplifiers](../components/displays-audio/microphone-speaker.md).

## What decides it

1. **Its own voice.** May somebody interrupt it while it speaks? Then you need echo cancellation, and it needs a copy of what the loudspeaker plays. If not, switch the microphone off while the robot speaks: free and simple.
2. **Distance and noise,** which count together. See the next part.
3. **Direction.** "Turn to me" needs at least three microphones that do not stand in one line. A bar tells left from right, but not front from back.
4. **The plug.** USB works on a PC, a Raspberry Pi and a Jetson alike. I2S saves a cable and costs a device tree: take it only for a microcontroller.
5. **Privacy.** An array listens all day. The XVF3800 has a button that mutes it, with a red light [1]. It is no switch in the wire: since the firmware 2.1.1 a program can turn the button's work off. [What a robot may record in a home](what-a-robot-may-record-in-a-home.md).

## What "5 m" is worth

**It is the maker's word.** Seeed writes 5 m for four microphones and 3 m for two, without the room, the noise or the error rate. We found no measurement of a ReSpeaker by a laboratory at named distances. What others measured:

| Who measured | What | Result |
|---|---|---|
| Seeed, XVF3800 [5] | words that speech recognition got wrong, the same array and firmware in more and less noise | about 6 % to 35 %. It left out every recording with 80 % wrong or more |
| FFASR, 2026 [6] | today's recognisers, the voice near and clean, then far with much noise, in simulated rooms | from 4.4 % to 41.3 % wrong |
| Université de Sherbrooke, 2023 [7] | a wheeled robot that drives at up to 0.4 m/s, a loudspeaker with a voice at 1 to 3 m, Whisper small | **62 to 90 % wrong with one microphone.** 25 to 36 % with 16 microphones, after the robot's noise was learned and taken out; 9 to 15 % without that noise |
| One user at home, 2026 [8], the same as in [3] | three voice devices at about 5 m with TV, music and talk | the XVF3800 with an ESP32 did best. "One home, one voice", he writes, and no echo was tested |

Jabra, whose product is made for meetings, promises 2.3 m for four microphones [9]. **So plan like this** (our own rule): half the maker's distance in a quiet room. While the robot drives, expect only a wake word, let it stop, and then listen.

## Its own voice

The canceller compares what the microphones hear with what the loudspeaker got. No copy, no cancelling. This goes wrong more often than anything else here.

- **Array on USB:** the array is also the sound card. Send the robot's voice to it, and put the loudspeaker on its plug or its 3.5 mm jack [1]. A loudspeaker on HDMI, on Bluetooth or on another sound card is unknown to it.
- **Another loudspeaker must stay?** Then cancel in software, in the program that also plays the voice. Measured with one robot's loudspeaker, a laptop's microphone and a loud fan in the room: WebRTC took out 26 to 47 dB, the ready module of PipeWire about 8 dB [10].
- **ESP32:** the sound that is played goes in as one more channel. The Waveshare board has this wire. Two firmwares for ESPHome use it: the usual one since its version 1.3.0, with the canceller SpeexDSP [30], and one with ESP-SR, with which the board heard its own voice about 27 dB weaker [3]. We found no comparison of the two.
- **Not too loud.** A loudspeaker that rattles or distorts makes sounds that are not in the copy. XMOS, the maker of the chip, wants it far from the microphones, mounted soft, and closed at its back [11]. Take one of 4 Ω and 5 W in its own box.
- **Test it before you tune anything.** Play ten seconds of noise through the array, then ask the chip. `1` means that the canceller has found its echo:

  ```bash
  python xvf_host.py AEC_AECCONVERGED
  ```

  The script is in the folder `python_control` of the [array's repository](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY).

## Where to put them

- **High, in front of everything that hums.** No fan, motor or loudspeaker beside them. This is what the Flex is for.
- **The holes face the person.** On the XVF3800, the 44mm and the Flex they are on the side with Seeed's logo, not on the side with the plugs [1][2].
- **Through the shell:** a hole of more than 1 mm for each microphone, in a wall of about 1 mm. A sleeve of silicone or foam seals the gap between board and shell, so that no sound comes in from inside the body. Espressif's test: close the hole with putty, and the sound must fall by 25 dB [12].
- **It cannot be sealed?** Then the program has to help: stop the wheels, and a lidar too, as long as the robot listens. In a small printed body, noise from inside came out some 24 dB louder at an open microphone than the same noise 30 cm away outside. A printed rim round the microphone helps only if it sits within 0.05 mm, so take a soft ring (computed for a private build, December 2026, not measured).
- **Nothing else touches them.** Rubber between the board and the body, because the vibration of the gears comes through the screws.
- **Wide is better.** XMOS wants at least two microphones about 10 cm apart [11]. The large XVF3800 has 93 mm from corner to corner and the bar of the Flex 99 mm, the ring of the Flex and the 44mm board only 62 mm (computed). Seeed says that the 44mm sounds as good as the large one; nobody else has measured it.
- **It turns its head?** Then the angle turns too. Subtract the angle of the neck, and do not take a direction while the robot turns.

## Direction, and ROS 2

The XVF3800 gives an angle from 0 to 359° and a flag that says whether it hears speech, by USB or I2C: `DOA_VALUE` [1]. On a robot treat it as a rumour:

- **It can stick to a wrong direction for up to a minute.** One user played drum sounds from 30 cm to four boards with the I2S firmware: between 12 and 99 % of the angles were right within 35°, from run to run. Nobody has reported the same test with a voice or on USB. Only a restart of the chip clears it, and Seeed confirms that. What helped: act only when many readings agree, and take out the robot's own turn [13].
- **Seeed's own ROS 2 tutorial cuts the angle** [14]. It reads one byte of two, so everything above 255° comes out wrong. In the repository this was repaired on 18 November 2026; copy `respeaker_get_doa.py` from there [15].
- **Update the firmware to 2.0.10 or newer.** Before that, the angle depended on what the lights showed ([change log](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/tree/master/xmos_firmwares/usb)).

| Package | For | ROS 2 | Direction | State |
|---|---|---|---|---|
| [respeaker_ros](https://github.com/jsk-ros-pkg/jsk_3rdparty/tree/master/respeaker_ros) [16] | the older USB array with the XVF3000 | Jazzy, Kilted and Lyrical, `sudo apt install ros-jazzy-respeaker-ros` | `/sound_direction`, and as a pose | 3.0.2, November 2026, Apache-2.0 with a GPL-2.0 part |
| [respeaker_xvf3800_ros](https://github.com/yasutomo57jp/respeaker_xvf3800_ros) [17] | XVF3800 | Jazzy, from source | `~/doa_deg`, `~/is_speech`, and the sound of two beams | one person's sample, June 2026, MIT |
| [audio_common](https://github.com/ros-drivers/audio_common) | any sound card | Humble to Lyrical, by `apt` | none | 0.4, December 2026, BSD |

So the older array has the finished driver, and the better one a sample. For the XVF3800 take the sample as a start: the angle is one USB call. Seeed itself shows [a demo for Humble](https://wiki.seeedstudio.com/respeaker_flex_ros2_voice_pipeline/), for the XVF3800 and the Flex. It sends what people say to a cloud service, and its code names no licence.

## No old microphone HATs on a Raspberry Pi 5

Tutorials still show Seeed's HATs with four and six microphones. Seeed does not sell them any more, and this costs people days.

| Board | Raspberry Pi 3 and 4 | Raspberry Pi 5 |
|---|---|---|
| 2-Mics HAT V2.0, still sold | works with [Seeed's overlay](https://wiki.seeedstudio.com/respeaker_2_mics_pi_hat_raspberry_v2/) and no driver to build | works too, but the kernel 6.18.50 broke it for one user in October 2026; 6.18.39 was fine, and the report is open [18] |
| 2-Mics HAT V1, chip WM8960 | works with an overlay that Seeed added in January 2026 [19] | reports go both ways; on kernel 6.18 one user of Keyestudio's copy, with the volunteer's driver, gets "No MCLK" [20] |
| 4-Mic Array, ring or bar | only with the [driver kept by one volunteer](https://github.com/HinTak/seeed-voicecard). In December 2026 it still hung a Pi 4 on kernel 6.12, and swapped channels [20] | **no** |
| 6-Mic Array | the same driver. For the kernel 6.18 there is a change that testers call good, and that is not merged [20] | only with [a second person's driver](https://github.com/avisual/respeaker-6mic-pi5) from September 2026, on kernel 6.18 [21] |

**Why no setting helps:** these boards send four to eight channels on one wire (TDM). Raspberry Pi writes that TDM is not supported on any of its boards [22]. On the Pi 3 and 4 the driver above does it all the same. The Pi 5 does its I2S in another chip, and an engineer of Raspberry Pi writes that this one has no real support for TDM ([issue 6568](https://github.com/raspberrypi/linux/issues/6568)). The driver for the 6-Mic Array goes around it, through the Pi 5's programmable pins [21]. The main branch of Seeed's own driver was last changed in November 2021.
**On Ubuntu 24.04** we found no report of one that works. **Do this instead:** put an array on USB, and give the HAT to a Pi 4 that never gets an update.

**On a Jetson** a USB array is a normal sound card [23]. The 40 pins have I2S too, but each board needs its own device tree. NVIDIA's tool Jetson-IO shows the single microphone SPH0645LM4H and the two old 4-mic boards in the example of its guide [24]; the 2-Mics HAT V2.0 is not among them.

## Traps

- **The wrong firmware makes the array look dead.** Boards without an ESP32 come with the USB firmware, those with one with the I2S firmware, and that one shows no sound card [1]. Hold the mute button at power-on (on the Flex the boot button), and flash the other one.
- **48 kHz switched the echo cancellation off.** The 48 kHz images 2.0.9 and 2.1.0 of the XVF3800 had a wrong delay: the canceller never found its echo, and nobody could interrupt the robot. `AUDIO_MGR_SYS_DELAY` at -32 repaired it, and the 16 kHz image was fine [25]. The Flex has the repair since 1.0.5 of 25 December 2026 [26]. The notes of the XVF3800 up to 2.1.1 do not name it.
- **Four microphones on the box, one in the program.** Look how many the maker's own example reads before you pay for them: [how to see it on an ESP32](../software/firmware/esp-sr.md#traps).
- **The 44mm board is new.** It came out on 28 December 2026 with firmware 1.0.0, and only with a 48 kHz image for USB. The larger XVF3800 and the Flex both had the wrong delay in their first 48 kHz images, and nobody has said whether this one has it: run the test above first, or wait for reports.
- **XVF3800 with an ESP32:** in every test of one user the array took the robot's own drum hits for somebody else's sound; that robot now ignores what it hears just after its own sound [27]. The report also says that the canceller never finds its echo, but it reads command 91 of the chip, and the right one is 3 ([command list](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/blob/master/python_control/xvf_host.py)). So ask the chip yourself. Another soldered the ESP32 on himself and had power drop-outs, and none with finished boards [8].
- **It stops after a few seconds?** On some USB controllers recording broke off. Another USB port, best a USB 3 one, helped [28]. The same happens to one user of a Raspberry Pi 4 on a USB 2 port, and [that report](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/issues/26) is open without an answer.
- **Only a hum after the computer restarted?** Linux shows the sound card, but no voice comes through. Users met it with the firmware 2.0.6 and 2.0.7, one on a Raspberry Pi 5. Pulling the plug helped, and so did `xvf_host REBOOT 1`, which one can run at each start ([issue 20](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/issues/20)).
- **A 5 V board is no 12 V board,** and none of them takes a bare battery. The Flex has a plug for 12 V, and Seeed names no range: use a [converter](../components/power/voltage-converter.md).
- **The loudspeaker eats from the USB port.** 5 W at 5 V are 1 A (computed). A Raspberry Pi 5 gives all its USB devices together 0.6 A, unless its supply can do 5 A: [Raspberry Pi](../components/computers/raspberry-pi.md). Then play softly, or take a hub with a supply of its own.

## The software behind the ears

- **On a Raspberry Pi, a Jetson or a PC:** [Give a robot a voice](give-a-robot-a-voice.md) has three ready sets with their delay. The parts: [speech to text](../robot-learning/models/whisper.md), [wake words](../robot-learning/models/wake-words.md),
  a [small language model](../robot-learning/frameworks/llama-cpp.md) and [the voice](../robot-learning/models/piper-tts.md).
- **On an ESP32:** [Choose speech for an ESP32](choose-speech-for-an-esp32.md) for on-chip STT, TTS and hardware needs, [Choose the firmware for a talking device](choose-voice-firmware.md) for server-backed voice firmware, and [ESP-SR](../software/firmware/esp-sr.md) for the wake word and the echo.
- **Give speech recognition the cleaned channel.** The XVF3800 sends two, one made for people and one for recognition. In Seeed's test neither was always better: try both in your room [5].

## Test your ears in half an hour

Let somebody read the same ten sentences at 1, 2 and 4 m. Do it four times: all quiet, fans on, motors on, and while the robot speaks. Count the wrong words. The worst line tells what to change first: the place of the microphones, the loudspeaker, or the rule that the robot stops before it listens.

## When the answer changes

- **A class of children, a fair, a loud workshop:** a button and a microphone near the mouth. An array hears everybody.
- **Several people talk at once:** the XVF3800 follows two voices with two beams [17]. Who said what is still work for your software.
- **Outdoors:** none of these boards is made for rain or wind. Foam over the holes helps against wind; a headset helps more.
- **It must look tidy and work today:** a speakerphone for meetings, such as the Jabra Speak2 40: microphones, loudspeaker and canceller in one closed box. No direction, dearer, and Jabra does not name Linux [9].
- **You copy one of Hiwonder's robots:** its ring of six microphones comes with ROS code. It says from where the wake word came, not where people speak all the time [29].
- **You want the raw sound of all microphones** for a method of your own: the XVF3800 and the Flex have an image with six channels at 16 kHz [1][2].

## Sources

1. [Seeed Studio wiki: ReSpeaker XVF3800](https://wiki.seeedstudio.com/respeaker_xvf3800_introduction/), accessed 2026-12-29
2. [Seeed Studio wiki: ReSpeaker Flex](https://wiki.seeedstudio.com/respeaker_flex_introduction/), accessed 2026-12-29
3. [Echo cancellation for the Waveshare ESP32-S3-AUDIO-Board, with measured results](https://github.com/bigbabol1/esphome-waveshare-s3-audio-afe), accessed 2026-12-29
4. [Seeed Studio wiki: ReSpeaker Lite](https://wiki.seeedstudio.com/reSpeaker_usb_v3/), accessed 2026-12-29
5. [Seeed Studio wiki: questions on the XVF3800, with its benchmark of October 2026](https://wiki.seeedstudio.com/respeaker_xvf3800_faq/), accessed 2026-12-29
6. [FFASR: Benchmarking Far-Field Automatic Speech Recognition](https://arxiv.org/abs/2609.38897), accessed 2026-12-29
7. [Ego-noise reduction of a mobile robot, table II](https://arxiv.org/abs/2303.00829), accessed 2026-12-29
8. [Home Assistant forum: three voice satellites compared](https://community.home-assistant.io/t/voice-satellite-comparison-ha-voice-pe-vs-futureproofhomes-satellite1-vs-seeed-respeaker-xvf3800/1026509), accessed 2026-12-29
9. [Jabra: Speak2 40, technical specifications](https://www.jabra.com/en-apac/business/speakerphones/jabra-speak-series/jabra-speak2-40/buy), accessed 2026-12-29
10. [realtime_api for ROS: echo cancellers measured on real hardware](https://github.com/oscar-lima/realtime_api#measured-on-real-hardware), accessed 2026-12-29
11. [XMOS: XVF3800 user guide 2.0.0, chapter 6, a customer's copy, because XMOS's own site did not answer](https://docs.pawpaw.ltd/assets/files/xvf3800_user_guide_v2.0.0-5a8138881eb372010861ee7047c9fb56.pdf), accessed 2026-12-29
12. [Espressif: microphone design guidelines](https://docs.espressif.com/projects/esp-sr/en/latest/audio_front_end/Espressif_Microphone_Design_Guidelines.html), accessed 2026-12-29
13. [ReSpeaker XVF3800, issue 44: a wrong direction for a source that stands still](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/issues/44), accessed 2026-12-29
14. [Seeed Studio wiki: ROS 2 on the XVF3800](https://wiki.seeedstudio.com/respeaker_xvf3800_ros2/), accessed 2026-12-29
15. [ReSpeaker XVF3800, change 45: directions above 255°](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/pull/45), accessed 2026-12-29
16. [respeaker_ros: README and package.xml](https://github.com/jsk-ros-pkg/jsk_3rdparty/tree/master/respeaker_ros), accessed 2026-12-29
17. [respeaker_xvf3800_ros: README](https://github.com/yasutomo57jp/respeaker_xvf3800_ros), accessed 2026-12-29
18. [Raspberry Pi Linux, issue 7672: the 2-Mics HAT V2.0 on 6.18.50](https://github.com/raspberrypi/linux/issues/7672), accessed 2026-12-29
19. [Seeed Studio: device tree overlays](https://github.com/Seeed-Studio/seeed-linux-dtoverlays/tree/master/overlays/rpi), accessed 2026-12-29
20. [HinTak/seeed-voicecard: issues 19, 44, 48 and 51](https://github.com/HinTak/seeed-voicecard/issues), accessed 2026-12-29
21. [respeaker-6mic-pi5: README](https://github.com/avisual/respeaker-6mic-pi5), accessed 2026-12-29
22. [Raspberry Pi white paper RP-009699-WP-1: the I2S peripherals, February 2026](https://pip-assets.raspberrypi.com/categories/1259-audio-camera-and-display/documents/RP-009699-WP-1-Using%20the%20I2S%20peripherals%20on%20Raspberry%20Pi%20SBCs.pdf), accessed 2026-12-29
23. [NVIDIA Jetson Linux 39.2.2: audio setup and development](https://docs.nvidia.com/jetson/archives/r39.2.2/DeveloperGuide/SD/Communications/AudioSetupAndDevelopment.html), accessed 2026-12-29
24. [NVIDIA Jetson Linux 39.2.2: configuring the expansion headers](https://docs.nvidia.com/jetson/archives/r39.2.2/DeveloperGuide/HR/ConfiguringTheJetsonExpansionHeaders.html), accessed 2026-12-29
25. [ReSpeaker XVF3800, issue 31: 48 kHz images and echo cancellation](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/issues/31), accessed 2026-12-29
26. [ReSpeaker Flex: firmware change log](https://github.com/respeaker/reSpeaker_Flex/blob/main/xmos_firmwares/README.md), accessed 2026-12-29
27. [ReSpeaker XVF3800, issue 36: echo cancellation with an ESP32](https://github.com/respeaker/reSpeaker_XVF3800_USB_4MIC_ARRAY/issues/36), accessed 2026-12-29
28. [Reachy Mini, issue 389: recording stops on some USB ports](https://github.com/pollen-robotics/reachy_mini/issues/389), accessed 2026-12-29
29. [Hiwonder: 6-microphone array](https://www.hiwonder.com/products/6-microphone), accessed 2026-12-29
30. [ESPHome voice assistant for the Waveshare ESP32-S3-AUDIO-Board, version 1.5.0](https://github.com/MichalZaniewicz/esphome-waveshare-esp32-s3-audio-va), accessed 2026-12-29
