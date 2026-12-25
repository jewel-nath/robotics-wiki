---
type: tool
name: xiaozhi-esp32
summary: Open firmware that turns an ESP32 board with a microphone and a speaker into a voice assistant behind a large language model, with 171 ready builds, wake word, echo cancellation, a face on the screen and tools the model can call on the device; it talks to its maker's server until you change that.
tags: [voice, esp32, faces-screens, iot, web, deployment]
keywords: [xiaozhi, esp32-s3, esp32-p4, voice-assistant, llm, wake-word, echo-cancellation, opus, websocket, mqtt, mcp, lvgl, esp-idf, ota, self-hosted]
kind: framework
area: firmware
support:
license: MIT
links: {repo: "https://github.com/78/xiaozhi-esp32", docs: "https://docs.xiaozhi.me/en/", site: "https://xiaozhi.me"}
version: {tested: , latest: "2.6.0", as_of: 2026-12-24}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-24
---

# xiaozhi-esp32

Firmware for a small device that listens, asks a large language model and answers aloud. It has 34,979 stars and is
written in C++ on [ESP-IDF](esp-idf.md) [1]. Robot builders use it to give a robot a voice, because the model can also
call the device's own tools: servos, lights, GPIO [1][2].

## When to use it

- **You want a talking board today:** flash a ready file, no toolchain needed [1].
- **Your board is on its list,** 138 folders and 171 builds: ESP32-S3-BOX-3, M5Stack CoreS3, many by Waveshare and
  LilyGO, and [Stack-chan](../../robots/stack-chan.md) [1].
- **Not when** the device is more a timer, a remote or a robot than a conversation:
  [Choose the firmware for a talking device](../../guides/choose-voice-firmware.md).

## Setup

Version 2.6.0 came out on 2026-11-13. It needs ESP-IDF 6.0.1 or newer; 5.x no longer works. Its README recommends the
branch `release/v6.1`, not the tag `v6.1`, because of a Wi-Fi fault on the ESP32-C3 [1]. Without a toolchain: flash the
file for your board, join the device's Wi-Fi hotspot with a phone, give it your network, and enter the code it shows on
xiaozhi.me [1][3].

## How it works

| Part | What it does |
|---|---|
| On the device | wake word and echo cancellation with Espressif's [ESP-SR](esp-sr.md) 2.4.7, Opus sound in frames of 60 ms, a face and text with LVGL 9.5 [2][4] |
| Link | WebSocket, or MQTT with UDP for the sound; JSON in text frames, sound in binary ones [2] |
| Server | speech to text, the model, text to speech, or one realtime voice model. xiaozhi.me gives personal users Qwen's realtime model free [1] |
| Tools | the device tells the model which tools it has, over MCP. Your robot's moves become such tools [1] |

**Your own server:** [xiaozhi-esp32-server](https://github.com/xinnan-tech/xiaozhi-esp32-server) (MIT, in Python, Java
and Vue) runs the other end, with local speech recognition if you like. Its README says it is not complete, has passed
no security check and must not be used in production [5]. There are others in Java and Go [1].

## How an agent works with it

- A board of your own gets its own folder and its own build name; the guide is `docs/custom-board.md` [1].
- Build with `idf.py` as for any ESP-IDF project; after changing the ESP-IDF version, update its submodules and run
  `idf.py fullclean` [1].

## Traps

- **It calls home.** Every build asks `https://api.tenclass.net/xiaozhi/ota/` at each start for its settings and for new
  firmware, and sends the device's hardware address [3][4]. Set `CONFIG_OTA_URL` to your own server before you give a
  device to anybody.
- **The free server is for personal use.** A maker of xiaozhi devices says that the commercial version costs a licence
  fee and is bound to each device [6].
- **It interrupts itself** on some boards: the microphone hears the speaker. A fix with a noise filter waits as change
  2487 [7]. ESP-SR 3.0 of 2026-12-15 has a stronger echo canceller [8], which this firmware does not use yet.
- **The fonts have no licence.** The font package `78/xiaozhi-fonts` holds no licence file (checked 2026-12-24). Make
  your own from Noto before you ship.
- **It is big and moves fast:** 0.7 MB of source for the core and 4 MB for the boards (counted 2026-12-24), with a
  release about every month. A fork must follow or fall behind.

## Alternatives

ElatoAI, ESPHome with Home Assistant, ESP-Claw, or firmware of your own:
[compared here](../../guides/choose-voice-firmware.md). Boards for it:
[Choose a desk pet board and parts](../../guides/choose-a-desk-pet-board-and-parts.md).

## Sources

1. [xiaozhi-esp32: README, releases and board folders](https://github.com/78/xiaozhi-esp32), accessed 2026-12-24
2. [xiaozhi-esp32: WebSocket protocol](https://github.com/78/xiaozhi-esp32/blob/main/docs/websocket.md), accessed 2026-12-24
3. [xiaozhi-esp32: start-up request, activation and updates](https://github.com/78/xiaozhi-esp32/blob/main/docs/ota.md), accessed 2026-12-24
4. [xiaozhi-esp32: idf_component.yml and Kconfig.projbuild](https://github.com/78/xiaozhi-esp32/tree/main/main), accessed 2026-12-24
5. [xiaozhi-esp32-server: README](https://github.com/xinnan-tech/xiaozhi-esp32-server/blob/main/docs/readme/README_en.md), accessed 2026-12-24
6. [AI-Thinker: questions about its xiaozhi devices](https://docs.ai-thinker.com/en/aipi-palchatv2/FAQ.html), accessed 2026-12-24
7. [xiaozhi-esp32 issue 2251, with the proposed change 2487](https://github.com/78/xiaozhi-esp32/issues/2251), accessed 2026-12-24
8. [ESP-SR: README and news](https://github.com/espressif/esp-sr), accessed 2026-12-24
