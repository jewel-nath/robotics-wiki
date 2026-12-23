---
type: part
name: Waveshare ESP32-S3-Touch-LCD-1.54
summary: A finished 46 mm cube with an ESP32-S3, a 1.54-inch touch screen, two microphones with an echo reference, a speaker, a motion sensor, three buttons and an optional 1000 mAh cell, for faces, remote controls and voice gadgets; with its pins, its power switch and the faults others met.
tags: [voice, esp32, faces-screens, power-design]
keywords: [esp32-s3, waveshare, touch-screen, st7789, cst816, es7210, es8311, qmi8658, echo-cancellation, xiaozhi, desktop-pet, remote-control, lipo, 33869, 33868, 33867, 33866]
kind: board-with-screen
maker: waveshare
model: ESP32-S3-Touch-LCD-1.54
specs: {cpu: "2x Xtensa LX7", clock_mhz: 240, flash_kb: 16384, psram_kb: 8192, logic_v: 3.3, supply_v: "5 via USB-C, or one 3.7 V lithium cell", screen: "1.54 in IPS, 240 x 240, capacitive touch", wireless: "Wi-Fi 802.11b/g/n 2.4 GHz, Bluetooth 5 LE", size_mm: "46 x 46 x 22.5", mass_g: 49}
interfaces: [usb, i2c, uart, spi, wifi, bluetooth]
cost: {usd: 18.99, qty: 1, as_of: 2026-12-24, source: "https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869"}
where_to_buy:
  - {seller: Waveshare, url: "https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869", as_of: 2026-12-24}
datasheet: "https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-1.54/ESP32-S3-LCD-1.54-Schematic.pdf"
alternatives: [espressif-esp32-s3]
evidence: researched
last_verified: 2026-12-24
---

# Waveshare ESP32-S3-Touch-LCD-1.54

A small cased computer with a touch face, ears, a voice and a motion sensor [1][2]. It suits a robot's face, a pocket
remote control or a talking gadget. It does not suit a robot's motor control: hardly any pin is free.

## Specs

| Spec | Value | Source |
|---|---|---|
| Price | $18.99, $17.97 from four pieces, with touch and battery (SKU 33869). Touch without battery $16.99 (33868), no touch with battery $15.99 (33867), neither $14.99 (33866). "EN" in the name means no battery | [1][2] |
| Size | 46 × 46 × 22.5 mm; visible screen 28.1 mm square; three buttons on top, USB-C below, card slot at the side, four screws at the back. 49 g by the shop, not said whether with the cell | [1][2] |
| Chip | bare ESP32-S3R8 with 8 MB PSRAM and 16 MB flash, chip antenna on the board | [2][3] |
| Screen | 1.54-inch IPS, 240 × 240, ST7789 on SPI; touch CST816 on I2C | [2] |
| Sound | ES7210 for two microphones and the echo reference, ES8311 and an NS4150B amplifier for the speaker | [2][3] |
| Motion | QMI8658, accelerometer and gyroscope | [2] |
| Battery | 1000 mAh cell inside the case, 2-pin MX1.25 plug, ETA6098 charger, level read through a divider of three | [1][3] |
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

- **ESP32-C5-Touch-LCD-1.54:** nearly the same cube with 5 GHz Wi-Fi 6 and 32 MB flash, from $19.99 [10]. The C5 has no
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
