---
type: part
name: Microphones, loudspeakers and amplifiers
summary: "What a robot needs to hear and speak: single I2S microphones, a USB one for tests, arrays of two and four that know where a voice comes from, small loudspeakers and an I2S amplifier. How to stop the robot from hearing itself, and which parts bear only 3.3 V."
tags: [voice, esp32, raspberry-pi, edge-ai]
keywords: [microphone, microphone-array, mems, i2s, sph0645, ics-43434, respeaker, xvf3800, xmos, far-field, direction-of-arrival, beamforming, echo-cancellation, aec, wake-word, speaker, loudspeaker, amplifier, max98357a, class-d, usb-audio]
kind: [speaker, microphone]
alternatives: [waveshare-esp32-s3-touch-lcd-1-54, screen]
evidence: researched
last_verified: 2026-12-25
---

# Microphones, loudspeakers and amplifiers

Hearing is harder than speaking. The motors are loud, the person is far away, and the robot's own voice is the loudest of all.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Speaker**

| Model | Maker | Logic (V) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| I2S amplifier, MAX98357A (3006) | Adafruit | 3.3-5 | 3.2 | 2.7-5.5 | — | 19.4 × 17.8 × 3 | I2S, screw terminal | [$5.95](https://www.adafruit.com/product/3006), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3006) | 3.2 W into 4 Ω at 5 V with 10 % distortion, 1.8 W into 8 Ω. No loudspeaker under 4 Ω, and neither of its wires to ground |
| Enclosed speaker, 3 W, 4 Ω (3351) | Adafruit | — | 3 | — | 26.4 | 70 × 30 × 17 | JST PH | [$3.95](https://www.adafruit.com/product/3351), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3351) | Out of stock on 2026-12-25. Needs an amplifier |
| Mini USB stereo speaker (3369) | Adafruit | — | 4 | 5 | 73.6 | 84 × 43 × 32 | USB | [$12.50](https://www.adafruit.com/product/3369), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3369) | Two loudspeakers of 2 W. The amplifier is inside |

**Microphone**

| Model | Maker | Logic (V) | Supply (V) | Channels | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| I2S microphone, SPH0645LM4H (3421) | Adafruit | 1.6-3.6 | 1.6-3.6 | 1 | 0.4 | 16.7 × 12.7 × 1.8 | I2S | [$6.95](https://www.adafruit.com/product/3421), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3421) | Never 5 V. It hears through the hole in its underside. Two can share the wires as left and right |
| Mini USB microphone (3367) | Adafruit | — | — | — | 2.2 | 22.2 × 18.3 × 7 | USB | [$5.95](https://www.adafruit.com/product/3367), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3367) | Nothing in it removes noise or the robot's own voice |
| ReSpeaker 2-Mics Pi HAT | Seeed Studio | — | — | 2 | — | — | I2S, I2C | [$11.61](https://www.seeedstudio.com/ReSpeaker-2-Mics-Pi-HAT.html), 2026-12-25 | [2026-12-25](https://www.seeedstudio.com/ReSpeaker-2-Mics-Pi-HAT.html) | Reduced from $12.90. The new version has the chip TLV320AIC3104 and works on a Pi 5; older ones have the WM8960. The Pi's own processor must remove the noise |
| ReSpeaker XVF3800 | Seeed Studio | — | 5 | 4 | — | 108 × 108 × 18 | USB c, I2S, I2C | [$54.90](https://www.seeedstudio.com/ReSpeaker-XVF3800-USB-Mic-Array-p-6488.html), 2026-12-25 | [2026-12-25](https://wiki.seeedstudio.com/respeaker_xvf3800_introduction/) | Up to 5 m, says the maker. USB or I2S, chosen by its firmware. Play the robot's voice through its own loudspeaker plug, or it cannot remove it |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| First test on any computer | the mini USB microphone and the USB speaker | two plugs |
| A desk pet on an ESP32, person near by | SPH0645LM4H, and the MAX98357A with a 3 W speaker | all digital, few parts |
| The same without wiring | a [board with a screen](../microcontrollers/waveshare-esp32-s3-touch-lcd-1-54.md) | microphones, loudspeaker and echo reference are on it |
| A Raspberry Pi that answers near by | ReSpeaker 2-Mics Pi HAT | cheap; the new version works on a Pi 5 [1] |
| **A robot that people call from across a room** | **ReSpeaker XVF3800** | its own chip removes echo and noise and tells the direction [2]. [Reachy Mini](../../robots/reachy-mini.md) has four microphones on the same XVF3800 |

The software for it: [Choose a voice firmware](../../guides/choose-voice-firmware.md).

## Using it

- **Let the robot hear what it says.** To remove its own voice (echo cancellation), the chip needs a copy of the sound that goes out. On the
  XVF3800 the loudspeaker therefore belongs on that board's plug, not on the computer's.
- **I2S has three wires:** bit clock, word clock and data. Microphone and amplifier can share the clocks and need a data pin each.
- **Two microphones on the same wires:** set one to left and one to right with its `SEL` pin [3].
- **The amplifier drives the loudspeaker only.** Neither of its two outputs may touch ground, and nothing under 4 Ω may hang on it [4].
- **Give the amplifier its own supply.** Adafruit asks for at least 800 mA at 5 V [4].
- **A loudspeaker needs a box.** Without one, the sound from its back cancels the low tones from its front.
- **Put the microphones** at the top, far from motors, fans and the loudspeaker, on soft rubber.

## Traps

- **5 V kills the SPH0645.** It bears 1.6 to 3.6 V [3].
- **The sound goes in from below.** On this kind of board the hole is in the underside [3]. Glued flat onto the shell, it is deaf.
- **The ICS-43434 is no longer made,** and the SPH0645 takes its place [5]. Many guides still name the old one.
- **Old ReSpeaker HATs** have the chip WM8960, new ones the TLV320AIC3104 [1]. They need different drivers.
- **The XVF3800 has two firmwares,** USB and I2S [2]. With the wrong one the board seems dead.
- **"3 W" at 10 % distortion** [6] sounds bad. Plan with half of it.
- **A microphone in a home is a promise.** Say in the manual when it listens and where the sound goes, and give it a switch or a light.

## Alternatives

- [Screens and lights](screen.md): to answer without a sound.

## Sources

1. [Seeed Studio: ReSpeaker 2-Mics Pi HAT](https://www.seeedstudio.com/ReSpeaker-2-Mics-Pi-HAT.html), accessed 2026-12-25
2. [Seeed Studio wiki: ReSpeaker XVF3800](https://wiki.seeedstudio.com/respeaker_xvf3800_introduction/), accessed 2026-12-25
3. [Adafruit: I2S microphone SPH0645LM4H](https://www.adafruit.com/product/3421), accessed 2026-12-25
4. [Adafruit: pins of the MAX98357A board](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/pinouts), accessed 2026-12-25
5. [Adafruit: I2S microphone ICS-43434](https://www.adafruit.com/product/6049), accessed 2026-12-25
6. [Adafruit: MAX98357A amplifier](https://www.adafruit.com/product/3006), accessed 2026-12-25
