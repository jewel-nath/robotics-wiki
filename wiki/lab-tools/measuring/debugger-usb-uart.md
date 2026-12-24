---
type: lab-tool
name: Debugger and USB-to-UART adapter
summary: "Whether you need a debug probe or only a serial adapter for your ESP32, Pico or STM32, which boards have one built in, what the free licence of the J-Link EDU forbids, and how not to destroy a 3.3 V board with 5 V."
tags: [esp32, stm32, raspberry-pi, beginner-friendly, low-cost]
keywords: [jtag, swd, cmsis-dap, openocd, j-link, segger, st-link, debug-probe, picoprobe, ftdi, cp2102n, ch340, serial, uart, ttl, flashing, console]
kind: [debugger, usb-uart-adapter]
evidence: researched
last_verified: 2026-12-25
---

# Debugger and USB-to-UART adapter

A **USB-to-UART adapter** carries text between a computer and the serial pins of a board. A **debugger** goes further: it loads a program,
stops it at a line and shows what is in the memory.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**USB-to-UART adapter**

| Model | Level | Take it when | Maker | Bit rate (Mbit/s) | Logic (V) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| CP2102N Friend (5335) | Budget | a board without USB needs a program, or its messages must reach the computer | Adafruit | up to 3 | 3.3 | USB C, UART | [$5.95](https://www.adafruit.com/product/5335), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/5335) | Its signal pins bear 5 V. Its power pin gives 5 V |
| FTDI Serial Cable, USB-C, 5 V power, 3.3 V logic (4364) | Good | it is used every day, and nothing bare should lie on the table | Adafruit | — | 3.3 | USB C, UART | [$19.95](https://www.adafruit.com/product/4364), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/4364) | The red wire gives 5 V, up to 0.5 A. A sister cable gives 3 V there |

**JTAG/SWD debugger**

| Model | Level | Take it when | Maker | Logic (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| Debug Probe | Budget | you work with a Pico or an STM32 | Raspberry Pi | 3.3 | 32 × 22 | USB, SWD, UART | [$12](https://www.adafruit.com/product/5699), 2026-12-25 | [2026-12-25](https://datasheets.raspberrypi.com/debug/raspberry-pi-debug-probe-product-brief.pdf) | Works with OpenOCD and every tool that speaks CMSIS-DAP. SWD only, no JTAG. Three cables are with it |
| J-Link EDU Mini | Good | you learn or build for yourself, and need many breakpoints or JTAG | SEGGER | — | — | USB C, SWD, JTAG | [$75.95](https://www.adafruit.com/product/3571), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3571), a seller's figures | Its licence forbids work that earns money. No USB cable is with it |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Your board | Take | Why |
|---|---|---|
| ESP32-S3 or C3 with USB | nothing | [a debugger is in the chip](../../components/microcontrollers/espressif-esp32-s3.md) |
| ST Nucleo | nothing | [its ST-LINK is on the board](../../components/microcontrollers/st-nucleo-f446re.md) |
| Raspberry Pi Pico, or a bare Arm chip | Debug Probe | SWD and serial in one box, for little money [1] |
| Anything with JTAG, or many breakpoints | J-Link EDU Mini | known to most programs; not for work that earns money [2] |
| A board that only has serial pins | CP2102N Friend, or the FTDI cable for every day | 3.3 V signals [3][4] |

## Using it

1. **Three wires:** ground to ground, TX to RX, RX to TX. No sign of life: swap the last two, that does no harm.
2. **Power from one side only.** When the board has its own supply, leave the red wire off.
3. **For a debugger** join SWDIO, SWCLK, ground and, where the probe has it, the pin that senses the voltage of the board.
4. **Commands and settings** for each chip: the skill [fw-mcu](../../../skills/fw-mcu/SKILL.md), and
   [its page on debugging](../../../skills/fw-mcu/references/debug.md). Fixed names for serial ports on Linux:
   [fw-serial-can](../../../skills/fw-serial-can/SKILL.md).

## Traps

- **3.3 V signals, and 5 V on the red wire.** Both adapters are made so [3][4]. The 5 V belong on the 5 V pin of a board, never on its 3.3 V pin.
- **Old adapters send 5 V signals.** An ESP32, a Pico and most STM32 pins want 3.3 V. Read the label, or measure with a
  [multimeter](multimeter.md).
- **The J-Link EDU is for learning and hobby.** For a product that is sold you need another licence, says the shop [2]. The Debug Probe has no such
  limit on its page.
- **The Debug Probe speaks SWD, not JTAG** [1], so it does not debug a classic ESP32.
- **The motor runs on when the program stops.** Take the power of the motors off, or lift the wheels, before you set a breakpoint.

## Sources

1. [Raspberry Pi: product brief of the Debug Probe (PDF)](https://datasheets.raspberrypi.com/debug/raspberry-pi-debug-probe-product-brief.pdf), accessed 2026-12-25
2. [Adafruit: SEGGER J-Link EDU Mini](https://www.adafruit.com/product/3571), accessed 2026-12-25
3. [Adafruit: CP2102N Friend](https://www.adafruit.com/product/5335), accessed 2026-12-25
4. [Adafruit: FTDI serial cable with USB-C](https://www.adafruit.com/product/4364), accessed 2026-12-25
