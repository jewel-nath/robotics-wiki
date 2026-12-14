---
type: guide
name: Choose a desk pet board and parts
summary: Which board, chip and parts should run a palm-sized desk pet with a screen face, voice chat, an IMU and a battery - Waveshare ESP32-S3 Touch boards, Espressif ESP-VoCat, M5Stack StickS3 and AtomS3R, DFRobot and other boards; ESP32-S3 against S31, P4 and the C series; screens, audio and echo cancellation, IMUs, power, and what commercial pets use inside.
tags: [desktop-pet, companion-robot, esp32-s3, esp32-s31, esp32-p4, xiaozhi, esp-sr, echo-cancellation, waveshare, m5stack, espressif, dfrobot, amoled, ips, st7789, es8311, es7210, imu, lipo, fuel-gauge, voice-assistant]
question: Which board, chip and parts should run a small, cute desk pet with a screen face, push-to-talk voice chat, an IMU and a battery?
options: [espressif-esp32-s3, "Waveshare ESP32-S3-Touch-LCD-1.54", "Waveshare ESP32-S3-Touch-LCD-1.83", "Waveshare ESP32-S3-Touch-AMOLED-1.75", "Espressif ESP-VoCat", "M5Stack StickS3", "M5Stack AtomS3R AI Chatbot Kit", stack-chan, "DFRobot DFR1154", "ESP32-S31", "ESP32-P4", "custom ESP32-S3 board"]
recommendation: "Waveshare ESP32-S3-Touch-LCD-1.54 (USD 15-19) for the first pet: touch face, two mics with an ES7210 echo reference, QMI8658 IMU, buttons, battery charging and 8 MB PSRAM, supported by xiaozhi; ESP-VoCat for the best voice, the AMOLED-1.75 for the best face, the AtomS3R kit for the smallest; ESP32-S3 with 8 MB PSRAM for a custom board, ESP32-S31 once its speech support matures."
evidence: researched
last_verified: 2026-11-29
sources:
  - {url: "https://www.waveshare.com/esp32-s3-lcd-1.54.htm", title: "Waveshare ESP32-S3-Touch-LCD-1.54 product page", accessed: 2026-11-29}
  - {url: "https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54", title: "Waveshare ESP32-S3-Touch-LCD-1.54 docs", accessed: 2026-11-29}
  - {url: "https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-1.83", title: "Waveshare ESP32-S3-Touch-LCD-1.83 wiki", accessed: 2026-11-29}
  - {url: "https://www.waveshare.com/wiki/ESP32-S3-Touch-AMOLED-1.75", title: "Waveshare ESP32-S3-Touch-AMOLED-1.75 wiki", accessed: 2026-11-29}
  - {url: "https://documentation.espressif.com/esp-dev-kits/en/latest/esp32s3/esp-vocat/user_guide_v1.2.html", title: "Espressif ESP-VoCat v1.2 user guide", accessed: 2026-11-29}
  - {url: "https://docs.m5stack.com/en/core/StickS3", title: "M5Stack StickS3 docs", accessed: 2026-11-29}
  - {url: "https://docs.m5stack.com/en/core/AtomS3R-AI%20Chatbot", title: "M5Stack AtomS3R AI Chatbot Kit docs", accessed: 2026-11-29}
  - {url: "https://www.dfrobot.com/product-2899.html", title: "DFRobot ESP32-S3 AI Camera Module (DFR1154)", accessed: 2026-11-29}
  - {url: "https://github.com/78/xiaozhi-esp32/tree/main/main/boards", title: "xiaozhi-esp32 board folders (commit 71add18)", accessed: 2026-11-29}
  - {url: "https://github.com/78/xiaozhi-esp32/blob/main/main/Kconfig.projbuild", title: "xiaozhi-esp32 Kconfig: audio front end and device AEC list", accessed: 2026-11-29}
  - {url: "https://github.com/espressif/esp-sr", title: "ESP-SR repository", accessed: 2026-11-29}
  - {url: "https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/acoustic_echo_cancellation/README.html", title: "ESP-SR acoustic echo cancellation docs", accessed: 2026-11-29}
  - {url: "https://www.espressif.com/en/products/socs/esp32-s3", title: "Espressif ESP32-S3", accessed: 2026-11-29}
  - {url: "https://www.espressif.com/en/news/ESP32_S31_Mass_Production", title: "Espressif: ESP32-S31 in mass production (2026)", accessed: 2026-11-29}
  - {url: "https://www.cnx-software.com/2025/09/26/espressif-echoear-esp32-s3-voice-controlled-ai-chatbot-with-circular-touchscreen-and-mic-array/", title: "CNX Software: Espressif EchoEar (2025)", accessed: 2026-11-29}
  - {url: "https://www.cnx-software.com/2026/10/21/esp-mosaico-an-esp32-s31-based-modular-development-platform-for-ai-assisted-hardware-creation/", title: "CNX Software: ESP-Mosaico on ESP32-S31 (2026)", accessed: 2026-11-29}
  - {url: "https://docs.m5stack.com/en/StackChan", title: "M5Stack StackChan docs", accessed: 2026-11-29}
  - {url: "https://adm.invensense.tdk.com/mpu-6050-six-axis-gyro-accelerometer", title: "TDK: MPU-6050 product status", accessed: 2026-11-29}
  - {url: "https://done.land/components/power/powersupplies/battery/chargers/charge-discharge/ip5306/", title: "done.land: IP5306 power-bank chip", accessed: 2026-11-29}
  - {url: "https://www.cuidevices.com/blog/how-to-design-a-micro-speaker-enclosure", title: "CUI Devices: designing a micro speaker enclosure", accessed: 2026-11-29}
  - {url: "https://picovoice.ai/guide/voice-agents/voice-ux-latency-turn-taking/", title: "Picovoice: voice latency and turn-taking", accessed: 2026-11-29}
  - {url: "https://tamagotchi-official.com/us/series/uni/faq/", title: "Tamagotchi Uni FAQ", accessed: 2026-11-29}
  - {url: "https://os-vector.github.io/vector-docs/5.-Hardware/index.html", title: "Vector hardware docs (community)", accessed: 2026-11-29}
  - {url: "https://cybernews.com/privacy/eilik-ai-robot-leaks-8-million-private-chats/", title: "Cybernews: Eilik chat leak", accessed: 2026-11-29}
---

# Choose a desk pet board and parts

Which ready-made board, or which chip and parts on your own board, should run a palm-sized desk
pet (about 40 × 40 × 30 mm) with a screen face, touch and buttons, push-to-talk LLM voice, an IMU
for flip gestures and a battery? For teams planning a pet from
[desktop pets and focus companions](../applications/desktop-pets.md). Prices are USD with their
year; "(search summary)" marks a figure from a search summary of a page that refused fetching.
The [xiaozhi](https://github.com/78/xiaozhi-esp32) support column was checked against its board
folders at commit `71add18` [9].

## Short answer

- **First pet: Waveshare ESP32-S3-Touch-LCD-1.54, USD 14.99–18.99** [1]. It was the only board
  found with every must-have in a square case: a 1.54" 240×240 touch IPS face, two mics with an
  ES7210 echo reference and an ES8311 codec, a QMI8658 IMU, three buttons, battery charging (a
  1000 mAh cell fits in its case), 16 MB flash and 8 MB PSRAM [1][2]. xiaozhi supports it with
  device echo cancellation on by default [9][10]. Check its outline drawing before you design a
  shell; the board size is not published as a number.
- **Other picks:**
  - **Task list:** the LCD-1.83 (240×284 face, same voice chain and IMU, RTC, USD 21.99–22.99) [3].
  - **Best face:** the AMOLED-1.75 (466×466 round AMOLED, USD 29.99–39.99). It is about 49 mm
    across, so the pet grows past 40 mm [4].
  - **Best voice:** Espressif's ESP-VoCat: two mics, an ES7210, a 3 W speaker, 16 MB PSRAM and a
    fuel gauge; USD 69.95 at SparkFun or about 40 on AliExpress [5][15].
  - **Smallest:** the M5Stack AtomS3R AI Chatbot Kit (24 × 24 mm, about 27 mm tall stacked). It
    has no battery and no echo-cancelling chip [7].
  - **Built-in battery and case:** the M5Stack StickS3 (48 × 24 × 15 mm, USD 21.50). It has one mic,
    no touch and a 1.14" screen [6].
- **Chip for your own board: ESP32-S3 with 8 MB or more PSRAM.** It is the only low-cost chip that
  runs Espressif's speech front end (echo cancellation, noise suppression) [11], and every
  LLM-voice pet with a known chip uses it. ESP32-S31 is the v2 chip once its speech support leaves
  "preliminary" [11][14]. Skip the C series (no speech front end) and the P4 (too big a system for
  a palm pet).
- **Not as the brain:** DFRobot's ESP32-S3 AI Camera Module (DFR1154, USD 18.90, 42 × 42 mm) has a
  2 MP IR camera, a mic and an amplifier, but no screen and no battery charger [8]. Use it as a
  camera add-on, for example for an Otto-like robot.
- **Avoid in new designs:**
  - MPU6050: end of life [18]
  - INMP441: obsolete at DigiKey (search summary)
  - IP5306: turns its output off at low load, so a sleeping pet switches itself off [19]
  - any board with 2 MB PSRAM, such as the Waveshare LCD-1.28

## What decides it

- **The screen sets the size.** With 1.5 mm walls a 40 mm box leaves about 37 mm inside. A 1.28"
  round, 1.54" square or 1.69" IPS panel fits. A 1.43" 466×466 AMOLED needs a box of about 42 mm,
  and a 2.0" panel does not fit (calculated from panel sizes).
- **Voice needs PSRAM, and barge-in needs an echo reference.**
  - xiaozhi's audio front end needs an ESP32-S3, P4 or S31 with PSRAM [10].
  - With push-to-talk the user never talks over the pet, so v1 can skip echo cancellation: stop
    playback when the button goes down [21].
  - Talking over the pet (barge-in) needs echo cancellation with a reference of the speaker
    signal [21][12]. An ES7210 records that reference next to the mics, and xiaozhi enables device
    echo cancellation only for a list of boards that have one [10].
- **Firmware support saves months.** A board with a xiaozhi folder has voice, display and LLM
  plumbing working on day one [9].
- **Standby is set by the board, not the chip.** ESP32-S3 deep sleep is about 7 µA (datasheet, search summary), but one common
  regulator was measured at about 40 µA
  ([Hackster](https://www.hackster.io/anupamvarghese/lolin32-fix-for-low-deep-sleep-current-5cf11d),
  search summary). A fuel gauge gives a true battery percentage.
- **Smooth eyes.** At 80 MHz single-line SPI a full 240×240 frame tops out at 87 fps, and a
  466×466 AMOLED on 40 MHz QSPI at 46 fps (calculated). Redraw only the eye rectangles to go
  faster.

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| Waveshare ESP32-S3-Touch-LCD-1.54 | USD 14.99–18.99 [1] | 1.54" touch IPS, 2 mics + ES7210 + ES8311, QMI8658, 3 buttons, charging, 8 MB PSRAM; xiaozhi with device AEC [1][2][9] | 240×240 screen; outline only as a drawing | The first pet, square case |
| Waveshare ESP32-S3-Touch-LCD-1.83 | USD 21.99–22.99 [3] | 240×284 face, same voice chain and IMU, AXP2101, RTC; xiaozhi with device AEC [3][9] | Only power and boot buttons | A task list on the face |
| Waveshare ESP32-S3-Touch-AMOLED-1.75 | USD 29.99–39.99 [4] | 466×466 round AMOLED, full voice chain, QMI8658, AXP2101, RTC, 3-GPIO header [4] | About 49 mm round ([Core Electronics](https://core-electronics.com.au/esp32-s3-1-75inch-amoled-round-touch-display-development-board.html), search summary) | The best-looking face |
| Waveshare ESP32-S3-LCD-0.85 | USD 14.99–15.99 ([Waveshare](https://www.waveshare.com/esp32-s3-lcd-0.85.htm)) | Cube-sized, 2 mics + ES7210, 8 RGB LEDs, 1000 mAh cell option | 128×128 screen, no touch, no IMU | A tiny cube with good voice |
| Espressif ESP-VoCat (EchoEar) | USD 69.95 SparkFun; about 40 AliExpress, 2025 [15] | 1.85" round 360×360 touch, 2 mics + ES7210, 3 W speaker, BMI270, BQ27220 gauge, 16 MB PSRAM [5] | Bigger, dearer; size not published | The best voice; a reference design to copy |
| M5Stack StickS3 | USD 21.50 ([CNX](https://www.cnx-software.com/2026/01/23/m5stack-sticks3-esp32-s3-mini-iot-dev-kit-features-1-14-inch-color-display-speaker-and-mic-for-voice-interaction/)) | Finished case, 250 mAh battery, BMI270, 3 buttons, 10 GPIO on its bus [6] | 1 mic, no ES7210, no touch, 1.14" screen | A battery gadget with spare pins |
| M5Stack AtomS3R AI Chatbot Kit | USD 21.50 (DigiKey, search summary) | 24 × 24 mm, 0.85" screen, BMI270, mic, speaker [7] | No battery, no AEC chip, tiny screen | The smallest pet or a keyring |
| M5Stack CoreS3 / [StackChan](../robots/stack-chan.md) | USD 38.90–59.90; StackChan 99 [17] | 2.0" touch, 2 mics + ES7210, camera, servos on StackChan | 54 mm or larger | A robot with a moving head |
| Espressif ESP-SparkBot | No official retail | 1.54" face, BMI270, camera, 2000 mAh base, open hardware ([Espressif](https://developer.espressif.com/blog/2025/04/esp32-s3-sparkbot/)) | Hard to buy | Copying an open robot design |
| Espressif ESP-Mosaico (ESP32-S31) | USD 59 devkit [16] | 2.16" 480×480 AMOLED, BMI270, vibration, modular | New; one mic listed [16] | Trying the S31 early |
| DFRobot DFR1154 AI Camera | USD 18.90 [8] | 2 MP 160° IR camera, PDM mic, MAX98357, light sensor; xiaozhi supported [8][9] | No screen, no charger, no IMU | A camera add-on |
| DFRobot UNIHIKER K10 | USD 28.90 ([DFRobot](https://www.dfrobot.com/product-2904.html)) | 2.8" screen, 2 mics + ES7210, camera, 15 IO on its edge connector ([CNX](https://www.cnx-software.com/2025/03/14/unihiker-k10-low-cost-tinyml-education-platform-supports-image-detection-and-voice-recognition/)) | 83 mm long, no charger | Classroom builds |
| Seeed XIAO ESP32S3 Sense + Round Display | USD 18.90 + 18.00 ([Seeed](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/)) | Tiny core, 1.28" round touch, camera | PDM mic only, no amp, no xiaozhi folder [9] | A custom stack |

Ruled out for this pet:
- Waveshare LCD-1.28: 2 MB PSRAM, no audio ([wiki](https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-1.28)).
- LCD-1.69 and LCD-2: no mic.
- LilyGo T-Circle-S3: 0.75" screen, no battery ([CNX](https://www.cnx-software.com/2025/08/26/lilygo-t-circle-s3-an-esp32-s3-devkit-with-0-75-inch-circular-touch-display-microphone-and-speaker/)).
- Kode Dot: USD 129, 73 mm long ([CNX](https://www.cnx-software.com/2025/11/11/kode-dot-an-easy-to-use-pocket-sized-battery-powered-esp32-s3-devkit/)).
- BOX-3 and SenseCAP Watcher: big. Only the Watcher's XiaoZhi edition runs xiaozhi ([Seeed](https://www.seeedstudio.com/SenseCAP-Watcher-W1-A-p-5979.html)).

### Chips

| Chip | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| ESP32-S3 (8 MB+ PSRAM) | Chip about 2.23 at 1,000; WROOM-1-N16R8 module 3.44–5.61 (LCSC, search summary) | Speech front end with echo cancellation [11]; 2 I2S ports; 14 touch pins [13]; widest xiaozhi support [9]; in EchoEar [15] and StackChan [17], and in Kode Dot and Tamagotchi Uni (search summaries) | Wi-Fi 4, 2.4 GHz only | Now |
| ESP32-S31 | WROOM-3, 16 MB flash + 16 MB PSRAM, 4.95 (search summary) | Wi-Fi 6, Bluetooth 5.4 LE Audio, 128-bit SIMD, 2D graphics and JPEG [14] | Speech support preliminary [11]; xiaozhi needs ESP-IDF 6.1+ [9] | v2 |
| ESP32-P4 + C6 | About 10 for the pair (LCSC, search summary) | MIPI screens, camera, H.264 | Two chips, more power | A large desk hub |
| ESP32-C3 / C5 / C6 | 2.3–5.9 | Cheap; C5 has 5 GHz Wi-Fi 6 (LCSC prices, search summary) | No speech front end, only wake word; C3 and C6 have no PSRAM [11] | Non-voice gadgets |
| BL618, BK7258, Allwinner R128 | unknown | Built-in codec (BL618), large PSRAM | No xiaozhi port found | Not yet |

### Parts for your own board

| Part | Pick | Price, USD, qty 1 (LCSC and others, search summary) | Note |
|---|---|---|---|
| Screen | 1.54" 240×240 ST7789 IPS, or 1.43" 466×466 QSPI AMOLED | 3.74 ([BuyDisplay](https://www.buydisplay.com/1-54-inch-ips-tft-lcd-display-240x240-st7789-connector-type-fpc)); AMOLED 7.56–13.20 | AMOLED black pixels are off, so a dark face saves power |
| Codec | ES8311 | 0.56 | One chip for mic and speaker; EchoEar's chain [15] |
| Echo reference | ES7210 | 0.88 | Two mics plus the speaker signal; needed for barge-in |
| Mics | Two digital MEMS mics | about 0.37 each | Not INMP441 (obsolete) |
| Amplifier | NS4150B analog class-D after the ES8311 | unknown | Or MAX98357A in a breadboard build |
| Speaker | 2030 sealed cavity speaker, 20 × 30 × 5.5 mm | 2.99 ([Waveshare](https://www.waveshare.com/product/ai/8ohm-2w-speaker.htm)) | A sealed cavity brings its own back volume [20] |
| IMU | QMI8658A or BMI270, with a motion interrupt | 1.41 / about 1.69 | Not MPU6050 [18] |
| Haptics, light | 0827 coin motor; 2 × WS2812B-2020; LTR-303ALS | 0.50; 0.18; 0.38 | Vibration on touch, a listening light, night dimming |
| Power | TP4057 charger, low-quiescent buck, BQ27220 gauge, 400–600 mAh cell | 0.08; —; 0.69; cell unknown | Not IP5306 [19] |

These parts come to about USD 17.75 before the amplifier, regulator, battery, PCB, buttons and
case (calculated); the AMOLED swap makes it about 21.60–27.20.

### What commercial pets use inside

| Product | Chip | Screen | Battery |
|---|---|---|---|
| Tamagotchi Uni | ESP32-S3-WROOM-1 (search summary) | LCD, no touch | 370 mAh; about 72 h with 1 h of play a day [22] |
| Espressif EchoEar | ESP32-S3, ES7210 + ES8311, BMI270 | 1.85" round QSPI LCD | TP4057 charger, BQ27220 gauge [15] |
| M5Stack StackChan | ESP32-S3 (CoreS3) | 2.0" IPS touch | 550 mAh [17] |
| Anki Vector | Qualcomm APQ8009 + STM32F030 | 184×96 or 160×80 SPI | 320 mAh [23] |
| Eilik | unknown | unknown | 450 mAh, 1.5 h (search summary) |
| Dasai Mochi, EMO, Fuzozo | unknown; no teardown found, and EMO's FCC photos hide the markings | — | EMO 1,200 mAh (search summary) |

Every LLM-voice pet with a known chip uses an ESP32-S3. Linux-class chips appear only in larger,
moving robots with cameras, such as Loona and Vector.

## Making it feel premium

- **Animate parameters, not video.** Anki drew Cozmo's face from 43 parameters with interpolated
  keyframes ([PyCozmo](https://pycozmo.readthedocs.io/en/stable/external/offboard_functions.html)).
  Vector's face was only 184×96 [23].
- **Answer within a second.** People leave about 200 ms between turns [21], and practitioners aim
  for under 800 ms to the first audio
  ([Twig](https://www.twig.so/blog/voice-ai-agents-latency-budget-800ms), search summary).
  Releasing push-to-talk ends the turn, so the pet skips turn detection. React at once with eyes,
  sound or vibration while the reply loads [21].
- **Sound:**
  - seal the speaker's rear cavity
  - leave a 1–2 mm gap at the front
  - open at least 20% of the grille area [20]
- **Respect focus time.** Give the pet a quiet mode: owners say Eilik's chirps distract during work
  (a rival's blog, search summary).
- **Wi-Fi setup.** Tamagotchi Uni cannot join 5 GHz, enterprise or captive-portal networks [22].
  Test setup on student and dorm networks.
- **Secure the backend from day one:** Eilik leaked 8 million private chats [24].

## When the answer changes

- **Size matters more than voice:** the AtomS3R kit or the LCD-0.85, with an IMU breakout on I2C.
- **Barge-in is a must:** stay on the ES7210 boards (LCD-1.54, LCD-1.83, AMOLED-1.75, ESP-VoCat).
  The M5Stack Stick and Atom boards are not on xiaozhi's device echo cancellation list [10].
- **A walking robot later:** xiaozhi's Otto board drives six servos from an ESP32-S3 [9]. The
  StickS3 brings out 10 GPIO. On the Waveshare boards, add a PCA9685 servo driver on I2C. Give the
  servos their own power supply.
- **Your own PCB:** start with a WROOM or MINI module rather than a bare chip; a bare chip needs an
  RF layout.
- **Later in 2027:** move to the ESP32-S31 once ESP-SR and xiaozhi support it fully [11][14].

## Sources

1. [Waveshare ESP32-S3-Touch-LCD-1.54 product page](https://www.waveshare.com/esp32-s3-lcd-1.54.htm), accessed 2026-11-29
2. [Waveshare ESP32-S3-Touch-LCD-1.54 docs](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54), accessed 2026-11-29
3. [Waveshare ESP32-S3-Touch-LCD-1.83 wiki](https://www.waveshare.com/wiki/ESP32-S3-Touch-LCD-1.83), accessed 2026-11-29
4. [Waveshare ESP32-S3-Touch-AMOLED-1.75 wiki](https://www.waveshare.com/wiki/ESP32-S3-Touch-AMOLED-1.75), accessed 2026-11-29
5. [Espressif ESP-VoCat v1.2 user guide](https://documentation.espressif.com/esp-dev-kits/en/latest/esp32s3/esp-vocat/user_guide_v1.2.html), accessed 2026-11-29
6. [M5Stack StickS3 docs](https://docs.m5stack.com/en/core/StickS3), accessed 2026-11-29
7. [M5Stack AtomS3R AI Chatbot Kit docs](https://docs.m5stack.com/en/core/AtomS3R-AI%20Chatbot), accessed 2026-11-29
8. [DFRobot ESP32-S3 AI Camera Module (DFR1154)](https://www.dfrobot.com/product-2899.html), accessed 2026-11-29
9. [xiaozhi-esp32 board folders (commit 71add18)](https://github.com/78/xiaozhi-esp32/tree/main/main/boards), accessed 2026-11-29
10. [xiaozhi-esp32 Kconfig: audio front end and device AEC list](https://github.com/78/xiaozhi-esp32/blob/main/main/Kconfig.projbuild), accessed 2026-11-29
11. [ESP-SR repository](https://github.com/espressif/esp-sr), accessed 2026-11-29
12. [ESP-SR acoustic echo cancellation docs](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/acoustic_echo_cancellation/README.html), accessed 2026-11-29
13. [Espressif ESP32-S3](https://www.espressif.com/en/products/socs/esp32-s3), accessed 2026-11-29
14. [Espressif: ESP32-S31 in mass production (2026)](https://www.espressif.com/en/news/ESP32_S31_Mass_Production), accessed 2026-11-29
15. [CNX Software: Espressif EchoEar (2025)](https://www.cnx-software.com/2025/09/26/espressif-echoear-esp32-s3-voice-controlled-ai-chatbot-with-circular-touchscreen-and-mic-array/), accessed 2026-11-29
16. [CNX Software: ESP-Mosaico on ESP32-S31 (2026)](https://www.cnx-software.com/2026/10/21/esp-mosaico-an-esp32-s31-based-modular-development-platform-for-ai-assisted-hardware-creation/), accessed 2026-11-29
17. [M5Stack StackChan docs](https://docs.m5stack.com/en/StackChan), accessed 2026-11-29
18. [TDK: MPU-6050 product status](https://adm.invensense.tdk.com/mpu-6050-six-axis-gyro-accelerometer), accessed 2026-11-29
19. [done.land: IP5306 power-bank chip](https://done.land/components/power/powersupplies/battery/chargers/charge-discharge/ip5306/), accessed 2026-11-29
20. [CUI Devices: designing a micro speaker enclosure](https://www.cuidevices.com/blog/how-to-design-a-micro-speaker-enclosure), accessed 2026-11-29
21. [Picovoice: voice latency and turn-taking](https://picovoice.ai/guide/voice-agents/voice-ux-latency-turn-taking/), accessed 2026-11-29
22. [Tamagotchi Uni FAQ](https://tamagotchi-official.com/us/series/uni/faq/), accessed 2026-11-29
23. [Vector hardware docs (community)](https://os-vector.github.io/vector-docs/5.-Hardware/index.html), accessed 2026-11-29
24. [Cybernews: Eilik chat leak](https://cybernews.com/privacy/eilik-ai-robot-leaks-8-million-private-chats/), accessed 2026-11-29
