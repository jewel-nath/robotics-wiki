---
type: tool
name: LVGL
summary: The free C library that draws faces, buttons and menus on the small screens of ESP32, STM32 and other boards, with ready drivers for common screens and touch panels, a simulator on the PC, and XML screens that an AI agent can write and check; it cannot yet join the letters of Bangla, Hindi or Thai.
tags: [esp32, faces-screens, stm32, arduino]
keywords: [lvgl, gui, screen, display, robot-face, touch-screen, esp32-s3, esp-idf, platformio, st7789, fonts, text-shaping, bangla, hindi, arabic, harfbuzz, lvml]
kind: library
area: firmware
support:
license: MIT
links: {repo: "https://github.com/lvgl/lvgl", docs: "https://lvgl.io/docs/open", site: "https://lvgl.io"}
version: {tested: , latest: "9.6.1", as_of: 2026-12-24}
platforms: [linux, windows, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-24
---

# LVGL

Draws labels, buttons, charts, pictures and animations on a small screen, in C, and needs no other library [1]. Robot
builders use it for a face, a status screen or a touch remote control. [xiaozhi-esp32](xiaozhi-esp32.md) draws its
screens with it.

## When to use it

- **Menus, touch, text or charts on a microcontroller.** A usual screen needs about 100 kB of RAM and 200 to 300 kB of
  flash, the smallest setup 32 kB and 128 kB [1].
- **Only two eyes on a small OLED:** [RoboEyes](https://github.com/FluxGarage/RoboEyes) (GPL-3.0) is less work.
- **Only pictures and a few words:** a plain drawing library such as
  [LovyanGFX](https://github.com/lovyan03/LovyanGFX) (FreeBSD licence).

## Setup

With ESP-IDF 5.2 or newer, Espressif's helper joins LVGL, the screen and the touch panel [2][3]:

```bash
idf.py add-dependency "espressif/esp_lvgl_port^2.3.0"
```

- **A board on Espressif's list:** add its board package and call `bsp_display_start()` [2].
- **A screen wired by hand:** `espressif/esp_bsp_generic` knows the ST7789, ILI9341 and GC9A01 [2].
- **Arduino, PlatformIO, Zephyr and STM32** have it too [1].
- **On the PC first:** ready projects show the same screen in a window on Windows, Linux or macOS
  ([docs](https://lvgl.io/docs/open/integration/pc)). Draw there, flash later.

## How an agent works with it

- **In C,** like the rest of the firmware. Build for the PC as well, so that the agent can look at a picture of its work.
- **In XML (LVML),** which the makers recommend for new screens [1]. Their command line tool checks the XML without an
  account, up to 10 files. Exporting C and taking screenshots need a sign-in, free only for non-commercial use and
  evaluation [4]. A company pays for the tool, not for LVGL.
- An MCP server of the makers answers from the documentation [4].

## Traps

- **Bangla, Hindi and Thai come out wrong.** LVGL picks each letter on its own, and these scripts join or stack them
  [5]. Its README lists Hindi [1], its documentation says "limited support" [6], and a report of July 2026 shows the word
  "Hindi" itself drawn wrong ([issue 10370](https://github.com/lvgl/lvgl/issues/10370)). **Use pictures:**
  [how to do it](../../guides/choose-voice-firmware.md#bangla-hindi-and-arabic-on-the-screen).
- **The cure exists only in a fork.** A change with HarfBuzz was closed in November 2026. A tester found Hindi, Nepali and
  the Bengali script right with it. It takes about 157 kB of flash, and on an ESP32-C3 its example needed 10 s for the
  first drawing and 1.5 s after that [7]. An interface for such engines is planned for version 10 [5].
- **Arabic and Persian** need `LV_USE_BIDI` and `LV_USE_ARABIC_PERSIAN_CHARS`. Urdu's own letters are not joined [5].
- **Crashes when two tasks draw.** Put every call from your own task between `lvgl_port_lock(0)` and
  `lvgl_port_unlock()` [3].
- **Old examples do not fit.** Some functions of version 8 do not work in version 9 [3]. Tell an AI agent which one you
  use, and let it read the header files.
- **A new version arrives by itself** unless you name one in `idf_component.yml` [2].
- **Slow with ESP-IDF's usual settings,** which save space: `CONFIG_COMPILER_OPTIMIZATION_PERF=y` gives up to 30 % more
  speed ([tips](https://lvgl.io/docs/open/integration/chip_vendors/espressif/tips_and_tricks)).

## Alternatives

A voice and a face together: [Choose the firmware for a talking device](../../guides/choose-voice-firmware.md). Boards with
a screen: [Choose a desk pet board and parts](../../guides/choose-a-desk-pet-board-and-parts.md).

## Sources

1. [LVGL: README and releases](https://github.com/lvgl/lvgl), accessed 2026-12-24
2. [LVGL docs: add LVGL to an ESP-IDF project](https://lvgl.io/docs/open/integration/chip_vendors/espressif/add_lvgl_to_esp32_idf_project), accessed 2026-12-24
3. [Espressif: esp_lvgl_port 2.9.3](https://components.espressif.com/components/espressif/esp_lvgl_port), accessed 2026-12-24
4. [LVGL Pro docs: AI integration](https://lvgl.io/docs/pro/ai), accessed 2026-12-24
5. [LVGL issue 10960: text shaping interface, planned for version 10](https://github.com/lvgl/lvgl/issues/10960), accessed 2026-12-24
6. [LVGL docs: fonts, typesetting](https://lvgl.io/docs/open/main-modules/fonts/overview), accessed 2026-12-24
7. [LVGL change 9756: many languages with HarfBuzz, closed 2026-11-06](https://github.com/lvgl/lvgl/pull/9756), accessed 2026-12-24
