---
type: tool
name: Oído and Ito (on-chip speech for ESP32)
summary: "Open-vocabulary speech to text (Oído) and streaming neural text to speech (Ito) that run faster than real time on an ESP32-S3 without a cloud or NPU; GPL-3.0 code and non-commercial CC BY-NC-SA 4.0 weights, compared with permissive ESP32-S3 and ESP32-P4 peers."
tags: [voice, esp32, edge-ai, non-commercial]
keywords: [oido, ito, lokutor, esp32-s3, esp32-p4, speech-to-text, text-to-speech, stt, tts, asr, open-vocabulary, offline, conformer, esp-idf, psram, esp32-pie-asr, whistle-esp32, esp32-p4-tts, vtts, babytalk]
kind: model
area: perception
support:
license: GPL-3.0-only
weights_license: "CC BY-NC-SA 4.0 with extra terms: non-commercial only without a written agreement from Lokutor"
links: {repo: "https://github.com/lokutor-ai/oido", docs: "https://arxiv.org/abs/2610.13447", site: "https://github.com/lokutor-ai/ito"}
version: {tested: , latest: "v2", as_of: 2026-12-31}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-31
---

# Oído and Ito (on-chip speech for ESP32)

Two sibling [ESP-IDF](../../software/firmware/esp-idf.md) projects by Lokutor that put full neural speech on a commodity ESP32-S3 (8 MB PSRAM, 16 MB flash) with no cloud and no NPU [1][2][3]. **Oído** (published October 2026) does open-vocabulary speech to text [2]; **Ito** does streaming neural text to speech [3]. Where they fit among all ESP32 speech options: [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md).

## When to use it

- **Hobby, classroom or research robot on an ESP32-S3** that needs open English (or Spanish STT) speech without Wi-Fi or a Linux board [1][3].
- **Do not use in a product** without a separate commercial agreement from Lokutor: both the Oído and Ito weights are non-commercial (CC BY-NC-SA 4.0), and the firmware code is GPL-3.0 (Ito also embeds `espeak-ng`, GPL-3.0) [1][3].
- **Fixed English or Chinese commands only:** [ESP-SR](../../software/firmware/esp-sr.md) is lighter and allows commercial products on Espressif chips.
- **Bangla or other languages:** neither Oído nor Ito supports Bangla [1][3]. Use a computer with [TinyASR or Vosk](whisper.md#bangla) and [Piper](piper-tts.md#bangla), or pre-recorded clips.

## How fast, how good

All figures below are the makers' own (paper and repositories); we have not run them on hardware.

| Engine | Job | Hardware | Speed (maker's figure) | Quality / size (maker's figure) | Languages |
|---|---|---|---|---|---|
| **Oído v2** [1][2] | Open-vocab streaming STT (quantized Conformer-CTC, int4/int8) | ESP32-S3, 240 MHz, 8 MB Octal PSRAM, 16 MB flash | **0.54–0.72× real time** on one core | 7.1 % / 16.4 % WER on LibriSpeech test-clean / test-other in streaming mode with on-chip LM (variant A) | English (v2), Spanish (v1) |
| **Ito** [3] | Streaming neural TTS (24 kHz) | ESP32-S3, 240 MHz, 8 MB Octal PSRAM, 16 MB flash | **0.61–0.66× real time**; first chunk (~125 ms audio) in **180–184 ms**; gap-free start 222–250 ms | ~3.3 M params (~3.8–4.9 MB weights), ~5.4 MB peak PSRAM; UTMOS ~4.46 | English only |

## Setup

Both ship as ESP-IDF components with hand-tuned int4/int8 SIMD kernels for the ESP32-S3 Xtensa LX7, plus host-simulation tools to test on a PC before flashing [1][3].

- Hardware baseline: an ESP32-S3 board with **8 MB Octal PSRAM** and **16 MB flash**, an I2S microphone (for Oído) and an I2S amplifier/speaker (for Ito) [1][2][3].
- Model weights are fetched from Hugging Face (`lokutor-ai`) and flashed to dedicated data partitions [1][3].

## Traps

- **Non-commercial weights and GPL code.** Shipping either model in a sold robot breaks CC BY-NC-SA 4.0 unless you hold a commercial licence from Lokutor [1][3]. See [Choose a licence for an open robot](../../guides/choose-a-licence-for-an-open-robot.md).
- **Tight memory budget.** Running Oído and Ito at the same time on one 8 MB PSRAM chip leaves little room for screens, Wi-Fi and motor loops; test your full firmware before fixing a board.
- **No echo cancellation built in.** Pair with push-to-talk or an echo-cancelling front end so the robot does not transcribe Ito's own voice.
- **Young projects.** Oído's paper is from October 2026 [2]; pin the exact commit and weight revision you test.

## Alternatives on ESP32-S3 and ESP32-P4

Other 2026 on-chip neural speech projects (all figures are the makers' own, not measured by us):

| Project | Job | Chip and memory | Speed / size | Languages | Licence |
|---|---|---|---|---|---|
| **[esp32-pie-asr](https://github.com/BoumedineBillal/esp32-pie-asr)** [4] | Streaming Zipformer2 STT (Kroko 2/4-bit) | ESP32-P4 rev v3, **32 MB PSRAM**, microSD | ~0.70× real time (0.90 s per 1.28 s chunk); 4.34 % WER on LibriSpeech test-clean | English, French | Apache-2.0 code; CC BY-SA 4.0 weights |
| **[whistle-esp32](https://github.com/andrisgauracs/whistle-esp32)** [5] | Open-vocab STT (trimmed Cactus Whistle) | ESP32-S3, 8 MB PSRAM, 16 MB flash | ~6.3 s for a ~2 s command; 14.5 MB in flash | 7 European (EN, DE, FR, ES, IT, NL, PL) | Apache-2.0 |
| **[esp32-p4-tts](https://github.com/fpt/esp32-p4-tts)** [6] | Neural TTS (24 kHz, Leokani / Chibi) | ESP32-P4 rev v3, **32 MB PSRAM**, 16+ MB flash | ~1.27× real time (EN), ~1.41× (JA); 10–18 MB PSRAM | EN, JA (text); DE, ES, FR, IT (phonemes) | Apache-2.0 component (check model terms) |
| **[babytalk](https://github.com/tlack/babytalk)** [7] | Offline STT + TTS (MicroPython / AtomVM) | ESP32-S3 or P4 + PSRAM | ~6 MB flash STT, ~1.9 MB flash TTS, ~84.5 KB internal RAM | English | MIT code; CC BY 4.0 models, GPL third-party parts |
| **[vtts](https://github.com/tuanpmt/vtts)** [8] | Tiny C99 int8 TTS (no `malloc`) | ESP32-S3 or P4 | Fixed scratch arena | EN, VI, ZH | PolyForm Noncommercial (≤ v0.13 Apache-2.0); CC BY-NC 4.0 weights |

## Sources

1. [Lokutor: Oído repository and licence](https://github.com/lokutor-ai/oido), accessed 2026-12-31
2. [Varela Sánchez and Martín-Coello Juárez: Oído paper (arXiv:2610.13447, October 2026)](https://arxiv.org/abs/2610.13447), accessed 2026-12-31
3. [Lokutor: Ito repository and licence](https://github.com/lokutor-ai/ito), accessed 2026-12-31
4. [esp32-pie-asr: Zipformer2 streaming ASR on ESP32-P4](https://github.com/BoumedineBillal/esp32-pie-asr), accessed 2026-12-31
5. [whistle-esp32: Cactus Whistle on ESP32-S3](https://github.com/andrisgauracs/whistle-esp32), accessed 2026-12-31
6. [esp32-p4-tts: neural TTS component for ESP32-P4](https://github.com/fpt/esp32-p4-tts), accessed 2026-12-31
7. [babytalk: offline STT and TTS for ESP32](https://github.com/tlack/babytalk), accessed 2026-12-31
8. [vtts: tiny multilingual C99 TTS for ESP32](https://github.com/tuanpmt/vtts), accessed 2026-12-31
