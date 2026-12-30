---
type: tool
name: ESP-SR
summary: Espressif's free speech library (ESP-SR) and example framework (ESP-Skainet) for its own chips - wake words (WakeNet), up to 300 spoken commands in English or Chinese (MultiNet), echo and noise removal (AFE), and Chinese-only speech synthesis (ESP-TTS); no open-vocabulary STT and no Bangla.
tags: [esp32, voice, edge-ai]
keywords: [esp-sr, wakenet, multinet, esp-tts, wake-word, hotword, speech-recognition, speech-synthesis, tts, voice-commands, offline, echo-cancellation, aec, noise-suppression, beamforming, vad, afe, esp-skainet, esp-idf, esp32-s3, esp32-p4, esp32-s31, esp32-c3, microphone]
kind: library
area: firmware
support:
license: Espressif MIT, only on Espressif's chips
links: {repo: "https://github.com/espressif/esp-sr", docs: "https://docs.espressif.com/projects/esp-sr/en/latest/index.html", site: "https://components.espressif.com/components/espressif/esp-sr"}
version: {tested: , latest: "3.0.0", as_of: 2026-12-25}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-31
---

# ESP-SR

Lets a robot with an ESP32 hear its name, understand short orders, speak Chinese prompts and clean the voice before it goes to a server, all on the chip. **ESP-SR** is the core component for [ESP-IDF](esp-idf.md); **[ESP-Skainet](https://github.com/espressif/esp-skainet)** wraps it with ready example applications and board audio drivers [4][10]. [xiaozhi-esp32](xiaozhi-esp32.md) uses ESP-SR to wake up. For all ESP32 speech options compared: [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md).

## When to use it

| Part | What it does | Chips [1] |
|---|---|---|
| WakeNet | hears a wake word, up to five for each model [2]; WakeNet10 covers 8 languages (Chinese, English, Japanese, French, German, Spanish, Portuguese, Russian) and lightweight `s` variants (`WakeNet9s`/`WakeNet10s`) fit chips without SIMD or PSRAM [1] | ESP32, S2, S3, S31, P4, C3, C5, C6 |
| MultiNet | up to 300 commands in English or Chinese that you write as text, without training [1][3] | S3, P4, S31 |
| Audio front end (AFE) | takes the robot's own voice and noise out of the microphone, for one to four microphones | S3, P4, S31 |
| ESP-TTS (`esp_tts`) | offline concatenative speech synthesis, **Chinese only** (16 kHz, 16-bit mono PCM; about 2.2 MB flash partition and 20 KB runtime RAM, maker's figures) [9] | ESP32, S3, P4 (S3/P4 recommended) |

- **"Stop", "come here", "light on" without the internet:** WakeNet and MultiNet on an ESP32-S3.
- **A free talk with a model:** take the front end and the wake word only, and send the sound to a server. [Choose the firmware](../../guides/choose-voice-firmware.md).
- **Commands in Bangla, or English/Bangla offline TTS:** not with this library. ESP-TTS speaks only Chinese [9], and MultiNet knows only English and Chinese [3]. Use [Edge Impulse keyword spotting](edge-impulse-kws.md) for custom Bangla keywords, pre-recorded clips for Bangla replies, or send audio to a computer.
- **Never as the only way to stop a robot.** In the maker's own test at 3 m, one English command in ten was missed when others talked [3]. [A red button](../../guides/size-the-power-and-the-emergency-stop.md#8-the-emergency-stop) comes first.

## Setup

You need an ESP32-S3 or ESP32-P4 with PSRAM and a digital microphone for MultiNet and AFE (WakeNet9s/10s alone also runs on ESP32-C3 without PSRAM) [1][10]. The ready examples and board drivers are in Espressif's [ESP-Skainet](https://github.com/espressif/esp-skainet) [4][10] (Espressif MIT code with binary model terms), targeting boards such as ESP32-S3-Korvo-1/2, ESP-BOX and ESP32-P4-Function-EV; `en_speech_commands_recognition` wakes at "Hi ESP" and then listens. For Chinese TTS (`esp_tts`), map the `voice_data` partition (~2.2 MB in flash) and stream 16 kHz PCM blocks to I2S [9]. In your own project, with ESP-IDF 5.0 or newer [1]:

```bash
idf.py add-dependency "espressif/esp-sr^3.0.0"
```

- **Memory on an ESP32-S3,** measured by the maker: the wake word "Hi ESP" takes 16 KB inside the chip, 434 KB of PSRAM and a tenth of one core [2]. The commands, MultiNet 7, take 18 KB, 2.9 MB of PSRAM and a third of a core [3].
  The front end with one microphone and the wake word takes 0.9 MB of PSRAM and half a core; with two microphones nine tenths of a core, and with three it is too slow [7].
  So take a board with 8 MB of PSRAM and one or two microphones.
- **For somebody across the room** take `AFE_TYPE_FAR_FIELD`. With two microphones it is lighter than the near one, seven tenths of a core. Three fill a whole core, and four are more than the chip can do [7].
- **A board with only 2 MB of PSRAM** hears its name and nothing more: the smallest model for English commands, MultiNet 5, takes 2.3 MB, and MultiNet 6 takes 4.1 [3]. Send the sound to a computer instead.
- **The models lie in a part of the flash of their own.** Choose them in `idf.py menuconfig`, and give them a partition.
- **Your own commands** stand in the file `commands_en.txt`, one line each with a number from 1 on [3].

## Traps

- **The licence allows only Espressif's chips** [5]. Moving to another maker's chip means another library.
- **The names are not yours.** "Alexa" and others belong to their owners: for a product you need their leave [1]. Espressif makes a wake word of your own for one payment, in eight languages, and Bangla is none of them; it names the price by e-mail [6].
- **Old examples warn, and will break.** Version 3.0 of 15 December 2026 replaces `AFE_TYPE_SR` and `AFE_TYPE_VC` by `AFE_TYPE_FD` for near and `AFE_TYPE_FAR_FIELD` for far; 3.1 takes the old ones out. The front end no longer runs on the plain ESP32 [1].
- **It hears itself.** The echo goes only when the front end also gets the sound that the speaker plays, as one more channel. Plan that wire on your board [7], or take [one that has it](../../guides/choose-ears-for-a-robot.md#its-own-voice).
- **Count the microphones that a program uses, not those on the board.** The word that the front end gets at its start tells: `M` is a microphone, `R` the sound of the loudspeaker, `N` and `X` are channels that it does not use [7]. The voice example of a board sold with a "4-microphone array" starts it with `"NM"`: one microphone, and no echo cancelling [8].
- **After the wake word it listens for a short time only,** then you must say the word again [4].

## Alternatives

- [Edge Impulse keyword spotting](edge-impulse-kws.md): custom wake words or short commands in Bangla or any other language, even without PSRAM.
- [Oído and Ito](../../robot-learning/models/oido.md): open-vocabulary English STT and neural TTS on ESP32-S3 (non-commercial weights), plus permissive ESP32-S3/P4 peers in [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md).
- [ESPHome with Home Assistant](../../guides/choose-voice-firmware.md#options-compared): speech in dozens of languages, on a computer in the house.
- On a Raspberry Pi or a Jetson: [a program that runs there](../../guides/choose-a-robot-computer.md), not this one.

## Sources

1. [ESP-SR: README, news and change log](https://github.com/espressif/esp-sr), accessed 2026-12-31
2. [ESP-SR docs: WakeNet](https://docs.espressif.com/projects/esp-sr/en/latest/wake_word_engine/README.html), accessed 2026-12-25
3. [ESP-SR docs: MultiNet](https://docs.espressif.com/projects/esp-sr/en/latest/speech_command_recognition/README.html), accessed 2026-12-29
4. [ESP-SR docs: getting started with ESP-Skainet](https://docs.espressif.com/projects/esp-sr/en/latest/getting_started/readme.html), accessed 2026-12-25
5. [ESP-SR: licence](https://github.com/espressif/esp-sr/blob/master/LICENSE), accessed 2026-12-25
6. [ESP-SR docs: a wake word of your own](https://docs.espressif.com/projects/esp-sr/en/latest/wake_word_engine/ESP_Wake_Words_Customization.html), accessed 2026-12-25
7. [ESP-SR docs: audio front end, with its tables for each chip](https://docs.espressif.com/projects/esp-sr/en/latest/audio_front_end/README.html), accessed 2026-12-29
8. [Makerfabs MaTouch ESP32-S3 7.5 Eink AI Mic Array: the voice example, `speech_recognizer.c`](https://github.com/Makerfabs/MaTouch-ESP32-S3-7.5-Eink-AI-Mic-Array/blob/main/example/Voice_EPD_SD_Display/main/middleware/speech_recognizer.c), accessed 2026-12-29
9. [ESP-SR docs: speech synthesis (ESP-TTS)](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/speech_synthesis/readme.html), accessed 2026-12-31
10. [ESP-Skainet: repository, examples and board support](https://github.com/espressif/esp-skainet), accessed 2026-12-31
