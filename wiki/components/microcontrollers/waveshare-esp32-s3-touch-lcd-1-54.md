---
type: part
name: Waveshare ESP32-S3-Touch-LCD-1.54
summary: A finished 46 mm cube with an ESP32-S3, a 1.54-inch touch screen, two microphones with an echo reference, a speaker, a motion sensor, three buttons and an optional 1000 mAh cell, for faces, remote controls and voice gadgets; with its pins, its power switch and the faults others met.
tags: [voice, esp32, faces-screens, power-design]
keywords: [esp32-s3, waveshare, touch-screen, st7789, cst816, es7210, es8311, qmi8658, echo-cancellation, xiaozhi, desktop-pet, remote-control, lipo, 33869, 33868, 33867, 33866]
kind: board-with-screen
alternatives: [espressif-esp32-s3]
evidence: researched
last_verified: 2026-12-24
---

# Waveshare ESP32-S3-Touch-LCD-1.54

A small cased computer with a touch face, ears, a voice and a motion sensor [1][2]. It suits a robot's face, a pocket
remote control or a talking gadget. It does not suit a robot's motor control: hardly any pin is free.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Screen (in) | Pixels | Cores | Clock (MHz) | Flash (KB) | PSRAM (MB) | Logic (V) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ESP32-S3-Touch-LCD-1.54 (33869) | 1.54 | 240 × 240 | 2 | 240 | 16,384 | 8 | 3.3 | 5 | 49 | 46 × 46 × 22.5 | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$18.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | Runs from its battery too. The shop does not say whether the mass counts the battery |
| ESP32-S3-Touch-LCD-1.54-EN (33868) | 1.54 | 240 × 240 | 2 | 240 | 16,384 | 8 | 3.3 | 5 | — | — | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$16.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | — |
| ESP32-S3-LCD-1.54 (33867) | 1.54 | 240 × 240 | 2 | 240 | 16,384 | 8 | 3.3 | 5 | — | — | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$15.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | — |
| ESP32-S3-LCD-1.54-EN (33866) | 1.54 | 240 × 240 | 2 | 240 | 16,384 | 8 | 3.3 | 5 | — | — | USB, I2C, UART, SPI, Wi-Fi, bluetooth | [$14.99](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), 2026-12-24 | [2026-12-24](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54) | — |
| ESP32-C5-Touch-LCD-1.54 | 1.54 | — | — | — | 32,768 | — | — | — | — | — | USB, Wi-Fi, bluetooth | [$19.99](https://www.waveshare.com/esp32-c5-touch-lcd-1.54.htm), 2026-12-24 | [2026-12-24](https://www.waveshare.com/esp32-c5-touch-lcd-1.54.htm) | The price is the lowest of its versions |
<!-- models:end -->

## Specs

| Spec | Value | Source |
|---|---|---|
| Versions | with or without touch, with or without the battery: the number in brackets is the one to order. "EN" in the name means no battery. Four or more cost a little less each | [1][2] |
| Case | visible screen 28.1 mm square; three buttons on top, USB-C below, card slot at the side, four screws at the back | [1][2] |
| Chip | bare ESP32-S3R8, chip antenna on the board | [2][3] |
| Radio | Wi-Fi 802.11b/g/n on 2.4 GHz, Bluetooth 5 LE | [2] |
| Screen | IPS, ST7789 on SPI; touch CST816 on I2C | [2] |
| Sound | ES7210 for two microphones and the echo reference, ES8311 and an NS4150B amplifier for the speaker | [2][3] |
| Motion | QMI8658, accelerometer and gyroscope | [2] |
| Battery | 3.7 V cell of 1000 mAh inside the case, 2-pin MX1.25 plug, ETA6098 charger, level read through a divider of three | [1][3] |
| Not there | a clock chip, a vibration motor, a light for the user | [3] |

### Pins

| Use | GPIO |
|---|---|
| Screen | clock 38, data 39, select 21, data/command 45, reset 40, backlight 46 |
| Touch | reset 47, interrupt 48 |
| I2C for touch, sound and motion | SDA 42, SCL 41 |
| Sound | master clock 8, bit clock 9, word clock 10, in 11, out 12, amplifier on 7 |
| Motion interrupt | 6 |
| Memory card | 13 to 18 |
| Buttons | plus 4, power 5, minus and BOOT 0 |
| Battery | level 1, **hold power 2**, charging 3 |
| On pads | I2C, USB (19, 20) and serial (43, 44) |

## Using it

- **It switches itself off unless the firmware holds it on.** The power button connects the cell only while it is
  pressed. Set GPIO2 high at once after the start, and low to switch off. On USB the board stays on anyway [3].
- **Screen settings that work in the open firmware:** SPI mode 3 at 40 MHz, colours inverted [4].
- **Voice firmware is ready.** [xiaozhi-esp32](../../software/firmware/xiaozhi-esp32.md) has a board definition, with echo
  cancellation switched on [4]. Waveshare's own examples are Apache-2.0 [5].
- **The clock is wrong after a cold start,** since there is no clock chip: fetch the time over Wi-Fi first.
- **Flashing:** if the port does not appear, hold BOOT while plugging in the cable. Switch the board off and on
  afterwards [6].
- **Fit the plastic sheet** between the cell and the board. It insulates them and slows a fire [6].

## Traps

| You see | Cause | Do |
|---|---|---|
| restarts for ever, "invalid scl frequency" in the log | the touch driver's I2C speed is left at 0, which newer ESP-IDF versions refuse | set it yourself: xiaozhi now uses 100 kHz [4][7] |
| stops talking in the middle of a sentence, worse when it is quiet | it hears itself in spite of the echo cancellation. Reported in September 2026; a fix waits as an unmerged change since 6 December | let the user hold a button to talk, or watch the report [8] |
| firmware for the touch version on a board without touch: broken speech and restarts | not explained; the project's author suspects the power supply | flash the build of your own version [9] |
| no radio certificate to show | a bare chip and a printed circuit of Waveshare's own, not a certified module [3] | ask Waveshare before you sell anything with it |

## Alternatives

- **ESP32-C5-Touch-LCD-1.54:** nearly the same cube with 5 GHz Wi-Fi 6 and twice the flash [10]. The C5 has no
  echo cancellation from Espressif: [chips compared](../../guides/choose-a-desk-pet-board-and-parts.md#chips).
- **Other boards with a screen:**
  [Choose a desk pet board and parts](../../guides/choose-a-desk-pet-board-and-parts.md).
- **A board of your own** does not save money here:
  [Make or buy a controller board](../../guides/make-or-buy-a-controller-board.md).
- **Many free pins:** a plain [ESP32-S3](espressif-esp32-s3.md) board.

## Sources

1. [Waveshare shop: ESP32-S3-Touch-LCD-1.54 and its three other versions](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), accessed 2026-12-24
2. [Waveshare docs: chips, pins and dimension drawing](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54), accessed 2026-12-24
3. [Waveshare: schematic, dated 2025-08-08](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-1.54/ESP32-S3-LCD-1.54-Schematic.pdf), accessed 2026-12-24
4. [xiaozhi-esp32: the board's folder](https://github.com/78/xiaozhi-esp32/tree/main/main/boards/waveshare/esp32-s3-touch-lcd-1.54), accessed 2026-12-24
5. [Waveshare: example code](https://github.com/waveshareteam/ESP32-S3-Touch-LCD-1.54), accessed 2026-12-24
6. [Waveshare docs: instructions for use](https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54/Instructions-For-Use), accessed 2026-12-24
7. [xiaozhi-esp32 issue 2003: restarts with "invalid scl frequency"](https://github.com/78/xiaozhi-esp32/issues/2003), accessed 2026-12-24
8. [xiaozhi-esp32 issue 2251: it interrupts itself, with the proposed change 2487](https://github.com/78/xiaozhi-esp32/issues/2251), accessed 2026-12-24
9. [xiaozhi-esp32 issue 1997: incomplete sentences and restarts](https://github.com/78/xiaozhi-esp32/issues/1997), accessed 2026-12-24
10. [Waveshare shop: ESP32-C5-Touch-LCD-1.54](https://www.waveshare.com/esp32-c5-touch-lcd-1.54.htm), accessed 2026-12-24
