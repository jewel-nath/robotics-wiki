---
type: lab-tool
name: Oscilloscope and logic analyser
summary: "Whether a robot builder needs an oscilloscope or a logic analyser first, how many megahertz are enough for PWM, I2C and CAN, and how to connect one without destroying it, the board or the computer."
tags: [beginner-friendly, low-cost, ai-agents, can-bus]
keywords: [scope, dso, osciloscope, logic-analyzer, sigrok, pulseview, dsview, saleae, dslogic, siglent, fnirsi, bandwidth, sample-rate, i2c, spi, uart, pwm, probe, ground-clip]
kind: [logic-analyser, oscilloscope]
evidence: researched
last_verified: 2026-12-25
---

# Oscilloscope and logic analyser

A **logic analyser** records many signals as high or low and reads the messages out of them. An **oscilloscope** draws the real voltage of a
few signals. "The sensor does not answer" is a question for the first, "the board resets when the motor starts" one for the second.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Oscilloscope**

| Model | Level | Take it when | Maker | Counts | Bandwidth (MHz) | Samples (million/s) | Steps of the voltage (bit) | Channels | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2C53T | Budget | you look at PWM, servo and serial signals and at noise on a supply | FNIRSI | 19,999 | 50 | 250 | — | 2 | 300 | 167 × 89 × 35 | USB C | [$103.24](https://www.fnirsi.com/products/2c53t), 2026-12-25 | [2026-12-25](https://www.fnirsi.com/products/2c53t) | Keeps only 1,000 points of a signal. CAT III 1000 V is printed at its meter sockets, but the maker's page names no test and no category for the scope inputs, so keep it off the mains |
| SDS804X HD | Good | you debug motor drivers, power stages and boards of your own | Siglent | — | 70 | 2,000 | 12 | 4 | — | — | USB, ethernet | [$461](https://siglentna.com/product/sds804x-hd/), 2026-12-25 | [2026-12-25](https://siglentna.com/digital-oscilloscopes/sds800x-hd-digital-storage-oscilloscope/) | Out of stock on that day; the shop expected it about 2027-02-15. The SDS802X HD has two inputs and costs less |

**Logic analyser**

| Model | Level | Take it when | Maker | Samples (million/s) | Steps of the voltage (bit) | Voltage limit (V) | Channels | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| USB Logic Analyzer, 24 MHz, 8 channels | Budget | an I2C sensor or a serial line does not answer | SparkFun | 24 | — | 5.25 | 8 | — | USB C | [$26.95](https://www.sparkfun.com/usb-logic-analyzer-24mhz-8-channel.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/usb-logic-analyzer-24mhz-8-channel.html) | A signal counts as high from 2.0 V, so not for 1.8 V parts. More than 5.25 V can destroy it |
| DSLogic Plus | Good | you record SPI displays, encoders and several buses at once | DreamSourceLab | 400 | — | 30 | 16 | 79 × 74 × 9 | USB | [$149](https://www.dreamsourcelab.com/product/dslogic-series/), 2026-12-25 | [2026-12-25](https://www.dreamsourcelab.com/doc/DSLogic_Plus_Datasheet.pdf) | 400 million on 4 inputs, 100 million on all 16. Up to 30 V only with its own wires. The price was a lowered one on that day |
| Logic 8 | Pro | you hunt rare faults every week, or a script has to read the results | Saleae | 100 | 10 | — | 8 | — | USB | [$499](https://www.saleae.com/products/logic-8), 2026-12-25 | [2026-12-25](https://www.saleae.com/products/logic-8) | Analogue signals with up to 10 million samples a second. More than 25 protocols are built in |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You have | Take | Why |
|---|---|---|
| No answer from an I2C, SPI or UART device | USB Logic Analyzer | the cheapest tool here that shows the messages, with the open program PulseView [1] |
| Signals of 1.8 V, or more than eight | DSLogic Plus | its threshold goes from 0 to 5 V in steps of 0.1 V [2] |
| Rare faults, or a script that reads the results | Logic 8 | it sends everything to the computer without a pause [3] |
| PWM of servos, noise on a supply, no bench | 2C53T | 50 MHz in the hand [4] |
| Boards and motor drivers of your own | SDS804X HD | four inputs, and it reads I2C, SPI, UART and CAN itself [5] |

**How fast?** Record at least four samples for each bit. CAN with 1 Mbit/s needs 4 million a second: every tool here does that. An SPI bus with
20 MHz is too fast for the cheapest one.

**An AI agent can work some of them:** the [AI toolbox](../../build-with-ai/ai-toolbox/README.md#test-instruments) names MCP servers for sigrok,
Saleae and Siglent.

## Using it

1. **Ground first,** on the board, then the signals. Without a common ground you record rubbish.
2. **Know the highest voltage** before you clip on. The USB Logic Analyzer bears 5.25 V [1], so never a battery or a motor wire.
3. **Trigger on the first edge** of the message, and look at both lines of a bus.
4. **For noise on a supply** use the scope with a short ground lead. A long one catches noise that is not there.

## Traps

- **The ground clip of a mains scope is joined to the earth of the building.** On anything but the ground of the board it makes a short circuit.
  Measure between two live points with two inputs, and let the scope subtract.
- **Analyser and board on one computer share its ground.** Take the ground of a motor supply off, and its current goes through the USB cable.
- **"30 V" is true only with the maker's own wires,** as for the DSLogic Plus [2].
- **400 million samples only on few inputs.** The DSLogic Plus does 100 million when all 16 are used [2].
- **A high voltage in the table does not make a scope safe at the mains.** The maker's picture of the 2C53T shows CAT III 1000 V at the sockets of
  its meter. For the scope inputs the page gives ±400 V, but no category, and it names no test for either [4].
  [What CAT means](multimeter.md).

## Sources

1. [SparkFun: USB Logic Analyzer](https://www.sparkfun.com/usb-logic-analyzer-24mhz-8-channel.html), accessed 2026-12-25
2. [DreamSourceLab: data sheet of the DSLogic Plus (PDF)](https://www.dreamsourcelab.com/doc/DSLogic_Plus_Datasheet.pdf), accessed 2026-12-25
3. [Saleae: Logic 8](https://www.saleae.com/products/logic-8), accessed 2026-12-25
4. [FNIRSI: 2C53T](https://www.fnirsi.com/products/2c53t), accessed 2026-12-25
5. [Siglent: SDS800X HD series](https://siglentna.com/digital-oscilloscopes/sds800x-hd-digital-storage-oscilloscope/), accessed 2026-12-25
