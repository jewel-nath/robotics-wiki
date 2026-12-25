# Displays and audio

What people see, hear and press on a robot. A microcontroller with its screen, microphones and loudspeaker on one board stands under
[Board with a screen](../microcontrollers/README.md#board-with-a-screen). The button that must stop the robot is an
[emergency stop](../power/emergency-stop.md), not one of these.

<!-- index:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day. "Used in" counts a page's whole family and stands at its first model. A model without a link has no page of its own.

## Screen

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [1.28inch LCD Module](screen.md) | Waveshare | A small round colour screen, for one eye or a round face | screen 1.28 in, pixels 240 × 240, supply 3.3-5 V, mass 15 g, size 40.4 × 37.5 mm | SPI | [$14.99](https://www.waveshare.com/1.28inch-lcd-module.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/1.28inch_LCD_Module) | Chip GC9A01, IPS, no touch | — |
| [1.3" 128x64 OLED (938)](screen.md) | Adafruit | White lines on black that a small microcontroller can draw, for simple eyes, text and the battery level | screen 1.3 in, pixels 128 × 64, logic 3-5 V, supply 3-5 V, mass 6 g | I2C, SPI | [$19.95](https://www.adafruit.com/product/938), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/938) | Chip SSD1306, address 0x3C or 0x3D. About 40 mA. Dims after 1,000 hours of light, so turn it off when nobody looks | — |
| [1.54" 240x240 TFT (3787)](screen.md) | Adafruit | A small square colour screen for a face with a mouth and eyes | screen 1.54 in, pixels 240 × 240, logic 3.3-5 V, supply 3.3-5 V, mass 9.8 g | SPI | [$17.50](https://www.adafruit.com/product/3787), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3787) | Chip ST7789, IPS, no touch, with a slot for a microSD card. Put a cover over it, or its backlight can peel off | — |
| [2.13inch e-Paper HAT](screen.md) | Waveshare | Shows a name, a state or a QR code without power, and well in the sun | screen 2.13 in, pixels 250 × 122, logic 3.3-5 V, supply 3.3-5 V, size 65 × 30.2 mm | SPI | [$14.99](https://www.waveshare.com/2.13inch-e-paper-hat.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/2.13inch-e-paper-hat.htm) | Black and white. 2 s for a whole new picture, 0.3 s for a part of it, so no face that moves. Has no light of its own | — |
| [4inch 720x720 LCD](screen.md) | Waveshare | A round touch screen for the head of a robot with a Raspberry Pi, a Jetson or a mini PC | screen 4 in, pixels 720 × 720, power 1.8 W, supply 4.75-5.25 V, size 126 × 126 × 17 mm | HDMI, USB C | [$89.99](https://www.waveshare.com/4inch-720x720-lcd.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/wiki/4inch_720x720_LCD) | Needs an HDMI and a USB cable. Its frame is 126 mm wide for a picture of 102 mm. Up to ten fingers on a PC and on Raspberry Pi OS, one on a Jetson Nano | — |
| [Touch Display 2, 7-inch](screen.md) | Raspberry Pi | A flat touch panel for a Raspberry Pi, with one ribbon cable and no HDMI | screen 7 in, pixels 720 × 1280, power 2.4 W, size 120.2 × 189.3 mm | DSI | [$60](https://www.raspberrypi.com/products/touch-display-2/), 2026-12-25 | [2026-12-25](https://pip.raspberrypi.com/documents/RP-010429-MM-touch-display-2-7-inch-product-brief.pdf) | Upright by nature. Not for the Pi Zero line. Five fingers. A 5-inch one for $40 and a 10-inch one for $80 exist | — |
| [7inch HDMI LCD (H)](screen.md) | Waveshare | A small monitor with touch for a robot with a mini PC or a Jetson | screen 7 in, pixels 1024 × 600, supply 4-5.5 V | HDMI, VGA, USB | [$47.99](https://www.waveshare.com/7inch-hdmi-lcd-h.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/7inch-hdmi-lcd-h.htm) | Up to five fingers, one on a Jetson Nano. Has a plug for a loudspeaker | — |
| [OLED 0.96 inch, 128x64, I2C, blue (DSP-8)](screen.md) | ProtoSupplies | The common small face of a desk robot, with four pins | screen 0.96 in, pixels 128 × 64, logic 3.3-5 V, supply 3.3-5 V, size 28 × 28 mm | I2C | [$3.49](https://protosupplies.com/product/oled-0-96-128x64-i2c-blue-display/), 2026-12-25 | [2026-12-25](https://protosupplies.com/product/oled-0-96-128x64-i2c-blue-display/) | Chip SSD1306, address 0x3C, about 10 mA. Feed it with the voltage of your microcontroller | — |

## LED

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [NeoPixel Ring, 16 LEDs (1463)](screen.md) | Adafruit | A ring of colour lights that shows what the robot is doing | mass 3 g, size Ø44.5 × 6.7 mm | one wire led | [$9.95](https://www.adafruit.com/product/1463), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/1463) | WS2812B or alike. The timing is strict, so a microcontroller must drive it, not Linux. About 18 mA for each colour of an LED | — |
| [NeoPixel strip, 30 LEDs, 1 m (4801)](screen.md) | Adafruit | A strip to stick on, for headlights, turn signals and a light under the base | logic 3-5 V, power 4.8 W, supply 3-5 V, size 1000 × 14 × 6 mm | one wire led | [$12.50](https://www.adafruit.com/product/4801), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/4801) | Out of stock on 2026-12-25. More than 6 V destroys it, and so may a wrong polarity. 4.8 W is all LEDs on white | — |
| [DotStar strip, 144 LEDs, 1 m (2241)](screen.md) | Adafruit | Lights that a Raspberry Pi can drive itself, because they have a clock wire | supply 5 V, size 1000 × 14 × 4 mm | SPI | [$49.95](https://www.adafruit.com/product/2241), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/2241) | Up to 60 mA for each LED, so 8.6 A for all on white (computed). More than 6 V destroys it | — |

## Speaker

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [I2S amplifier, MAX98357A (3006)](microphone-speaker.md) | Adafruit | Takes digital sound from an ESP32 or a Raspberry Pi and drives a small loudspeaker | logic 3.3-5 V, power 3.2 W, supply 2.7-5.5 V, size 19.4 × 17.8 × 3 mm | I2S, screw terminal | [$5.95](https://www.adafruit.com/product/3006), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3006) | 3.2 W into 4 Ω at 5 V with 10 % distortion, 1.8 W into 8 Ω. No loudspeaker under 4 Ω, and neither of its wires to ground | — |
| [Enclosed speaker, 3 W, 4 Ω (3351)](microphone-speaker.md) | Adafruit | A small loudspeaker with its box already around it | power 3 W, mass 26.4 g, size 70 × 30 × 17 mm | JST PH | [$3.95](https://www.adafruit.com/product/3351), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3351) | Out of stock on 2026-12-25. Needs an amplifier | — |
| [Mini USB stereo speaker (3369)](microphone-speaker.md) | Adafruit | Gives a Raspberry Pi 5, a Jetson or a mini PC a voice with one plug | power 4 W, supply 5 V, mass 73.6 g, size 84 × 43 × 32 mm | USB | [$12.50](https://www.adafruit.com/product/3369), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3369) | Two loudspeakers of 2 W. The amplifier is inside | — |

## Microphone

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [I2S microphone, SPH0645LM4H (3421)](microphone-speaker.md) | Adafruit | One digital microphone for an ESP32 or a Raspberry Pi, for a talk from near by | logic 1.6-3.6 V, supply 1.6-3.6 V, channels 1, mass 0.4 g, size 16.7 × 12.7 × 1.8 mm | I2S | [$6.95](https://www.adafruit.com/product/3421), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3421) | Never 5 V. It hears through the hole in its underside. Two can share the wires as left and right | — |
| [Mini USB microphone (3367)](microphone-speaker.md) | Adafruit | The cheapest way to let a computer hear, for first tests | mass 2.2 g, size 22.2 × 18.3 × 7 mm | USB | [$5.95](https://www.adafruit.com/product/3367), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3367) | Nothing in it removes noise or the robot's own voice | — |
| [ReSpeaker 2-Mics Pi HAT](microphone-speaker.md) | Seeed Studio | Two microphones, three lights and a button on a Raspberry Pi | channels 2 | I2S, I2C | [$11.61](https://www.seeedstudio.com/ReSpeaker-2-Mics-Pi-HAT.html), 2026-12-25 | [2026-12-25](https://www.seeedstudio.com/ReSpeaker-2-Mics-Pi-HAT.html) | Reduced from $12.90. The new version has the chip TLV320AIC3104 and works on a Pi 5; older ones have the WM8960. The Pi's own processor must remove the noise | — |
| [ReSpeaker XVF3800](microphone-speaker.md) | Seeed Studio | Four microphones that hear across a room, say from where, and leave out the robot's own voice | supply 5 V, channels 4, size 108 × 108 × 18 mm | USB C, I2S, I2C | [$54.90](https://www.seeedstudio.com/ReSpeaker-XVF3800-USB-Mic-Array-p-6488.html), 2026-12-25 | [2026-12-25](https://wiki.seeedstudio.com/respeaker_xvf3800_introduction/) | Up to 5 m, says the maker. USB or I2S, chosen by its firmware. Play the robot's voice through its own loudspeaker plug, or it cannot remove it | — |

## Button

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [16 mm lit pushbutton, red (1439)](button-gamepad.md) | Adafruit | A button in the robot's shell for start, pause or pairing, with a light in it | mass 4.6 g, size 18.1 × 18 × 29.4 mm | contact | [$1.50](https://www.adafruit.com/product/1439), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/1439) | Closed only while it is pressed. The LED needs a resistor of 220 to 1,000 Ω. It is no emergency stop | — |
| [Qwiic Button, red LED](button-gamepad.md) | SparkFun | A button on an I2C cable, which remembers a press until the program asks | — | I2C | [$5.50](https://www.sparkfun.com/sparkfun-qwiic-button-red-led.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/sparkfun-qwiic-button-red-led.html) | No soldering. The switch itself is 12 mm wide and rated for 50 mA | — |
| [Miniature rocker switch, 2 pieces (SWT-12)](button-gamepad.md) | ProtoSupplies | Switches a small battery robot on and off | rated current 1 A, size 15 × 10 × 18 mm | contact | [$0.69](https://protosupplies.com/product/miniature-rocker-switch-spst/), 2026-12-25 | [2026-12-25](https://protosupplies.com/product/miniature-rocker-switch-spst/) | 3 A stands on it, but the shop found that it sticks at higher current and advises 1 A. For an opening of 13.5 x 8.5 mm. The price is for two | — |

## Joystick

| Model | Maker | What it does | Main figures | Bus or plug | Price | Read | Note | Used in |
|---|---|---|---|---|---|---|---|---|
| [Analog thumb joystick (512)](button-gamepad.md) | Adafruit | Two axes and a click for a remote control that you build yourself | supply up to 5 V, mass 12 g | analog, contact | [$5.95](https://www.adafruit.com/product/512), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/512) | Its signals go up to the supply, so feed it with 3.3 V on a 3.3 V board | — |
| [F710](button-gamepad.md) | Logitech | A gamepad with its own USB receiver, so there is no pairing | — | USB, radio 2 4 ghz | [$29.99](https://www.logitechg.com/en-us/shop/p/f710-wireless-gamepad), 2026-12-25 | [2026-12-25](https://www.logitechg.com/en-us/shop/p/f710-wireless-gamepad) | Reduced from $39.99. The F310 is the same idea with a cable, at half the price. Knows two modes, XInput and DirectInput | — |
| [Xbox Wireless Controller](button-gamepad.md) | Microsoft | The gamepad that MicroBan, Open Duck Mini and XLeRobot name | — | bluetooth | [$49.06](https://www.xbox.com/en-US/accessories/controllers/xbox-wireless-controller), 2026-12-25 | [2026-12-25](https://www.xbox.com/en-US/accessories/controllers/xbox-wireless-controller) | Reduced from $64.99. Two AA batteries, up to 40 hours, says the maker. Microsoft names no Linux; the free driver xpadneo is for it | — |
<!-- index:end -->
