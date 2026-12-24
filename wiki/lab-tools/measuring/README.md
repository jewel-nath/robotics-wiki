# Measuring

They show what a circuit does, feed it, and talk to its chips.

<!-- index:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day. A model without a link has no page of its own.

## Multimeter

| Model | Level | Maker | What it does | Take it when | Main figures | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| [A875 Smart Digital Multimeter](multimeter.md) | Budget | Artech | Finds by itself whether it sees voltage, resistance or a closed joint, and has a probe for temperature | you work on batteries, USB and small boards, and never open anything that is plugged into the wall | counts 6,000, voltage limit 600 V, rated current 10 A, mass 200 g, size 141 × 77 × 35 mm | — | [$27.95](https://www.sparkfun.com/artech-smart-digital-multimeter-a875.html), 2026-12-25 | [2026-12-25](https://cdn.sparkfun.com/assets/a/f/6/3/f/A875_E-Catalgoue.pdf) | CAT II 600 V, says its data sheet. Its 10 A socket has no fuse. The shop sells it without its two AAA batteries |
| [BM235, EEVblog edition](multimeter.md) | Good | Brymen | A small, tough meter for electronics, tested to the safety standard and with a fuse behind both current sockets | you want one meter for many years, or you will now and then measure in a mains device | counts 6,000, voltage limit 1,000 V, rated current 10 A, mass 334 g, size 161 × 80 × 50 mm | — | [$125](https://eevblog.store/products/eevblog-bm235-multimeter), 2026-12-25 | [2026-12-25](http://www.eevblog.com/files/BM235-Manual-EEVblog.pdf) | CAT II 1000 V, CAT III 600 V, CAT IV 300 V, says its manual. Ships from Australia |
| [87V](multimeter.md) | Pro | Fluke | The meter of many workshops, for motors and drives too, with a lifetime warranty | you measure in cabinets and at motor drives as a trained person, or many people share the meter | counts 6,000, voltage limit 1,000 V, rated current 10 A, mass 624 g, size 201 × 98 × 52 mm | — | [$579.99](https://www.fluke.com/en-us/product/electrical-testing/digital-multimeters/fluke-87v), 2026-12-25 | [2026-12-25](https://www.fluke.com/en-us/product/electrical-testing/digital-multimeters/fluke-87v) | CAT III 1000 V, CAT IV 600 V. Shows up to 19,999 in its fine mode. Mass and size with its holster |

## USB-C power meter

| Model | Level | Maker | What it does | Take it when | Main figures | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| USB C Power Monitor (6272) | Budget | Adafruit | Shows what a board draws from USB-C, and counts the energy over time | you want to know whether the charger gives enough, and what the robot draws | voltage limit 50 V, rated current 6 A, size 43 × 25 × 10 mm | USB C | [$22.95](https://www.adafruit.com/product/6272), 2026-12-25 | [2026-12-25](https://cdn-shop.adafruit.com/product-files/6272/P6272+C21820-001_datasheet.pdf) | Works from 4.5 V. Its screen stays dark until a device asks the charger for power |
| FNB58, without Bluetooth | Good | FNIRSI | Also asks a charger for a higher voltage, tests cables, and draws the current as a curve | a board resets and you suspect the charger or the cable | voltage limit 28 V, rated current 7 A | USB C, USB A, micro USB | [$53.99](https://www.fnirsi.com/products/fnb58), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/fnb58) | Works from 4 V. A higher voltage that it asks for stays on the cable, so take a board that needs 5 V off first |

## DC power supply

| Model | Level | Maker | What it does | Take it when | Main figures | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| [DPS-150 Plus, with a US or EU charger](dc-power-supply.md) | Budget | FNIRSI | A small supply that makes its output from a USB-C charger or another DC source | you try boards, servos and small motors, and the table is small | power 150 W, supply 5-30 V, output 0-30 V, channels 1, rated current 5 A | USB C | [$89.99](https://www.fnirsi.com/products/dps-150), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/dps-150) | It only steps down, so from a 20 V charger the output stays below 20 V. The maker says 32 V in its table and 30 V in its warning for the highest input. The version without a charger costs less |
| [SPD3303X-E](dc-power-supply.md) | Good | Siglent | Two supplies that you set one by one, and a third for 2.5, 3.3 or 5 V, in one mains instrument | you feed a motor and its controller at once, or let a program set the voltage | output 0-32 V, channels 3, rated current 3.2 A | — | [$459](https://siglentna.com/product/spd3303x-e/), 2026-12-25 | [2026-12-25](https://siglentna.com/product/spd3303x-e/) | 3.2 A is little for a robot's drive motors. The voltage is that of the two main outputs |

## Oscilloscope

| Model | Level | Maker | What it does | Take it when | Main figures | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| [2C53T](oscilloscope-logic-analyser.md) | Budget | FNIRSI | A handheld scope with a multimeter and a signal generator in it, on its own battery | you look at PWM, servo and serial signals and at noise on a supply | counts 19,999, bandwidth 50 MHz, samples 250 million/s, channels 2, mass 300 g | USB C | [$103.24](https://www.fnirsi.com/products/2c53t), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/2c53t) | Keeps only 1,000 points of a signal. CAT III 1000 V is printed at its meter sockets, but the maker's page names no test and no category for the scope inputs, so keep it off the mains |
| [SDS804X HD](oscilloscope-logic-analyser.md) | Good | Siglent | A bench scope with four inputs and fine steps, which reads serial buses and answers programs over the network | you debug motor drivers, power stages and boards of your own | bandwidth 70 MHz, samples 2,000 million/s, steps of the voltage 12 bit, channels 4 | USB, ethernet | [$461](https://siglentna.com/product/sds804x-hd/), 2026-12-25 | [2026-12-25](https://siglentna.com/digital-oscilloscopes/sds800x-hd-digital-storage-oscilloscope/) | Out of stock on that day; the shop expected it about 2027-02-15. The SDS802X HD has two inputs and costs less |

## Logic analyser

| Model | Level | Maker | What it does | Take it when | Main figures | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| [USB Logic Analyzer, 24 MHz, 8 channels](oscilloscope-logic-analyser.md) | Budget | SparkFun | Records eight signals into a computer, where the free program PulseView reads them | an I2C sensor or a serial line does not answer | samples 24 million/s, voltage limit 5.25 V, channels 8 | USB C | [$26.95](https://www.sparkfun.com/usb-logic-analyzer-24mhz-8-channel.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/usb-logic-analyzer-24mhz-8-channel.html) | A signal counts as high from 2.0 V, so not for 1.8 V parts. More than 5.25 V can destroy it |
| [DSLogic Plus](oscilloscope-logic-analyser.md) | Good | DreamSourceLab | Sixteen inputs with shielded wires, a threshold you can set, and memory of its own for fast signals | you record SPI displays, encoders and several buses at once | samples 400 million/s, voltage limit 30 V, channels 16, size 79 × 74 × 9 mm | USB | [$149](https://www.dreamsourcelab.com/product/dslogic-series/), 2026-12-25 | [2026-12-25](https://www.dreamsourcelab.com/doc/DSLogic_Plus_Datasheet.pdf) | 400 million on 4 inputs, 100 million on all 16. Up to 30 V only with its own wires. The price was a lowered one on that day |
| [Logic 8](oscilloscope-logic-analyser.md) | Pro | Saleae | Records digital and analogue signals for as long as you like, and streams them to a computer without a pause | you hunt rare faults every week, or a script has to read the results | samples 100 million/s, steps of the voltage 10 bit, channels 8 | USB | [$499](https://www.saleae.com/products/logic-8), 2026-12-25 | [2026-12-25](https://www.saleae.com/products/logic-8) | Analogue signals with up to 10 million samples a second. More than 25 protocols are built in |

## USB-to-UART adapter

| Model | Level | Maker | What it does | Take it when | Main figures | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| [CP2102N Friend (5335)](debugger-usb-uart.md) | Budget | Adafruit | A tiny board that turns USB-C into a serial port with the six pins of an FTDI cable | a board without USB needs a program, or its messages must reach the computer | bit rate up to 3 Mbit/s, logic 3.3 V | USB C, UART | [$5.95](https://www.adafruit.com/product/5335), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/5335) | Its signal pins bear 5 V. Its power pin gives 5 V |
| [FTDI Serial Cable, USB-C, 5 V power, 3.3 V logic (4364)](debugger-usb-uart.md) | Good | Adafruit | The same as a finished cable of one metre with an FTDI chip in its plug | it is used every day, and nothing bare should lie on the table | logic 3.3 V | USB C, UART | [$19.95](https://www.adafruit.com/product/4364), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/4364) | The red wire gives 5 V, up to 0.5 A. A sister cable gives 3 V there |

## JTAG/SWD debugger

| Model | Level | Maker | What it does | Take it when | Main figures | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| [Debug Probe](debugger-usb-uart.md) | Budget | Raspberry Pi | Loads and stops programs on the Pico and other Arm chips over SWD, and is a USB-to-UART adapter too | you work with a Pico or an STM32 | logic 3.3 V, size 32 × 22 mm | USB, SWD, UART | [$12](https://www.adafruit.com/product/5699), 2026-12-25 | [2026-12-25](https://datasheets.raspberrypi.com/debug/raspberry-pi-debug-probe-product-brief.pdf) | Works with OpenOCD and every tool that speaks CMSIS-DAP. SWD only, no JTAG. Three cables are with it |
| [J-Link EDU Mini](debugger-usb-uart.md) | Good | SEGGER | A fast probe for SWD and JTAG that most development programs know | you learn or build for yourself, and need many breakpoints or JTAG | — | USB C, SWD, JTAG | [$75.95](https://www.adafruit.com/product/3571), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3571), a seller's figures | Its licence forbids work that earns money. No USB cable is with it |
<!-- index:end -->
