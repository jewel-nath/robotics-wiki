---
name: pcb-esp32-board
description: >-
  Put an ESP32-S3 module (WROOM-1, MINI-1) on a circuit board of your own: which pins are free, power from USB or a
  lithium cell, reset, boot and strapping pins, USB-C, the antenna at the board's edge, layers, analog inputs, motor
  outputs that stay off at power-up, and the checks before ordering. Use when drawing, placing or reviewing such a board,
  or when one does not start, resets when Wi-Fi starts, cannot be flashed over USB, or has poor range.
license: Apache-2.0
metadata:
  sources: []
  evidence: researched
  last_verified: 2026-12-24
---

# An ESP32-S3 on your own board

Espressif's rules for a board that carries an ESP32-S3 module, in the order you need them. They come from its
[Hardware Design Guidelines](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/index.html)
v1.9 (2026-11-27) and the
[WROOM-1 datasheet](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) v1.8 (2026-03-02),
both read on 2026-12-24. Lines marked *our advice* are not Espressif's. No board was built for this page.

## When to use

- Before the schematic: the pins and the power. Before the layout: the antenna, USB and layers.
- When a finished board misbehaves: go to [Traps](#traps).
- Not sure that you need your own board? Read
  [Make or buy a controller board](../../wiki/guides/make-or-buy-a-controller-board.md) first.

## Quick start: the pins

For the WROOM-1 with octal PSRAM, such as the N16R8. **25 pins are free without a second thought:** 1, 2, 4 to 18, 21,
38 to 42, 47, 48.

| GPIO | What to do with it |
|---|---|
| 1 to 10 | **analog inputs go here** (ADC1). The second converter, on 11 to 20, does not work while Wi-Fi runs |
| 0 | the BOOT button to ground, with a pull-up. No large capacitor, or the chip may start in download mode |
| 3, 45, 46 | read by the chip when it starts: leave them open. They are normal pins afterwards |
| 19, 20 | USB D− and D+ |
| 35, 36, 37 | taken by the PSRAM in R8 and R16V modules |
| 43, 44 | the first serial port: bring it to two test pads |
| 47, 48 | 3.3 V, but **1.8 V on the N16R16V** |

Write the pins in a file and let [a script](../pcb-kicad-checks/SKILL.md) check them before you draw:

```bash
python skills/pcb-kicad-checks/scripts/check-esp32s3-pin-map.py pin-map.json
```

## Workflow

1. **Take a module, not the bare chip.** The chip alone needs a 50 Ω antenna line, a matching network tuned with a
   network analyzer and a crystal within 10 ppm. The module has all of it, for about the price of the chip and its flash
   alone ([prices](../../wiki/guides/make-or-buy-a-controller-board.md#module-or-bare-chip)).
   [Espressif's KiCad library](https://github.com/espressif/kicad-libraries) 4.0.0 (KiCad 10) has the footprints.
2. **Power: 3.3 V that can give at least 500 mA to the module alone.** It takes up to 355 mA when Wi-Fi sends. Add the
   screen, the lights and the sensors on top. Put a protection diode and at least 10 µF where power enters, and 22 µF
   with 0.1 µF at the module. *Our advice:* servos and motors get a supply of their own.
3. **Power from one lithium cell (3.0 to 4.2 V).** A linear regulator needs some volts to spare: an
   [AP2112](https://www.diodes.com/assets/Datasheets/AP2112.pdf) typically loses 0.25 V at 600 mA, so under about 3.55 V
   its output sinks with the battery. The module needs 3.0 V. A buck-boost converter such as the
   [TPS63802](https://www.ti.com/product/TPS63802) (1.3 to 5.5 V in, 2 A) holds 3.3 V until the cell is empty.
   **With motors on the same cell it is a must:** [the sums](../../wiki/components/power/voltage-converter.md#33-v-from-one-cell-beside-motors).
4. **Reset (EN).** 10 kΩ to 3.3 V and 1 µF to ground, a short trace, never open. **With a battery, a slow or an unstable
   supply that is not enough:** add a voltage supervisor that trips near 3.0 V, such as a
   [TLV803S](https://www.ti.com/product/TLV803) of 2.93 V. Without it the chip may not start, or may fail to erase its
   flash.
5. **USB-C.** 22 or 33 Ω in series on D− and D+ close to the module, and room for a small capacitor to ground. Route the
   two lines side by side, equally long, at 90 Ω, over unbroken ground, with as few vias as possible. *Our advice:* 5.1
   kΩ from **each** CC pin to ground. One resistor for both
   [fails with some cables](https://hackaday.com/2019/07/16/exploring-the-raspberry-pi-4-usb-c-issue-in-depth/), as on
   the first Raspberry Pi 4.
6. **Keep a second way to flash.** USB flashing stops once the firmware switches USB off or uses its pins for something
   else. The BOOT button brings it back. Keep the serial test pads too (499 Ω in series on TX): Espressif's radio test
   firmware speaks only over them.
7. **Antenna.** Let it hang over the board's edge. If it cannot, put its feed point at the edge and cut the board away
   on both sides and below. Never in the middle of the board. Ground copper with many vias beside it; USB, serial and
   clock lines far from it. Inside the case, keep 15 mm free all round. *Our advice:* on a board that people hold, keep
   it away from the hands.
8. **Layers.** Four, with the second one unbroken ground. Two layers are possible with full ground under the module. The
   main 3.3 V trace is at least 25 mil (0.64 mm) wide, with two vias where it changes layer.
9. **Analog inputs.** 0.1 µF at each pin. **New in November 2026, and not in the datasheets: during the first 5 ms after
   EN rises, the voltage on an analog pin must be at most 1.4 V, or above 2.0 V.** Two common circuits break this rule
   (computed):

   | Circuit | Voltage at start | Way out |
   |---|---|---|
   | joystick or potentiometer at rest, on 3.3 V | 1.65 V | feed it from a pin or a switch that the firmware turns on |
   | battery through two equal resistors, 3.0 to 4.2 V | 1.5 to 2.1 V | less than a third, such as 220 kΩ over 100 kΩ: 0.94 to 1.31 V |

   Espressif's own answer is a circuit that powers such a part only after the chip has started, at every start. **No pin
   free for that?** *Our advice, computed and not tried:* put 10 kΩ in the 3.3 V line of a joystick with two 10 kΩ axes.
   Its whole travel then stays below 1.3 V, wherever the thumb is, and the converter's 0 to 1.6 V range reads that better
   than its 0 to 2.9 V range (an error of 10 mV instead of 50).

10. **Outputs that must stay off.** GPIO1 to 17 go low for about 60 µs at power-up, 18 goes low and then high, and 19
    and 20 go high. After that, pins float until the firmware sets them. *Our advice:* a pull-down on every motor
    transistor and driver enable, and nothing dangerous on 18 to 20.
11. **Fast screen on SPI:** room for a series resistor and a capacitor to ground on the clock, close to the module.
12. **Heat.** Modules with octal PSRAM are rated to 65 °C around them, others to 85 °C. Keep the charger and the audio
    amplifier away.
13. **Before the order:** know that JLCPCB's cheap Economic assembly takes no ESP32-S3 module, only the
    ESP32-C3-WROOM-02. Then [the freeze gate](../pcb-freeze-gate/SKILL.md), and
    [Espressif's own review](https://www.espressif.com/en/contact-us/circuit-schematic-pcb-design-review). It is free
    for commercial projects and answers in 1 to 3 working days. It reads KiCad only up to version 8, so send a
    searchable PDF and the Gerbers. Your files leave your house: ask the owner of the design first.

## Traps

| You see | Likely cause | Do |
|---|---|---|
| starts from USB, not from the battery | supply rises too slowly for the resistor and capacitor on EN | a voltage supervisor on EN |
| starts only with the joystick or the sensor unplugged | the 1.4 to 2.0 V rule | power that part after the start |
| resets when Wi-Fi starts | the regulator cannot give the 355 mA peak | a stronger regulator, 22 µF at the module |
| always starts in download mode | a large capacitor on GPIO0, or something pulls it low | remove it |
| USB flashing stopped after an update | the firmware took over USB | hold BOOT, press RESET, flash again |
| charges with one cable, not with another | one resistor shared by both CC pins | 5.1 kΩ on each |
| crashes when PSRAM is used | something is wired to 35, 36 or 37 | free them |
| a motor twitches at power-up | its transistor's gate floats | a pull-down |
| a motor runs as soon as another board is plugged in | that board pulls the pin up: 4.7 kΩ against your 10 kΩ leaves 2.2 V at the gate | 1 kΩ to ground on that pin |
| board on battery takes power from USB's side, or its load switch heats up | a warm Schottky leaks into the gate of the P-MOSFET that shares the load: 60 µA through 100 kΩ (computed from a B5819W's curve at 75 °C) lift the gate and close it halfway | 10 kΩ from that gate to ground |
| good range on the desk, poor in the case | metal, battery or cable near the antenna | 15 mm free, then test again in the closed case |

An opened reel of modules takes up water (moisture level 3): solder them within 168 hours, or bake them first. An
assembly service does this for you.

## An ESP32-P4 is another board

It has no radio and no core supply of its own. From Espressif's
[P4 guidelines](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32p4/index.html) v2.1 (2026-12-04), read on 2026-12-28:

- **Four layers at least,** the second one ground without any signal trace. 3.3 V main trace 25 mil, core supply, VDD_LDO and VDD_DCDCC 20 mil, the other supplies 10 mil.
- **The core supply needs a converter beside the chip, and only five are allowed:** ETA3485, RY3420, BL8028, LP3219 and TLV62569DBVR. The SY8088 left the list on 2026-12-04. None that empties its output
  when it is off, and no sister type of a listed one: the chip may not wake from deep sleep.
- **Chips of revision 3.x** need two resistors of 499 kΩ and 22 pF at that converter, and pin 54 on the core supply. A program built for v1.x
  [does not run on v3.x](https://documentation.espressif.com/esp32-p4-chip-revision-v3.x_user_guide_en.pdf), which want ESP-IDF 5.5.3 or later.
- **The crystal** at least 4.5 mm from the chip, without vias in its lines.
- **Bare chip or module?** The bare chip with its parts and an ESP32-C5-MINI-1 beside it take about 600 mm², a finished module with a C6 625 mm² (computed from their sizes). You save about a gram. Take the module.

## Checks

- Every pin compared with table 3-1 of the module's datasheet, not with memory or another board's schematic.
- The pin map script gives no error, and each warning has a reason written down.
- The sum of all currents on 3.3 V, with Wi-Fi sending, is below the regulator's limit when it is hot.
- The battery's lowest voltage still gives 3.0 V at the module.
- On the first board, measure before you trust: 3.3 V while Wi-Fi sends, each analog pin in the first 5 ms, and the
  range in the closed case.

## Related

- [Make or buy a controller board](../../wiki/guides/make-or-buy-a-controller-board.md): what ordering costs, and why
  most ESP32 modules rule out the cheapest assembly.
- [pcb-freeze-gate](../pcb-freeze-gate/SKILL.md), [pcb-kicad-checks](../pcb-kicad-checks/SKILL.md),
  [pcb-datasheets](../pcb-datasheets/SKILL.md), [pcb-kicad-mcp](../pcb-kicad-mcp/SKILL.md); firmware:
  [fw-mcu](../fw-mcu/SKILL.md)
- [ESP32-S3](../../wiki/components/microcontrollers/espressif-esp32-s3.md) and
  [a ready board to compare with](../../wiki/components/microcontrollers/waveshare-esp32-s3-touch-lcd-1-54.md)
- Other chips of the family have their own guidelines, and the numbers differ: pick the chip at the top of Espressif's
  page.
