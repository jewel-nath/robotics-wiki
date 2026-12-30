---
type: tool
name: Edge Impulse keyword spotting
summary: "Cloud-trained keyword spotting exported as a C++ or Arduino library for microcontrollers including ESP32, ESP32-S3 and ESP32-C3; works with custom words in any language (Bangla included) without PSRAM, using the EON Compiler, with commercial deployment gated to paid plans."
tags: [voice, esp32, edge-ai, arduino, bangladesh]
keywords: [edge-impulse, eon-compiler, keyword-spotting, kws, wake-word, tinyml, mfcc, esp32-s3, esp32-c3, esp-idf, tflite-micro, custom-commands, bangla, bengali, offline]
kind: tool
area: firmware
support: documented
license: "BSD-3-Clause-Clear for inferencing-sdk-cpp; proprietary Studio and EON Compiler (free Developer plan restricts commercial deployment)"
links: {repo: "https://github.com/edgeimpulse/inferencing-sdk-cpp", docs: "https://docs.edgeimpulse.com/tutorials/end-to-end/keyword-spotting", site: "https://www.edgeimpulse.com/pricing"}
version: {tested: , latest: , as_of: 2026-12-31}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-31
---

# Edge Impulse keyword spotting

A hosted workflow that trains a small audio classifier on your own spoken words and exports standalone C++ source code for [ESP-IDF](esp-idf.md), [Arduino](arduino.md) or other microcontrollers [1][2]. Robot builders use it when they need a custom wake word or a handful of offline voice commands in a language that ready libraries do not ship, such as **Bangla** [1]. Where it fits among all ESP32 speech options: [Choose speech for an ESP32](../../guides/choose-speech-for-an-esp32.md).

## When to use it

- **Custom words in Bangla or any unsupported language:** record samples of your commands (for example "thamo", "samne jao") plus background noise, train an MFCC/MFE + small CNN/DNN classifier in Studio, and run it fully offline on the chip [1].
- **Tiny boards without PSRAM:** unlike [ESP-SR](esp-sr.md) MultiNet or neural ASR, a small keyword spotter fits inside the internal SRAM of a classic ESP32 or ESP32-C3 [2].
- **Not for open sentences:** it only picks from the fixed classes you trained.
- **Not for a closed product on the free tier:** check the Developer vs Enterprise terms before shipping [3].

## Setup

1. Follow the audio tutorial *keyword spotting* in Edge Impulse Studio: collect 1-second clips of each word, plus `noise` and `unknown` classes, at 16 kHz [1].
2. Add an MFCC or MFE processing block and a small classification block, then train and check the on-device RAM/flash estimate [1][2].
3. Export as a **C++ library** (for ESP-IDF) or **Arduino library** with the **EON Compiler** enabled [2].
   - **EON Compiler** (maker's figures): compiles the model directly to C++ instead of shipping a TensorFlow Lite for Microcontrollers interpreter, cutting RAM by **25 to 65 %** and flash by **10 to 35 %** at the same accuracy [2].
4. Feed audio continuously from an I2S microphone (such as the SPH0645LM4H on 3.3 V) on one core while motors or Wi-Fi run on the other.

## Traps

- **Free plan is not a free commercial licence.** Although `inferencing-sdk-cpp` itself is under the Clear BSD licence (with Apache-2.0 third-party parts such as TensorFlow Lite for Microcontrollers) [4], exported models and Edge Impulse's free Developer Plan covers internal research and pre-production use only; commercial production deployment and the extra RAM-optimized EON Compiler tier require an Enterprise Plan [2][3]. See [Choose a licence for an open robot](../../guides/choose-a-licence-for-an-open-robot.md).
- **Training happens on Edge Impulse's servers.** Do not upload recordings of people without their consent.
- **Few speakers mean poor generalisation.** A model trained only on one voice in a quiet room misses other voices and fails beside running motors: include recordings with your robot's motors and fans on in the `noise` class.

## Alternatives

- [ESP-SR](esp-sr.md): free for commercial products on Espressif chips, with up to 300 English or Chinese commands without recording a dataset (no Bangla).
- [microWakeWord](../../robot-learning/models/wake-words.md) (Apache-2.0): open-source TFLite Micro wake-word training and runtime, mainly used with ESPHome.
- **DFRobot SEN0539-EN:** hardware module that learns 17 commands in any language by voice with zero training code.

## Sources

1. [Edge Impulse docs: keyword spotting](https://docs.edgeimpulse.com/tutorials/end-to-end/keyword-spotting), accessed 2026-12-31
2. [Edge Impulse docs: EON Compiler](https://docs.edgeimpulse.com/studio/projects/deployment/eon-compiler), accessed 2026-12-31
3. [Edge Impulse: legal terms](https://edgeimpulse.com/legal/terms-of-service) and [pricing](https://www.edgeimpulse.com/pricing), accessed 2026-12-31
4. [Edge Impulse: `inferencing-sdk-cpp` repository and Clear BSD licence](https://github.com/edgeimpulse/inferencing-sdk-cpp), accessed 2026-12-31
