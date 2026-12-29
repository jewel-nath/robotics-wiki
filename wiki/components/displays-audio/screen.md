---
type: part
name: Screens and lights
summary: "Screens for a robot's face, eyes or panel, from a 1.28-inch round one for an ESP32 to 7-inch touch panels for a Raspberry Pi or a mini PC, e-paper and OLED included, and LED strips and rings: which plug fits which board, what is safe on 3.3 V, and what kills a strip."
tags: [faces-screens, esp32, raspberry-pi, beginner-friendly]
keywords: [screen, display, lcd, tft, ips, oled, e-paper, e-ink, round-display, touch-screen, gc9a01, st7789, ssd1306, spi, i2c, dsi, hdmi, robot-face, eyes, led, led-strip, led-ring, neopixel, ws2812b, sk6812, dotstar, apa102, level-shifter]
kind: [screen, led]
alternatives: [waveshare-esp32-s3-touch-lcd-1-54, microphone-speaker]
evidence: researched
last_verified: 2026-12-25
---

# Screens and lights

A face says more than a log file. A small screen shows eyes, a big one buttons and a map, and a ring of lights tells people across the room what the
robot is about to do.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Screen**

| Model | Maker | Screen (in) | Pixels | Logic (V) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.28inch LCD Module | Waveshare | 1.28 | 240 × 240 | — | — | 3.3-5 | 15 | 40.4 × 37.5 | SPI | [$14.99](https://www.waveshare.com/1.28inch-lcd-module.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/1.28inch_LCD_Module) | Chip GC9A01, IPS, no touch |
| Round Display for XIAO (104030087) | Seeed Studio | 1.28 | 240 × 240 | 3.3 | — | 5 | — | 43 × 43 | SPI, I2C | [$16.20](https://www.seeedstudio.com/Seeed-Studio-Round-Display-for-XIAO-p-5638.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/get_start_round_display/) | With a clock, a card slot and a plug and charger for one lithium cell. The SAMD21, RP2040 and RA4M1 may have too little memory for it, says the maker. Charges with about 485 mA: take a cell of 500 mAh or more |
| 1.3" 128x64 OLED (938) | Adafruit | 1.3 | 128 × 64 | 3-5 | — | 3-5 | 6 | 35.6 × 33 × 6.2 | I2C, SPI | [$19.95](https://www.adafruit.com/product/938), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/938) | Chip SSD1306, address 0x3C or 0x3D. About 40 mA. Dims after 1,000 hours of light, so turn it off when nobody looks |
| 1.54" 240x240 TFT (3787) | Adafruit | 1.54 | 240 × 240 | 3.3-5 | — | 3.3-5 | 9.8 | 43.7 × 41.8 × 5.5 | SPI | [$17.50](https://www.adafruit.com/product/3787), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3787) | Chip ST7789, IPS, no touch, with a slot for a microSD card. Put a cover over it, or its backlight can peel off |
| 2.13inch e-Paper HAT | Waveshare | 2.13 | 250 × 122 | 3.3-5 | — | 3.3-5 | — | 65 × 30.2 | SPI | [$14.99](https://www.waveshare.com/2.13inch-e-paper-hat.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/2.13inch-e-paper-hat.htm) | Black and white. 2 s for a whole new picture, 0.3 s for a part of it, so no face that moves. Has no light of its own |
| 4inch 720x720 LCD | Waveshare | 4 | 720 × 720 | — | 1.8 | 4.75-5.25 | — | 126 × 126 × 17 | HDMI, USB C | [$89.99](https://www.waveshare.com/4inch-720x720-lcd.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/4inch_720x720_LCD) | Needs an HDMI and a USB cable. Its frame is 126 mm wide for a picture of 102 mm. Up to ten fingers on a PC and on Raspberry Pi OS, one on a Jetson Nano |
| Touch Display 2, 7-inch | Raspberry Pi | 7 | 720 × 1280 | — | 2.4 | — | — | 120.2 × 189.3 | DSI | [$60](https://www.raspberrypi.com/products/touch-display-2/), 2026-12-25 | [2026-12-25](https://pip.raspberrypi.com/documents/RP-010429-MM-touch-display-2-7-inch-product-brief.pdf) | Upright by nature. Not for the Pi Zero line. Five fingers. A 5-inch one for $40 and a 10-inch one for $80 exist |
| 7inch HDMI LCD (H) | Waveshare | 7 | 1024 × 600 | — | — | 4-5.5 | — | — | HDMI, VGA, USB | [$47.99](https://www.waveshare.com/7inch-hdmi-lcd-h.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/7inch-hdmi-lcd-h.htm) | Up to five fingers, one on a Jetson Nano. Has a plug for a loudspeaker |
| OLED 0.96 inch, 128x64, I2C, blue (DSP-8) | ProtoSupplies | 0.96 | 128 × 64 | 3.3-5 | — | 3.3-5 | — | 28 × 28 | I2C | [$3.49](https://protosupplies.com/product/oled-0-96-128x64-i2c-blue-display/), 2026-12-25 | [2026-12-25](https://protosupplies.com/product/oled-0-96-128x64-i2c-blue-display/) | Chip SSD1306, address 0x3C, about 10 mA. Feed it with the voltage of your microcontroller |

**LED**

| Model | Maker | Logic (V) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| NeoPixel Ring, 16 LEDs (1463) | Adafruit | — | — | — | 3 | Ø44.5 × 6.7 | one wire led | [$9.95](https://www.adafruit.com/product/1463), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/1463) | WS2812B or alike. The timing is strict, so a microcontroller must drive it, not Linux. About 18 mA for each colour of an LED |
| NeoPixel strip, 30 LEDs, 1 m (4801) | Adafruit | 3-5 | 4.8 | 3-5 | — | 1000 × 14 × 6 | one wire led | [$12.50](https://www.adafruit.com/product/4801), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/4801) | Out of stock on 2026-12-25. More than 6 V destroys it, and so may a wrong polarity. 4.8 W is all LEDs on white |
| DotStar strip, 144 LEDs, 1 m (2241) | Adafruit | — | — | 5 | — | 1000 × 14 × 4 | SPI | [$49.95](https://www.adafruit.com/product/2241), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/2241) | Up to 60 mA for each LED, so 8.6 A for all on white (computed). More than 6 V destroys it |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| 1.28inch LCD Module | [STEP](https://files.waveshare.com/upload/4/49/1.28inch_LCD_Module_3D_Drawing.zip) | — | — | — | — |
| 1.3" 128x64 OLED (938) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/938%20Mono%20128x64%20OLED%20Stemma/938%20Mono%20128x64%20OLED%20Stemma.step) | 35.56 × 33.02 × 1.57 | 4 × Ø2.5, 30.48 × 27.94 apart, the first at (2.54, 2.54) | 2.96 above, 2 below | — |
| 1.54" 240x240 TFT (3787) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/3787%201.5in%20TFT%20Display/3787%201.54in%20TFT%20Display.step), licence MIT | 43.82 × 41.91 × 1.57 | 4 × Ø2.5, 38.74 × 36.83 apart, the first at (2.54, 2.54) | 1.9 above, 1.88 below | — |
| 4inch 720x720 LCD | [STEP](https://files.waveshare.com/wiki/4inch-720x720-LCD/4inch_720x720_LCD_3D.zip) | — | — | — | — |
| Touch Display 2, 7-inch | [STEP](https://pip-assets.raspberrypi.com/categories/1083-raspberry-pi-touch-display-2/documents/RP-009154-DD-3-raspberry-pi-touch-display-2-step-7inch.zip), licence MIT | — | — | — | — |
| 7inch HDMI LCD (H) | [STEP](https://files.waveshare.com/upload/9/9b/7inch_HDMI_LCD_%28H%29_drawing.zip), in it `f16-2.stp` | — | — | — | — |
| NeoPixel Ring, 16 LEDs (1463) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/1463%2016x%20NeoPixel%20Ring/1463%2016x%20NeoPixel%20Ring.step) | 44.45 × 44.44 × 1.6 | none for screws | 1.7 above, 0.01 below | A ring, open in the middle, 31.75 mm across |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

**The plug decides first.** SPI and I2C are for microcontrollers, DSI for a Raspberry Pi, HDMI for every computer.

| Job | Take | Why |
|---|---|---|
| Two round eyes, or a small round face, on an ESP32 | two 1.28inch LCD Modules | 240 x 240 colour pixels on SPI |
| The same with touch, clock and battery plug | Round Display for [XIAO](../microcontrollers/seeed-xiao.md) | the board plugs into its back, so there is nothing to wire |
| The first face, for an Arduino too | the 1.3" OLED | two signal wires, and 1 KB of memory is enough [1]. [Sesame](../../robots/sesame.md) has an OLED face |
| A small square face in colour | the 1.54" TFT | safe on 3.3 V and on 5 V [2] |
| Face, touch, microphones and battery on one board | a [board with a screen](../microcontrollers/waveshare-esp32-s3-touch-lcd-1-54.md) | less to wire: [Choose a desk pet board](../../guides/choose-a-desk-pet-board-and-parts.md) |
| A round head for a robot with a computer | 4inch 720x720 LCD | HDMI, with touch |
| A panel on a Raspberry Pi | Touch Display 2 | one ribbon and one power cable [3] |
| A panel on a Jetson or a mini PC | 7inch HDMI LCD (H) | HDMI and USB |
| A name or a QR code that stays | 2.13inch e-Paper HAT | keeps its picture without power [4] |
| A finished panel with touch and its own processor, joined by Wi-Fi | [Seeed's Indicator or reTerminal D1001](../microcontrollers/seeed-watcher-reterminal.md) | nothing to wire, but you write its program |
| Show the state from afar | a NeoPixel ring or strip | one signal wire |
| Lights straight from a Raspberry Pi | a DotStar strip | it has a clock wire, so the timing is free [5] |

## Using it

- **Frames a second over SPI:** pixels x 16 bits x frames. A face of 240 x 240 at 25 pictures a second needs 23 Mbit/s (computed). Send only the part that
  changed. [LVGL](../../software/firmware/lvgl.md) does that for you.
- **Two screens on one SPI bus** share all wires but one: each has its own `CS`.
- **Raspberry Pi and HDMI:** touch comes back over USB, so there are two cables.
- **Three colours are enough** for a state: moving, waiting, fault. Add a shape or a blink, because some people cannot tell red from green.
- **Dim them.** A ring at full white blinds a camera beside it.

## Traps

- **More than 6 V destroys an LED strip** [5][6], and the 1 m strip has no protection against a wrong polarity [6]. Never feed one straight from a
  battery of two cells or more.
- **Count the current.** 30 LEDs on full white take about 1 A [6], 144 about 8.6 A (computed from 60 mA each [5]). That is not for the 5 V
  pin of a board. Use a [converter](../power/voltage-converter.md).
- **3.3 V signals into a 5 V strip** work or flicker. Adafruit asks for a level shifter, a resistor of 300 to 500 Ω in the signal wire and a
  capacitor of 500 to 1,000 µF at the strip [7].
- **NeoPixels need exact timing,** which Linux cannot promise. Let a microcontroller do it.
- **OLEDs wear out.** After 1,000 hours a lit pixel gets dimmer [1], and a face that never changes burns in. Blink, look about, and sleep.
- **E-paper is slow.** 2 s for a whole picture, and it flashes while it changes [4].
- **The 4-inch round screen is 126 mm wide,** for a picture of 102 mm [8]. Draw the head for the frame.
- **A weak USB socket makes a panel blink.** Waveshare then asks for its own 5 V, 1 A supply [8].

## Alternatives

- [Microphones and loudspeakers](microphone-speaker.md): a voice needs no view.
- A tablet or a phone as the face, joined by Wi-Fi: a bright screen, touch, battery and loudspeaker in one, and nothing to solder.

## Sources

1. [Adafruit: 1.3" OLED](https://www.adafruit.com/product/938), accessed 2026-12-25
2. [Adafruit: 1.54" TFT](https://www.adafruit.com/product/3787), accessed 2026-12-25
3. [Raspberry Pi: Touch Display 2](https://www.raspberrypi.com/products/touch-display-2/), accessed 2026-12-25
4. [Waveshare: 2.13inch e-Paper HAT](https://www.waveshare.com/2.13inch-e-paper-hat.htm), accessed 2026-12-25
5. [Adafruit: DotStar strip](https://www.adafruit.com/product/2241), accessed 2026-12-25
6. [Adafruit: NeoPixel strip, 30 LEDs](https://www.adafruit.com/product/4801), accessed 2026-12-25
7. [Adafruit: NeoPixel best practices](https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices), accessed 2026-12-25
8. [Waveshare wiki: 4inch 720x720 LCD](https://www.waveshare.com/wiki/4inch_720x720_LCD), accessed 2026-12-25
