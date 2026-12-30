---
type: guide
name: Choose speech for an ESP32
summary: "How to run speech to text and text to speech on an ESP32 itself: which chip (ESP32, S3, P4, C3), RAM, PSRAM, flash, microphone and amplifier each method needs, what works offline for English and Bangla, and which licences allow a product."
tags: [voice, esp32, edge-ai, iot, bangladesh, low-cost]
keywords: [speech-to-text, text-to-speech, stt, tts, asr, wake-word, keyword-spotting, offline, esp32-s3, esp32-p4, esp32-c3, psram, flash, i2s, microphone, amplifier, esp-sr, esp-skainet, esp-tts, oido, ito, esp32-pie-asr, whistle-esp32, esp32-p4-tts, vtts, babytalk, edge-impulse, tinyspeech, microwakeword, esp8266sam, talkie, bangla, bengali, english]
question: Which speech-to-text and text-to-speech options run on an ESP32, what hardware do they need, and when must speech move to a computer?
options: [esp-sr, edge-impulse-kws, oido, "esp32-pie-asr and esp32-p4-tts", "whistle-esp32", "ESP8266SAM", "pre-recorded clips", "a server over Wi-Fi"]
recommendation: "An ESP32-S3 with 8 MB PSRAM, 16 MB flash, a 3.3 V I2S microphone and an I2S amplifier: ESP-SR for a wake word and fixed English or Chinese commands, pre-recorded Piper clips for spoken replies in any language including Bangla, Edge Impulse keyword spotting for a few custom words in Bangla, and Oído or Ito only for non-commercial English prototypes. For open English speech in a product, move to esp32-pie-asr and esp32-p4-tts on an ESP32-P4 with 32 MB PSRAM; for free Bangla speech, stream audio to a Raspberry Pi or PC."
evidence: researched
last_verified: 2026-12-31
---

# Choose speech for an ESP32

For builders who want a small robot or gadget with an ESP32 to hear or speak on the chip itself, without a Linux computer on board. For ready voice-assistant firmware that talks to a server or cloud: [Choose the firmware for a talking device](choose-voice-firmware.md). For microphones and echo cancellation: [Choose ears for a robot](choose-ears-for-a-robot.md). For a Raspberry Pi, Jetson or PC: [Give a robot a voice](give-a-robot-a-voice.md).

## Speech across three compute levels

| Level | Speech to text (STT) | Text to speech (TTS) | Bangla offline |
|---|---|---|---|
| **PC with GPU** | [Whisper](../robot-learning/models/whisper.md) large-v3-turbo, Parakeet TDT, TinyASR | [Piper](../robot-learning/models/piper-tts.md), Kokoro, Pocket TTS, Qwen3-TTS | yes (TinyASR or Vosk + Piper) |
| **Single-board computer** (Raspberry Pi 5, Jetson) | Moonshine Streaming, Parakeet TDT, TinyASR, Vosk | Piper, Inflect-Nano, Phonon 31M, Indic Tiny TTS | yes (TinyASR or Vosk + Piper or Indic Tiny TTS) |
| **Microcontroller** (ESP32 family) | Wake word, fixed commands, or small English/European neural STT on S3/P4 | Pre-recorded clips, Chinese ESP-TTS, robotic English SAM, or small English/Japanese neural TTS on S3/P4 | **only** custom keywords (Edge Impulse) or pre-recorded clips; no open Bangla STT or TTS on chip |

## Short answer

- **Wake word and fixed English or Chinese commands, offline:** [ESP-SR](../software/firmware/esp-sr.md) (`WakeNet` + `MultiNet`) on an ESP32-S3 with 8 MB PSRAM and 16 MB flash [1].
- **A few spoken commands in Bangla (or any other language), offline:** [Edge Impulse keyword spotting](../software/firmware/edge-impulse-kws.md) trained on your own recordings, which fits even on an ESP32 without PSRAM [2][3] — or a fixed-command module such as DFRobot SEN0539-EN, which learns 17 words in any language by voice [4].
- **Spoken replies in Bangla, English or any language, offline:** generate WAV or MP3 files once on a PC with [Piper](../robot-learning/models/piper-tts.md), store them in flash or on a microSD card, and play them through an I2S amplifier. This gives the cleanest voice, uses almost no RAM, and avoids TTS runtime licences.
- **Open-vocabulary English speech on an ESP32-S3, offline:** [Oído](../robot-learning/models/oido.md) for STT and [Ito](../robot-learning/models/oido.md) for neural TTS run faster than real time on 8 MB PSRAM and 16 MB flash, **but their weights are non-commercial** (CC BY-NC-SA 4.0) [5][6]. For an Apache-2.0 open-vocabulary STT build on ESP32-S3, see `whistle-esp32` (7 European languages, slower than real time) [7].
- **Open-vocabulary English STT or neural TTS on a microcontroller for a product:** move to an **ESP32-P4** (rev v3) with 32 MB PSRAM — `esp32-pie-asr` (Apache-2.0 code, CC BY-SA 4.0 weights, English and French) [8] and `esp32-p4-tts` (Apache-2.0 component, English and Japanese) [9].
- **Dynamic open Bangla STT or TTS:** stream audio over Wi-Fi to a Raspberry Pi or PC running [TinyASR or Vosk](../robot-learning/models/whisper.md#bangla) and [Piper](../robot-learning/models/piper-tts.md#bangla), or use a cloud service.

## What an ESP32 needs

### Which chip

Chip figures below are the maker's datasheet and ESP-SR figures [1][10].

| Chip | Cores, vector unit | Typical PSRAM | Radio | What speech fits on it |
|---|---|---|---|---|
| **Classic ESP32** | 2 × Xtensa LX6, 240 MHz, no AI vector unit | 0–4 MB | Wi-Fi 4, Bluetooth Classic + LE | Edge Impulse KWS, TinySpeech, ESP8266SAM, pre-recorded clips, older WakeNet; ESP-SR 3.0 drops its audio front end [1][10] |
| **ESP32-S3** (default pick) | 2 × Xtensa LX7, 240 MHz, PIE/SIMD vector unit | 8–16 MB Octal | Wi-Fi 4, BLE | Full ESP-SR (AFE, WakeNet, MultiNet), microWakeWord, Edge Impulse, Oído, Ito, whistle-esp32, babytalk, vtts [1][5][6][7] |
| **ESP32-P4** | 2 × RISC-V, 360–400 MHz, PIE SIMD | 16–32 MB | **none** (needs a second chip such as ESP32-C6 for Wi-Fi) | Full ESP-SR, plus larger neural models: `esp32-pie-asr` and `esp32-p4-tts` at 32 MB PSRAM [1][8][9] |
| **ESP32-C3** | 1 × RISC-V, 160 MHz, no vector unit | **none** (400 KB SRAM) | Wi-Fi 4, BLE | Lightweight WakeNet (`WakeNet9s`/`WakeNet10s`), small Edge Impulse KWS, ESP8266SAM, pre-recorded clips, or push-to-talk streaming to a server [1][2][10] |

ESP32-S31 is Espressif's newer successor to the S3, but its speech support is still preliminary: see [Choose a desk pet board and parts](choose-a-desk-pet-board-and-parts.md#chips).

### RAM, PSRAM and flash

| Job | Minimum PSRAM | Flash (or SD card) | Notes |
|---|---|---|---|
| Pre-recorded clips, ESP8266SAM, Edge Impulse KWS, WakeNet9s/10s | **none** (fits in internal SRAM) | 4 MB flash (SD card for long clips) | Classic ESP32 or ESP32-C3 works [1][3][11] |
| ESP-SR WakeNet + AFE (1–2 mics) | 2 MB (8 MB recommended) | 8 MB flash | 0.9 MB PSRAM for 1-mic AFE + WakeNet (maker's figure) [1] |
| ESP-SR WakeNet + MultiNet + AFE | **8 MB** | 8–16 MB flash | MultiNet 7 uses 2.9 MB PSRAM; 2 MB boards cannot fit English MultiNet [1] |
| ESP-TTS (Chinese only) | none required (about 20 KB runtime RAM) | 4–8 MB flash (2.2 MB voice partition) | Maker's figures [12] |
| Oído STT, Ito TTS, whistle-esp32, babytalk (ESP32-S3) | **8 MB Octal** | **16 MB flash** | Ito peaks at about 5.4 MB PSRAM; whistle-esp32 trims its model to 14.5 MB in flash (makers' figures) [5][6][7] |
| `esp32-pie-asr` or `esp32-p4-tts` (ESP32-P4 rev v3) | **32 MB** | 16 MB flash or microSD card | 16 MB PSRAM is reported too tight for `esp32-p4-tts`; `esp32-pie-asr` reads weights from microSD (makers' figures) [8][9] |

### Microphone, amplifier and speaker

- **Microphone:** use a digital I2S MEMS microphone on 3.3 V, such as the SPH0645LM4H (never 5 V [19]; avoid the obsolete INMP441 in new designs, see [Choose a desk pet board and parts](choose-a-desk-pet-board-and-parts.md)). For hands-free interruption (barge-in), wire two microphones plus an ES7210 ADC that also samples the speaker output as an echo reference, or start from a ready board like the Waveshare ESP32-S3-AUDIO-Board [20]. Details and acoustic sealing: [Choose ears for a robot](choose-ears-for-a-robot.md#its-own-voice).
- **Amplifier and speaker:** pair an I2S class-D amplifier such as the MAX98357A (3.2 W into 4 Ω at 5 V; give it its own 5 V supply rated for at least 800 mA [19]) or an ES8311 codec plus NS4150B amplifier with a 4 Ω, 3–5 W speaker in a closed box. All part numbers and wiring traps: [microphones, loudspeakers and amplifiers](../components/displays-audio/microphone-speaker.md).

## Languages: English and Bangla

| Job | English on ESP32 | Bangla on ESP32 |
|---|---|---|
| **Wake word** | ESP-SR WakeNet (built-in English words; custom words paid from Espressif), microWakeWord, Edge Impulse [1][2] | **Edge Impulse** (train from your own Bangla recordings) or a fixed-command module such as SEN0539-EN [2][4]; ESP-SR does not offer Bangla [1] |
| **Fixed commands (10–300 phrases)** | ESP-SR MultiNet (up to 300 English commands, no training), Edge Impulse, TinySpeech [1][2][13] | **Edge Impulse** (for a small set of keywords you record yourself) or SEN0539-EN (17 learned words) [2][4]; ESP-SR MultiNet is English and Chinese only [1] |
| **Open-vocabulary STT** | Oído (S3, non-commercial weights), whistle-esp32 (S3, slow, Apache-2.0), babytalk (S3/P4), esp32-pie-asr (P4, Apache-2.0/CC BY-SA) [5][7][8][14] | **None confirmed on chip.** Stream audio over Wi-Fi to [TinyASR or Vosk](../robot-learning/models/whisper.md#bangla) on a Raspberry Pi or PC |
| **Open TTS** | Ito (S3, non-commercial weights), esp32-p4-tts (P4, Apache-2.0), vtts (S3/P4, non-commercial), babytalk (S3/P4), ESP8266SAM (robotic, GPL-3.0) [6][9][11][14][15] | **None confirmed on chip.** Pre-render clips with [Piper `bn_BD-google-medium`](../robot-learning/models/piper-tts.md#bangla) onto flash/SD card, or stream from a Pi or PC |

**Chinese** is the only language with an official Espressif offline TTS engine (`esp-tts` inside ESP-SR) [12].

## Options compared

All speeds and footprints are the makers' or papers' figures, not measured by us.

| Option | Job | Chip and memory | Languages | Licence (code / weights or service) | Best when |
|---|---|---|---|---|---|
| [ESP-SR and ESP-Skainet](../software/firmware/esp-sr.md) | Wake word, 300 commands, AFE, Chinese TTS | S3/P4 + 8 MB PSRAM (WakeNet only on C3) [1] | WakeNet: 8 languages; MultiNet: EN, ZH; ESP-TTS: ZH [1][12] | Espressif MIT (Espressif chips only) [1] | Offline English/Chinese commands or AEC before a server |
| [Edge Impulse KWS](../software/firmware/edge-impulse-kws.md) | Custom wake word or small command set | ESP32, S3, C3; no PSRAM needed [2][3] | **Any** (Bangla included), from your recordings | Proprietary Studio/EON; free Developer plan restricts commercial deployment [16] | Custom Bangla or domain keywords on a small MCU |
| [TinySpeech](../robot-learning/models/wake-words.md) | Tiny KWS architecture (research) | Classic ESP32, S3, even tiny MCUs [13] | Any you train (paper tested English Speech Commands) | Community ports MIT [17]; no official SDK | Studying ultra-small KWS (~10.8K params, paper's figure) [13] |
| [microWakeWord](../robot-learning/models/wake-words.md) | Open wake word (TFLite Micro) | ESP32-S3 with PSRAM recommended [18] | Built-in English; custom training is hard | Apache-2.0 | ESPHome / Home Assistant voice satellites |
| [Oído](../robot-learning/models/oido.md) | Open-vocab streaming STT | ESP32-S3, 8 MB PSRAM, 16 MB flash [5] | English, Spanish | GPL-3.0 / **CC BY-NC-SA 4.0** (no product) [5] | Research or hobby open English STT on an S3 |
| [Ito](../robot-learning/models/oido.md) | Neural streaming TTS | ESP32-S3, 8 MB PSRAM, 16 MB flash [6] | English | GPL-3.0 (+ espeak-ng) / **CC BY-NC-SA 4.0** [6] | Research or hobby natural English TTS on an S3 |
| [whistle-esp32](https://github.com/andrisgauracs/whistle-esp32) | Open-vocab STT (Cactus Whistle) | ESP32-S3, 8 MB PSRAM, 16 MB flash [7] | 7 European (EN, DE, FR, ES, IT, NL, PL) | Apache-2.0 [7] | Permissive-licence push-to-talk STT when ~6 s delay is fine |
| [esp32-pie-asr](https://github.com/BoumedineBillal/esp32-pie-asr) | Open-vocab streaming STT | ESP32-P4 rev v3, 32 MB PSRAM, microSD [8] | English, French | Apache-2.0 / CC BY-SA 4.0 [8] | Fast, accurate offline English STT on P4 (~0.70× real time) |
| [esp32-p4-tts](https://github.com/fpt/esp32-p4-tts) | Neural TTS (24 kHz) | ESP32-P4 rev v3, 32 MB PSRAM, 16+ MB flash [9] | EN, JA (text); DE, ES, FR, IT (phonemes) | Apache-2.0 component (check model terms) [9] | Offline natural English/Japanese TTS on P4 |
| [babytalk](https://github.com/tlack/babytalk) | Offline STT + TTS (MicroPython / AtomVM) | ESP32-S3 or P4 + PSRAM [14] | English | MIT code; CC BY 4.0 models, GPL third-party parts [14] | MicroPython or AtomVM offline voice experiments |
| [vtts](https://github.com/tuanpmt/vtts) | Compact C99 int8 TTS | ESP32-S3 or P4 [15] | EN, VI, ZH | PolyForm Noncommercial (≤ v0.13 Apache-2.0) / **CC BY-NC 4.0** [15] | Personal multilingual TTS experiments |
| [ESP8266SAM](https://github.com/earlephilhower/ESP8266SAM) | Classic formant TTS | Classic ESP32, S3, C3; no PSRAM [11] | English (robotic) | GPL-3.0-or-later [11] | Tiny debugging voice with zero PSRAM |
| Pre-recorded clips | Fixed spoken replies | Any ESP32 + flash or microSD | **Any** (Bangla included) | Licence of the voice you render with | Almost every small robot with fixed replies |

## Licences before you ship a product

Many microcontroller speech projects carry licences that block a closed commercial product (see [Choose a licence for an open robot](choose-a-licence-for-an-open-robot.md)):

- **Non-commercial weights or code:** Oído, Ito and `vtts` forbid commercial use without a separate agreement [5][6][15]. Edge Impulse's free Developer Plan restricts commercial deployment; commercial products need its Enterprise Plan [16].
- **Copyleft (GPL):** ESP8266SAM, Talkie, and parts of `babytalk` and Ito (`espeak-ng`) are GPL-3.0, which requires releasing your firmware source if you distribute the device [6][11][14].
- **Chip-locked:** ESP-SR and ESP-Skainet are free for commercial products, **only on Espressif chips** [1].
- **Permissive for products:** `whistle-esp32` (Apache-2.0) [7], `esp32-pie-asr` (Apache-2.0 code, CC BY-SA 4.0 weights) [8], `esp32-p4-tts` (Apache-2.0 component — verify each voice model) [9], and pre-rendered clips from commercially allowed [Piper voices](../robot-learning/models/piper-tts.md#two-licences-engine-and-voice).

**"Stop" by voice is never a safety stop.** On-chip recognisers miss words beside running motors. Keep a physical [emergency stop](size-the-power-and-the-emergency-stop.md#8-the-emergency-stop).

## When the answer changes

- **You need free Bangla conversation or open Bangla dictation:** do not try to squeeze it onto an ESP32. Use the ESP32 as a thin audio front end over Wi-Fi to a Raspberry Pi 5 or PC running [TinyASR or Vosk](../robot-learning/models/whisper.md#bangla) and [Piper](../robot-learning/models/piper-tts.md#bangla), or pick a server-backed firmware from [Choose the firmware for a talking device](choose-voice-firmware.md).
- **You only want 10–15 offline commands with zero ML setup:** wire a DFRobot SEN0539-EN over I2C or UART [4] and keep your ESP32 free for motors.
- **You already have a Raspberry Pi or Jetson on the robot:** run speech there instead ([Give a robot a voice](give-a-robot-a-voice.md)), and let the ESP32 handle motors and sensors.

## Sources

1. [ESP-SR: README, chip support and licence](https://github.com/espressif/esp-sr), accessed 2026-12-31
2. [Edge Impulse docs: keyword spotting](https://docs.edgeimpulse.com/tutorials/end-to-end/keyword-spotting), accessed 2026-12-31
3. [Edge Impulse docs: EON Compiler](https://docs.edgeimpulse.com/studio/projects/deployment/eon-compiler), accessed 2026-12-31
4. [DFRobot: offline voice recognition module SEN0539-EN](https://www.dfrobot.com/product-2665.html), accessed 2026-12-31
5. [Lokutor: Oído repository](https://github.com/lokutor-ai/oido) and [paper arXiv:2610.13447](https://arxiv.org/abs/2610.13447), accessed 2026-12-31
6. [Lokutor: Ito repository](https://github.com/lokutor-ai/ito), accessed 2026-12-31
7. [whistle-esp32: Cactus Whistle on ESP32-S3](https://github.com/andrisgauracs/whistle-esp32), accessed 2026-12-31
8. [esp32-pie-asr: Zipformer2 streaming ASR on ESP32-P4](https://github.com/BoumedineBillal/esp32-pie-asr), accessed 2026-12-31
9. [esp32-p4-tts: neural TTS ESP-IDF component for ESP32-P4](https://github.com/fpt/esp32-p4-tts), accessed 2026-12-31
10. Espressif datasheets: [ESP32](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf), [ESP32-S3](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf), [ESP32-P4](https://www.espressif.com/sites/default/files/documentation/esp32-p4_datasheet_en.pdf) and [ESP32-C3](https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf), accessed 2026-12-31
11. [ESP8266SAM: SAM speech synthesizer for ESP8266/ESP32](https://github.com/earlephilhower/ESP8266SAM) and [Talkie: LPC speech synthesizer](https://github.com/ArminJo/Talkie), accessed 2026-12-31
12. [ESP-SR docs: speech synthesis (ESP-TTS)](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/speech_synthesis/readme.html), accessed 2026-12-31
13. [Wong and others: TinySpeech (arXiv:2008.04245)](https://arxiv.org/abs/2008.04245), accessed 2026-12-31
14. [babytalk: offline STT and TTS for ESP32-S3 and ESP32-P4](https://github.com/tlack/babytalk), accessed 2026-12-31
15. [vtts: tiny multilingual C99 TTS for ESP32-S3 and ESP32-P4](https://github.com/tuanpmt/vtts), accessed 2026-12-31
16. [Edge Impulse: legal terms](https://edgeimpulse.com/legal/terms-of-service) and [pricing](https://www.edgeimpulse.com/pricing), accessed 2026-12-31
17. [ESP32-robot-piloting-with-TinySpeech](https://github.com/antonin-lfv/ESP32-robot-piloting-with-TinySpeech), accessed 2026-12-31
18. [microWakeWord: README](https://github.com/OHF-Voice/micro-wake-word), accessed 2026-12-31
19. Adafruit: [I2S microphone SPH0645LM4H](https://www.adafruit.com/product/3421) and [MAX98357A I2S class-D amplifier](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts), accessed 2026-12-31
20. [Waveshare: ESP32-S3-AUDIO-Board documentation](https://docs.waveshare.com/ESP32-S3-AUDIO-Board), accessed 2026-12-31
