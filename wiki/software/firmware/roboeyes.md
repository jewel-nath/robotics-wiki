---
type: tool
name: RoboEyes
summary: A small Arduino library that gives a robot two moving eyes on an OLED screen - blinking, looking about, happy, tired or angry - in about ten lines of code; GPL-3.0, so a product that contains it must give its source to the buyers.
tags: [faces-screens, arduino, esp32, beginner-friendly]
keywords: [roboeyes, fluxgarage, robot-eyes, robot-face, animated-eyes, oled, ssd1306, sh1106, ssd1327, adafruit-gfx, desktop-pet, blink, mood, gpl]
kind: library
area: firmware
support:
license: GPL-3.0
links: {repo: "https://github.com/FluxGarage/RoboEyes", docs: "https://github.com/FluxGarage/RoboEyes#functions", site: "https://www.fluxgarage.com"}
version: {tested: , latest: "1.1.2", as_of: 2026-12-25}
platforms: [windows, linux, macos]
agent_access: cli
registry:
evidence: researched
last_verified: 2026-12-25
---

# RoboEyes

Draws two eyes on a small OLED and moves them softly from one look to the next, by Dennis Hoelscher of FluxGarage. The quickest way to a robot that seems to look at you.

## When to use it

- **A first face** on a single-colour or grey OLED with an [Arduino](arduino.md) or an ESP32. It works with every screen that has a driver built on Adafruit GFX [1].
- **Text, menus, touch or a colour screen:** [LVGL](lvgl.md).
- **A product whose source you keep to yourself:** not this one. See Traps.

## Setup

In the Arduino IDE: Library Manager, "FluxGarage RoboEyes", and the library of your screen, such as Adafruit SSD1306 [1]. Not run here:

```cpp
#include <Adafruit_SSD1306.h>
Adafruit_SSD1306 display(128, 64, &Wire, -1);
#include <FluxGarage_RoboEyes.h>              // after every other library
RoboEyes<Adafruit_SSD1306> eyes(display);

void setup() {
  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);  // 0x3C or 0x3D: the address of your screen
  eyes.begin(128, 64, 50);                    // width, height, most pictures a second
  eyes.setAutoblinker(ON, 3, 2);              // every 3 seconds, and up to 2 more
  eyes.setIdleMode(ON, 2, 2);                 // look about
}

void loop() { eyes.update(); }                // no delay() anywhere, or the eyes stand still
```

Moods are `HAPPY`, `TIRED`, `ANGRY` and `DEFAULT`; `anim_laugh()` and `anim_confused()` play once; `setPosition(NE)` looks up to the right, and `setCyclops(ON)` leaves one eye [1].

## Traps

- **GPL-3.0.** Give or sell a robot with it, and its whole program goes under the same licence, with the source for whoever has the robot. [Licences](../../guides/choose-a-licence-for-an-open-robot.md).
- **Its short names clash with other libraries.** The header defines `N`, `E`, `S`, `W`, `ON`, `OFF` and `DEFAULT` for the whole file [2], and `DEFAULT` already exists elsewhere ([issue 21](https://github.com/FluxGarage/RoboEyes/issues/21)). Include it last, and in one `.cpp` file only: it also creates two variables, so
  a second file that includes it does not link.
- **It holds up the loop.** Each picture sends the whole screen. For 128 x 64 points over I2C at 400 kHz that is 1,024 bytes or about 25 ms (computed), and at 100 kHz four times as long. A loop that also steers motors stumbles: use SPI, fewer pictures, or the other core of an ESP32.
- **The motors take the screen with them.** Both on one weak supply, and the face goes black at each start: [find a fault](../../guides/find-a-fault.md#power-and-start).
- **A large new version is on its way.** Changes from others are paused since November 2026 [1]. Name version 1.1.2 in your project, or a later update may break it.
- **On a round screen** the eyes are cut off at the edge when they look into a corner, as somebody saw with its fork for colour screens ([issue 20](https://github.com/FluxGarage/RoboEyes/issues/20)).

## Alternatives

- [esp32-eyes](https://github.com/playfultechnology/esp32-eyes): 18 moods in the style of Cozmo, GPL-3.0 too. More faces: [the projects for a desk pet](../../applications/desktop-pets.md#open-student-and-maker-projects).
- [LVGL](lvgl.md), MIT: draw the two eyes yourself as round rectangles, for a product.

## Sources

1. [RoboEyes: README, functions and notice on the new version](https://github.com/FluxGarage/RoboEyes), accessed 2026-12-25
2. [RoboEyes: the header, version 1.1.2](https://github.com/FluxGarage/RoboEyes/blob/main/src/FluxGarage_RoboEyes.h), accessed 2026-12-25
