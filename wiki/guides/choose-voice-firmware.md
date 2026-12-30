---
type: guide
name: Choose the firmware for a talking device
summary: How to give a small ESP32 robot or gadget a voice - xiaozhi as it is, with your own server or as a fork, ElatoAI, ESPHome with Home Assistant, Espressif's agent ESP-Claw, or firmware of your own on ESP-IDF - with what each needs, what a fork really costs, where the thinking runs, and why Bangla and Hindi text needs a trick.
tags: [voice, esp32, iot]
keywords: [voice-assistant, firmware, esp32-s3, xiaozhi, elatoai, esphome, home-assistant, esp-claw, esp-idf, esp-sr, wake-word, push-to-talk, echo-cancellation, llm, lvgl, bangla, hindi, text-shaping, fork]
question: Which firmware should give my small robot or gadget a voice, and should I fork one or write my own?
options: [xiaozhi-esp32, "xiaozhi-esp32 with your own server", "a fork of xiaozhi-esp32", ElatoAI, "ESPHome with Home Assistant", ESP-Claw, "your own firmware on ESP-IDF"]
recommendation: "xiaozhi-esp32 on a board it supports for a demo or a private robot; ESPHome with Home Assistant when the voice must stay in the house; your own firmware on ESP-IDF with Espressif's speech and sound components when the product is not mainly a conversation and push-to-talk is enough; a fork only when hands-free talking must work in the first version. Bangla and Hindi text goes to the screen as pictures: LVGL cannot join their letters yet."
evidence: researched
last_verified: 2026-12-24
---

# Choose the firmware for a talking device

For builders of a small robot, toy or gadget with a [microphone, a speaker](../components/displays-audio/microphone-speaker.md) and an ESP32. For speech recognition and text to speech that run offline on the ESP32 itself: [Choose speech for an ESP32](choose-speech-for-an-esp32.md). Which microphones, and how a robot does not hear itself:
[Choose ears for a robot](choose-ears-for-a-robot.md). The boards are in
[Choose a desk pet board and parts](choose-a-desk-pet-board-and-parts.md). For motors and sensors under ROS 2 read
[Choose an MCU and firmware stack](choose-an-mcu-and-firmware-stack.md) instead. The robot has a Raspberry Pi, a Jetson or a PC beside it?
[Give a robot a voice](give-a-robot-a-voice.md).

## Short answer

- **A demo, or a robot for yourself:** [xiaozhi-esp32](../software/firmware/xiaozhi-esp32.md) on a board it supports. It talks
  the same day [1].
- **The voice must not leave the house:** ESPHome on the device and Home Assistant on a computer beside it [2][3].
- **A product that is more than a conversation,** such as a timer, a remote or a robot with its own face: your own
  firmware on [ESP-IDF](../software/firmware/esp-idf.md), with Espressif's ready parts for sound, codec, link and updates. Let
  the user hold a button to talk.
- **Fork xiaozhi only if people must talk over the device, hands-free, in version one.** That is what it has solved and
  you have not.
- **Whichever you take:** decide first which server hears the user, and make everything but the voice work without it.

## What decides it

- **Hold a button, or just speak?** With a button the speaker is silent while the user talks, so no echo cancellation
  and no wake word are needed. Hands-free needs both, an ESP32-S3, -P4 or -S31, and a second look at the echo: even good
  boards [interrupt themselves](../software/firmware/xiaozhi-esp32.md#traps).
- **Where the thinking runs.** On the chip itself, [ESP-SR](../software/firmware/esp-sr.md) runs a wake word and up to 300 fixed commands in Chinese or English [4], and newer 2026 engines also run small English open-vocabulary STT and neural TTS on an ESP32-S3 or ESP32-P4 with 8 to 32 MB PSRAM ([Choose speech for an ESP32](choose-speech-for-an-esp32.md)). Free conversation with a language model and open Bangla speech still run on a computer in the house or in a cloud.
- **How much of the screen is yours.** Voice firmwares are built around a conversation. Cards, timers and games of your
  own are new work on every path.
- **Who pays for the voice.** Each minute costs money every month:
  [the figures for a desk pet](cost-and-price-a-desk-pet-in-bangladesh.md#how-to-pay-for-voice).

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| [xiaozhi-esp32](../software/firmware/xiaozhi-esp32.md) as it is | free for personal users [1] | 171 ready builds, wake word, echo cancellation, a face, tools for the model | your users' voices go to its maker's server; commercial use is another matter | demo, workshop, private robot |
| The same with your own server | your computer and your speech and model bills | you choose the voices and the model, even local ones | the best-known server says itself that it is not ready for production [5] | learning, a closed group |
| A fork of it | see below | hands-free from the start | you carry 171 builds you do not need, and follow a release a month | hands-free in version one |
| [ElatoAI](https://github.com/akdeb/ElatoAI) | free, MIT; speech services billed [6] | Arduino or PlatformIO; OpenAI, Gemini, Grok, ElevenLabs and more; runs without PSRAM; server on Deno, FastAPI or Cloudflare | 2 to 3 s to start; the device does not notice when you interrupt [6] | Arduino people, a toy with one voice service |
| [ESPHome](https://esphome.io/components/voice_assistant/) with Home Assistant | free; the ready device costs $69 [2] | speech can stay in the house; dozens of languages, Bengali among them [2]; configured in YAML | needs Home Assistant running [3]; its docs warn of crashes when other parts take the memory [3] | a voice for the home and its robots |
| [ESP-Claw](https://github.com/espressif/esp-claw) 0.2.0 | free, Apache-2.0; the model billed [7] | an agent on the chip itself: chat with it in Telegram or WeChat and it writes its own small programs | young; made for text chat, its README names no speech | a gadget that people reprogram by chatting |
| Your own on ESP-IDF | your time | only what you need; no foreign server; you know every line | hands-free is months of work | a product with its own idea |

### The parts for your own firmware

| Job | Espressif's component |
|---|---|
| Microphone and speaker chips such as ES8311 and ES7210 | [`esp_codec_dev`](https://components.espressif.com/components/espressif/esp_codec_dev) |
| Pack the voice (Opus) | [`esp_audio_codec`](https://components.espressif.com/components/espressif/esp_audio_codec) |
| Link to the server | [`esp_websocket_client`](https://components.espressif.com/components/espressif/esp_websocket_client), with the [rules for the link](connect-a-device-to-the-cloud.md) |
| Wake word, echo and noise, later | [ESP-SR](../software/firmware/esp-sr.md) 3.0. Its licence allows only Espressif's chips [4] |
| New firmware over the air | ESP-IDF's own, with [return to the old version](connect-a-device-to-the-cloud.md#updates-over-the-air) |

You may read xiaozhi's code and copy parts of it: it is MIT, so keep its copyright notice in each file you take and list
it with your product.

## What a fork really costs

- **Its settings point at another company.** Each build asks its maker's server for settings and updates until you
  change it.
- **Its fonts have no licence,** so you replace them.
- **It is chat first.** Your screens fight with its state machine: idle, listening, speaking.
- **It moves.** Five releases between July and November 2026 [1]. In 2026 it also dropped ESP-IDF 5.

A private build compared both ways on paper in December 2026, for one developer with an AI agent. **These are estimates,
good to about half, not measurements:**

| Person-weeks | Fork | Own firmware |
|---|---|---|
| Board, sound, Opus, Wi-Fi setup | 1.5 | 5 to 7.5 |
| Learning and reshaping the other project's code | 1 to 3 | 0 |
| Link to its own server, screens, logic, updates, power | 8 to 12 | 9 to 13 |
| Safe production: signed start, encrypted flash, factory test | 1 to 2 | 1 to 2 |
| **First version, with a button to talk** | **12 to 19** | **15 to 23** |
| Hands-free talking, later | 1 to 2 | 4 to 6 |

So a fork saves about a month at first, and more if it must be hands-free. Your own code saves following somebody else's
changes for years.

## Bangla, Hindi and Arabic on the screen

**[LVGL](../software/firmware/lvgl.md), the usual screen library for these chips, cannot yet draw Bangla or Hindi properly,**
even though its README lists Hindi. It takes letter by letter, while these scripts join letters into new shapes. A
change that added this was closed in November 2026 without being merged; the makers plan an interface of their own for
version 10 [8]. Arabic and Persian work once two [settings](../software/firmware/lvgl.md#traps) are on. Until then:

- **Fixed phrases:** draw them on a computer when you build, and store them as pictures.
- **Text that changes,** such as a name or a task: let the server draw it as a small picture and send that. A browser or
  HarfBuzz shapes it right.
- **Test with a native reader** before you promise the language. xiaozhi's way of sending missing letters one by one [9]
  does not join them either.

Speech is another matter: many speech services know Bangla and Hindi even when the screen does not, and both now [run on a computer of your own](give-a-robot-a-voice.md#bangla-and-other-languages).

## When the answer changes

- **LVGL 10 comes out with text shaping:** test it, and drop the pictures.
- **xiaozhi moves to ESP-SR 3.0:** its new echo canceller is meant for loud playback [4]. Hands-free on small boards may
  get easier.
- **The device moves or lifts something:** the voice may ask, but the limits and the stop belong in the motor firmware,
  not in the model's tools.
- **Children use it:** [the safety and data questions](../applications/desktop-pets.md#gaps) come before the firmware.

## Sources

1. [xiaozhi-esp32: README and releases](https://github.com/78/xiaozhi-esp32), accessed 2026-12-24
2. [Home Assistant Voice Preview Edition](https://www.home-assistant.io/voice-pe/), accessed 2026-12-24
3. [ESPHome: voice assistant](https://esphome.io/components/voice_assistant/), accessed 2026-12-24
4. [ESP-SR: README, news and licence](https://github.com/espressif/esp-sr), accessed 2026-12-24
5. [xiaozhi-esp32-server: README, warnings](https://github.com/xinnan-tech/xiaozhi-esp32-server/blob/main/docs/readme/README_en.md), accessed 2026-12-24
6. [ElatoAI: README](https://github.com/akdeb/ElatoAI), accessed 2026-12-24
7. [ESP-Claw: README and releases](https://github.com/espressif/esp-claw), accessed 2026-12-24
8. [LVGL issue 10960: text shaping interface, planned for version 10](https://github.com/lvgl/lvgl/issues/10960), accessed 2026-12-24
9. [xiaozhi-esp32: sending missing letters](https://github.com/78/xiaozhi-esp32/blob/main/docs/glyph-push.md), accessed 2026-12-24
