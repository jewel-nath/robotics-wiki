---
type: part
name: Plugs for sensors
summary: "Grove, Qwiic, STEMMA, Gravity and M5Stack's ports: which one to take for the sensors of a robot, a table of what fits what, who decides between 3.3 and 5 V, the two plugs that look alike and burn a board, how long an I2C cable may be, and what to do about a plug that shakes loose."
tags: [beginner-friendly, arduino, esp32, raspberry-pi, low-cost]
keywords: [yahboom, hiwonder, 5264, grove, qwiic, stemma, stemma-qt, gravity, easyc, modulino, hy2.0, hy2.0-4p, jst-sh, sh1.0, jst-ph, ph2.0, jst-gh, gh1.25, connector, plug, sensor-cable, i2c, i2c-hub, i2c-address, multiplexer, tca9548a, pca9548, tca4307, pca9615, hot-swap, pull-up, cable-length, m5stack, port-a, pahub, seeed, sparkfun, adafruit, dfrobot, base-shield, base-hat, shield, fermion, ltc4316, address-shifter, isolator, dfr0576, dfr0759, dfr1193, dfr0565]
kind: sensor-plug
alternatives: [can, rs485]
evidence: researched
last_verified: 2026-12-29
---

# Plugs for sensors

Four wires in one plug: ground, supply and two signals. No solder, and a sensor is joined in a minute. But each maker chose a plug of its own, and two of them look the same with plus and ground swapped.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Logic (V) | Supply (V) | Charges with (mA) | Output (V) | Channels | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grove Base Shield V2.0 for Arduino (103030000) | Seeed Studio | — | 3.3-5 | — | — | 16 | — | — | 69 × 53 | Grove, I2C, UART, analog, digital | [$3.50](https://www.seeedstudio.com/Base-Shield-V2.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Base_Shield_V2/) | Seven plugs for digital pins, four analog, four I2C, one serial. Neighbouring digital plugs share a pin. The switch decides the voltage on every plug. Cheaper from the warehouse in Germany |
| Grove Base Hat for Raspberry Pi (103030275) | Seeed Studio | 3.3 | 3.3 | — | — | 15 | — | — | — | Grove, I2C, UART, analog, PWM, digital | [$5.90](https://www.seeedstudio.com/Grove-Base-Hat-for-Raspberry-Pi.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove_Base_Hat_for_Raspberry_Pi/) | Only for Grove modules that run on 3.3 V. Six plugs for digital pins, four analog with 12 bits, three I2C, one PWM, one serial. The maker names the Pi 2, 3, 4 and Zero, not the 5. A small chip on it answers at 0x04 or 0x08 |
| Grove Shield for Pi Pico V1.0 (103100142) | Seeed Studio | — | 3.3-5 | — | — | 10 | — | — | 56 × 56 | Grove, I2C, UART, SPI, analog, digital | [$3.80](https://www.seeedstudio.com/Grove-Shield-for-Pi-Pico-v1-0-p-4846.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/Grove-Shield-for-Pi-Pico-v1-0-p-4846.html) | Two plugs for I2C, two serial, three analog, three digital. Leave the switch on 3.3 V: the pins of a Pico are made for that. Needs a Pico with its pins soldered on |
| Grove Shield for XIAO, with battery charger (103020312) | Seeed Studio | 3.3 | — | 400 | — | 8 | — | — | — | Grove, I2C, UART, GPIO | [$3.51](https://www.seeedstudio.com/Grove-Shield-for-Seeeduino-XIAO-p-4621.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove-Shield-for-Seeeduino-XIAO-embedded-battery-management-chip/) | Two plugs for I2C, one serial. On sale, 10 % off the list price. The part with the plugs can be broken off. The shop says at most 400 mA for charging, the maker's wiki 500 mA; the charger chip changed at the end of 2025 |
| Grove I2C Hub, 6 ports (103020272) | Seeed Studio | — | 3.3-5 | — | — | 6 | — | — | 40 × 20 × 15 | Grove, I2C | [$1.70](https://www.seeedstudio.com/Grove-I2C-Hub-6-Port-p-4349.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove-I2C-Hub-6Port/) | Only wires, no chip: two sensors with the same address still get in each other’s way |
| Grove 8 Channel I2C Multiplexer, TCA9548A (103020293) | Seeed Studio | — | 3.3-5 | — | — | 8 | — | — | — | Grove, I2C | [$6.50](https://www.seeedstudio.com/Grove-8-Channel-I2C-Hub-TCA9548A-p-4398.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove-8-Channel-I2C-Multiplexer-I2C-Hub-TCA9548A/) | Answers at 0x70 |
| Grove Qwiic Hub (103020292) | Seeed Studio | — | 3.3-5 | — | 3.3 | — | — | — | 25.4 × 17.8 | Grove, Qwiic, I2C | [$3.10](https://www.seeedstudio.com/Grove-Qwiic-Hub-p-4531.html), 2026-12-29 | [2026-12-29](https://wiki.seeedstudio.com/Grove-Qwiic-Hub/) | Two Qwiic plugs and one Grove plug. Its circuit diagram shows a 3.3 V regulator and a level shifter, so a Qwiic sensor is safe behind a Grove plug with 5 V |
| Grove to STEMMA QT / Qwiic cable, 100 mm (4528) | Adafruit | — | — | — | — | — | — | — | — | Grove, Qwiic, I2C | [$1.95](https://www.adafruit.com/product/4528), 2026-12-29 | [2026-12-29](https://www.adafruit.com/product/4528) | Only wires: 5 V on the Grove side is 5 V on the Qwiic side. For I2C modules only |
| STEMMA to STEMMA QT / Qwiic cable, JST PH to JST SH, 200 mm (4424) | Adafruit | — | — | — | — | — | — | — | — | STEMMA, Qwiic, I2C | [$0.95](https://www.adafruit.com/product/4424), 2026-12-29 | [2026-12-29](https://www.adafruit.com/product/4424) | Only wires. Its large plug also goes into a Gravity socket, where plus and ground are swapped: never do that |
| Qwiic to Gravity cable, 200 mm (28768) | SparkFun | — | — | — | — | — | — | — | — | Qwiic, Gravity, I2C | [$1.25](https://www.sparkfun.com/qwiic-to-gravity-cable-jst-sh-to-jst-ph-200mm-28-awg.html), 2026-12-29 | [2026-12-29](https://www.sparkfun.com/qwiic-to-gravity-cable-jst-sh-to-jst-ph-200mm-28-awg.html) | SparkFun names the HUSKYLENS as the module that it is made for. 28 AWG. The module gets 3.3 V |
| Gravity to Qwiic I2C adapter, two ports (DFR1271) | DFRobot | — | 3.3-5.5 | — | — | — | — | — | 30 × 25 | Gravity, Qwiic, I2C | [$1](https://www.dfrobot.com/product-3169.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1271/) | The Gravity side is a row of pins at 2.54 mm, for the cable with single sockets. The maker names no level shifter. A Qwiic cable is in the bag |
| Qwiic / STEMMA QT 5 port hub (5625) | Adafruit | — | — | — | — | 5 | — | 2.1 | 25.4 × 17.8 × 6 | Qwiic, I2C | [$2.50](https://www.adafruit.com/product/5625), 2026-12-29 | [2026-12-29](https://www.adafruit.com/product/5625) | Only wires, no chip |
| PCA9548 8-channel STEMMA QT / Qwiic multiplexer (5626) | Adafruit | — | 3-5 | — | 3.3 | 8 | — | 5.1 | 40.6 × 20.2 × 4.8 | Qwiic, I2C | [$6.95](https://www.adafruit.com/product/5626), 2026-12-29 | [2026-12-29](https://www.adafruit.com/product/5626) | Address 0x70 to 0x77. A regulator for 3.3 V, 500 mA, is on it, so behind a 5 V board the eight plugs can have 3.3 V: set the switch. One with four channels costs less |
| TCA4307 hot-swap I2C buffer (5159) | Adafruit | — | 2.3-5.5 | — | — | — | — | 1.7 | 25.4 × 17.8 × 4.5 | Qwiic, I2C | [$4.95](https://www.adafruit.com/product/5159), 2026-12-29 | [2026-12-29](https://learn.adafruit.com/adafruit-tca4307/overview) | Cuts the far side off after about 40 ms and sends it up to 16 clock pulses. Up to 400 kHz. No level shifter |
| QwiicBus EndPoint (16988) | SparkFun | — | 2.3-5.5 | — | — | — | — | — | — | Qwiic, I2C, RJ45 | [$14.95](https://www.sparkfun.com/sparkfun-qwiicbus-endpoint.html), 2026-12-29 | [2026-12-29](https://www.sparkfun.com/sparkfun-qwiicbus-endpoint.html) | You need two, one for each end. Chip PCA9615, which turns the two signals into two pairs. The 30 m (100 feet) is what SparkFun recommends |
| IO Expansion HAT for Raspberry Pi (DFR0566) | DFRobot | 3.3 | 5 | — | — | 40 | — | — | 65 × 56 | Gravity, I2C, UART, SPI, I2S, analog, PWM, digital | [$6.90](https://www.dfrobot.com/product-1930.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0566) | On sale, $9.90 before. Named for the Pi 3B+, 4B and 5. 28 digital, four analog, four servo, three I2C, one serial. The terminal for the servos takes 6 to 12 V and passes it on to all four servo plugs: too much for many small ones. Address 0x10 |
| IO Expansion HAT, half size (DFR0604) | DFRobot | 3.3 | 5 | — | — | 22 | — | — | 65 × 30 | Gravity, I2C, UART, SPI, analog, PWM, digital | [$10.90](https://www.dfrobot.com/product-1943.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0604) | Ten digital, four analog with 12 bits, four servo, two I2C. Fits a Pi 3B+, 4B and 5 too. Address 0x10 |
| IO Shield for FireBeetle 2 (DFR0762) | DFRobot | 3.3 | 3.3-5.5 | — | — | 22 | — | — | 60 × 25.4 | Gravity, I2C, UART, SPI, analog, digital | [$4.90](https://www.dfrobot.com/product-2395.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0762) | The maker names only the ESP32-E and the M0. For the C5 it sells sets with a shield of their own. Twelve digital, five analog, three I2C, one serial, one SPI |
| IO Expansion Shield for Arduino V7.1 (DFR0265) | DFRobot | 3.3-5 | 7-12 | — | — | 22 | — | — | — | Gravity, I2C, SPI, UART, analog, PWM, digital | [$4.90](https://www.dfrobot.com/product-1009.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0265) | 14 digital, six analog, two I2C. A jumper sets the plugs to 3.3 or 5 V. Servos 4.8 to 6 V by the shop, up to 12 V by the wiki. That voltage stands on all 14 digital plugs: over 5 V it destroys sensors there. A socket for an XBee |
| Gravity multiplexer, 8 channels (DFR0576) | DFRobot | 3.3 | 3.3-5 | — | — | 8 | — | — | 32 × 32 | Gravity, I2C | [$6.90](https://www.dfrobot.com/product-1780.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0576) | Chip TCA9548A. Address 0x70 to 0x77 by a switch. The eight outputs are rows of pins, not plugs |
| Gravity I2C hub (DFR0759) | DFRobot | — | — | — | — | 8 | — | 17 | 37 × 27 | Gravity, I2C | [$1.50](https://www.dfrobot.com/product-2179.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2179.html) | Rows of pins, not plugs. Helps nothing against two equal addresses |
| Gravity address shifter, LTC4316 (DFR1193) | DFRobot | — | 2.25-5.5 | — | — | 1 | — | — | 42 × 32 | Gravity, I2C | [$5.90](https://www.dfrobot.com/product-2922.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1193) | Four addresses by a switch, more with a resistor to solder. Not for the BNO055, says the maker, because it holds the clock |
| Gravity I2C isolator (DFR0565) | DFRobot | 3.3 | 5 | — | 5 | — | 0.15 | — | 42 × 32 | Gravity, I2C | [$16](https://www.dfrobot.com/product-1778.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr0565) | It wants 5 V within 0.15 V and gives 5 V to the sensor. The signals are 3.3 V on both sides |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| Qwiic / STEMMA QT 5 port hub (5625) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/5625%20Stemma%205%20Port%20Hub/5625%20Stemma%205%20Port%20Hub.step) | 25.4 × 17.78 × 1.57 | 4 × Ø2.5, 20.32 × 12.7 apart, the first at (2.54, 2.54) | 4.3 above, 0 below | — |
| PCA9548 8-channel STEMMA QT / Qwiic multiplexer (5626) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/5626%20PCA9548%20Stemma/5626%20PCA9548%20Stemma.step) | 40.64 × 20.32 × 1.57 | 2 × Ø2.5, at (2.54, 2.54), (2.54, 17.91); 2 × Ø2.03, at (38.1, 2.54), (38.1, 17.78) | 2.96 above, 0 below | — |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures.

## Which one

| You build | Take | Why |
|---|---|---|
| **A robot on a 3.3 V board:** ESP32, Pico, Raspberry Pi, Jetson | **Qwiic / STEMMA QT** | one plug for the sensors of two large makers and more. It is always I2C, and always 3.3 V from a Qwiic board [2][3] |
| A robot or a lesson on an Arduino with 5 V | **Grove**, with the Base Shield | the largest choice of simple parts. The same plug also carries analog, serial and plain signals [1]. Adafruit's STEMMA QT sensors stand 5 V too [3], Qwiic ones do not |
| Anything on an M5Stack controller | its own units | the same plug as Grove, with 5 V on it [6] |
| Anything with DFRobot's modules | **Gravity**, and nothing else on the same cable | its wires lie in another order [4] |
| **A robot that shakes, or a board of your own** | **JST GH** with a lock | [below](#a-plug-that-shakes-loose) |

**Not for these, whatever the plug:** motors, servos and long LED strips, because the plug is too weak. A bumper or an edge sensor that must stop the wheels gets a pin of its own.
What sits far from the brain, or beside motor cables, goes on [CAN](can.md) or [RS485](rs485.md).

## The plugs

The order is that of the pins, from one end of the plug to the other.

| System | Plug | Order | Voltage on the plug | Signals |
|---|---|---|---|---|
| **Qwiic** (SparkFun), also easyC and Arduino's Modulino | JST SH, 1.0 mm | ground, plus, SDA, SCL [2] | always 3.3 V [2] | I2C only |
| **STEMMA QT** (Adafruit) | the same | the same [3] | what the board gives, 3 to 5 V. Adafruit's sensors stand both [3] | I2C only |
| **STEMMA** (Adafruit) | JST PH, 2.0 mm | the same [3]. With 3 pins: ground, plus, signal | 3 to 5 V | 4 pins I2C; 3 pins one plain signal [3] |
| **Grove** (Seeed) | its own, 2.0 mm, known as HY2.0-4P | ground, plus, SDA, SCL [1] | 3.3 or 5 V. **The base board decides,** often with a switch | I2C, serial, analog or digital: **the plug does not show which** [1] |
| **M5Stack** | the same HY2.0-4P | ground, plus, SDA, SCL [6] | 5 V [6] | red port A is I2C; B is for plain pins and C serial [7] |
| **Gravity** (DFRobot) | JST PH, 2.0 mm, or a row of pins | plus and ground swapped, SDA and SCL swapped, against STEMMA [4] | 3.3 or 5 V, what the board gives | 4 pins I2C or serial, 3 pins one signal [4] |
| Flight controllers (Pixhawk) | JST GH, 1.25 mm, with a lock | plus, SCL, SDA, ground [12] | **5 V on the plus wire,** on the I2C port and on the one for a GPS; the signals have 3.3 V [12] | I2C |

- **Do not trust the colours.** Yellow is SCL on a Grove cable [1] and SDA on one of M5Stack [6]. The places are the same, so the parts fit. Read the letters beside the plug.
- **Yahboom** uses JST PH with four pins, for two things. A **serial** plug has plus, ground, TX, RX, on its [ROS-WiFi camera](https://github.com/YahboomTechnology/ROS-WiFi-CAM-Module) too (the picture in its first lesson). An **I2C** plug has plus, SCL, SDA, ground on the [8-LP](https://www.yahboom.store/products/8-lp), the [voice module](https://www.yahboom.store/products/voice_module_asr-tts) and version 2.0 of the [4-channel motor driver](https://www.yahboom.store/products/quad-md-module). **The shop page of that driver shows a second order as well:** plus, ground, SCL, SDA, in another photo of the board and in its table of pins. In the wrong one, ground meets a signal. All read on photos: go by the print on your own board, and measure before the first contact. Plus is 5 V. The order fits neither STEMMA nor Gravity, though the plug goes in.
- **Hiwonder** uses a white plug with four pins, slightly wider than PH 2.0, that it calls 5264 ([its list of wires](https://drive.google.com/file/d/1AV3ML5jbfEBqdPTy9PTgY1rDbLTDGH7Y)). **An I2C plug has 5 V, ground, SDA, SCL.** So it is printed on the [ultrasonic sensor V5.6](https://www.hiwonder.com/products/glowing-ultrasonic-sensor), the [line sensor V1.3](https://www.hiwonder.com/products/4-ch-line-follower), the [WonderEcho](https://www.hiwonder.com/products/wonderecho), the carrier of the [P4C5-Cam](https://www.hiwonder.com/products/esp32-p4c5-cam) and the [4-channel motor driver](https://www.hiwonder.com/products/ackermann-steering-chassis), and so it stands on the circuit diagram of its board [RRC Lite](../microcontrollers/robot-control-boards.md#hiwonders-documents). All read by us on photos and one drawing; some versions of the motor driver have SDA and SCL printed the wrong way round. It is the order of no other system here. Plus is 5 V, and the RRC Lite's diagram shows no resistors on SDA and SCL: the module decides how high they are pulled. Before you put such a module on an ESP32 or a Raspberry Pi, measure SDA and SCL with nothing else on them: over 3.3 V they need a level shifter.
- **Lolin's D1 Mini Pro** has the small Qwiic plug with another order: ground, SDA, SCL, plus [9].

## What fits what

Only modules with **I2C**. "Cable" is a plain cable from one plug to the other.

| Sensor → | Qwiic | STEMMA QT | Grove | M5Stack unit | Gravity |
|---|---|---|---|---|---|
| **Board with Qwiic, 3.3 V** | plug in | plug in | cable 4528, if the module runs on 3.3 V | cable 4528, if the unit runs on 3.3 V: M5Stack plans 5 V | SparkFun's Gravity cable or the DFR1271, if it runs on 3.3 V |
| **Grove at 3.3 V** | cable 4528 | cable 4528 | plug in | as above | cross the wires by hand |
| **Grove at 5 V, on an Arduino** | **no: 5 V kills it.** Only through the Grove Qwiic Hub, or Adafruit's multiplexer 5626 set to 3.3 V | cable 4528 | plug in, if it stands 5 V | plug in | cross the wires by hand |
| **M5Stack port, 5 V** | **no: 5 V kills it.** Single wires, with plus on a 3.3 V pin | the same single wires | only a module that stands 5 V; read the line on ESP32 below | plug in | cross the wires by hand |
| **Gravity** | the DFR1271, only when the Gravity side has 3.3 V | the DFR1271 | cross the wires by hand | cross the wires by hand | plug in |

- **The Grove Qwiic Hub is the safe bridge.** Its circuit diagram shows a 3.3 V regulator and a level shifter between the two sides [14]. The cable 4528 has neither, and Adafruit warns of that itself [15].
- **A foreign module on a 5 V port of an ESP32:** many boards pull their signals up to their supply, Adafruit's STEMMA QT boards by rule [3] and the Grove Qwiic Hub too [14]. Then the chip's pins get 5 V, and they are made for 3.3 V: our conclusion from the diagrams, not measured.
  Give such a board 3.3 V from another pin, or look into its circuit diagram first.
- **Two plugs that look alike: STEMMA and Gravity.** The same JST PH, with plus and ground swapped. Adafruit writes that mixing them can damage the boards [4]. A table in the same guide still calls some pairs fine [3]: follow the warning.
- **A Grove cable without the snap** goes into a STEMMA socket too, and there it is right [5]. A Gravity socket is the same JST PH, so it should go in there as well, with plus and ground swapped (our conclusion, not tried).
- **Gravity with 3 pins:** DFRobot changed the order at some time and swapped plus and ground, with the same plug [9]. Read the print on both boards.
- **Analog, digital and serial modules of Grove** fit into an I2C plug and do nothing there. Look for the letters SDA and SCL on the board [5].
- **Serial:** TX must meet RX. Grove names the two from the side of the base board [1].

## Three volts or five

| Board | What is on its plugs |
|---|---|
| Grove Base Shield for Arduino | the switch: 5 V for an Uno, 3.3 V for every board with a 3.3 V chip |
| Grove Shield for Pi Pico | the switch: leave it on 3.3 V |
| Grove Base Hat for Raspberry Pi | 3.3 V, and only modules that run on it. More may damage the Pi, says Seeed [16] |
| Grove Shield for XIAO | 3.3 V |
| Any Qwiic plug | 3.3 V [2] |
| DFRobot's HATs for a Raspberry Pi, and its shield for the FireBeetle | 3.3 V, **but the servo plugs of the HATs carry 5 V, or the 6 to 12 V of their terminal** [18] |
| DFRobot's shield for an Arduino Uno | a jumper, 3.3 or 5 V, **but power on its servo terminal, up to 12 V, goes to all 14 digital plugs** [19] |

## How long, and how many

I2C was made for one circuit board. Three things limit it. The sizes of the resistors are Hackaday's [9].

**1. The cable.** Each metre adds 40 to 120 pF, each chip about 20 pF [10]. The standard ends at 400 pF, and earlier when the resistors are weak. How much the bus may have, computed with TI's formula [11]:

| All pull-up resistors together | at 100 kHz | at 400 kHz |
|---|---|---|
| 10 kΩ, one Adafruit board | 118 pF | 35 pF |
| 4.7 kΩ | 251 pF | 75 pF |
| 2.2 kΩ, one Qwiic board of SparkFun | 400 pF | 161 pF |
| 1.1 kΩ, two of them | 400 pF | 322 pF |

Half a metre of cable and three chips make 120 pF at worst. At 400 kHz that is fine with one SparkFun board on the bus, and too much with two Adafruit boards alone (5 kΩ, 71 pF); at 100 kHz they stand it (236 pF). **When in doubt set 100 kHz.** SparkFun has worked over a metre of cable [2]. Farther, up to 30 m, two QwiicBus EndPoints
send it over an Ethernet cable [17]; on a robot CAN is mostly the better answer.

**2. Too many resistors.** Each board brings its own, and together they get so strong that a chip cannot pull the wire down. At 3.3 V they may not go below 967 Ω [11]. A Raspberry Pi has 1.8 kΩ on the board [9]. With one Qwiic board of 2.2 kΩ that makes 990 Ω, with two 683 Ω
(computed). Most buses still work a little beyond, but this is a cause of rare faults. Cut the small bridge for the pull-ups on all SparkFun boards but one [10].

**3. The same address twice.** All sensors of the VL53 family start at 0x29. A plug has no wire for the reset pin that would tell them apart, so take a **multiplexer**: it joins one sensor at a time. It answers at 0x70 itself. An **address shifter** is simpler for one or two sensors: it sits in the cable, and the program sees another address [20].
A hub does not help here, it is only wires.

**Current:** JST gives 1 A for the SH plug with 28 AWG, 2 A for the PH plug with 24 AWG [8]. SparkFun calls 226 mA very careful for a Qwiic cable, and a few hundred fine [2]. A [HUSKYLENS](../sensors/smart-camera.md) at 3.3 V is already over that careful line.

## A plug that shakes loose

- **Only two of them have a lock.** A Grove cable with the word **"buckled"** snaps in; "unbuckled" ones, and some sockets, hold by friction only [5]. JST gives its **GH** series a "secure lock", and names none for SH and PH [8]. That is why the drone world uses GH [12].
- **On a slow robot indoors a Qwiic plug mostly holds,** if the cable is not pulled. Tie it down within 3 cm of the plug, leave a small loop, and keep it off everything that turns. A drop of hot glue from plug to board holds it and comes off again.
- **On a walking robot, a drone or outdoors** take GH on your own board, or solder the wires and take the strain off.
- **Plan for the moment when it comes loose.** The program needs a time limit for every sensor: no fresh value means stop. A cable that hangs on by one wire can hold the whole bus down, and then every sensor on it is silent.
  The TCA4307 cuts such a branch off after about 40 ms and frees it [13]. Put it before the sensor on the longest cable.
- **Never plug or unplug with the power on.** I2C is not made for it: the bus can hang [13]. Seeed's ultrasonic sensor can even break.

## Which modules of Grove

Seeed's shop had 255 Grove articles in stock on 2026-12-29. Most measure air, water, light or the body, or are LEDs, buttons and relays. For a robot these are worth a look:

| Job | Module | Or rather |
|---|---|---|
| short distance | [VL53L0X, or the ultrasonic one](../sensors/distance-sensor.md) | the VL53L4CD for table edges |
| colour of a thing | [Color Sensor V3.0](../sensors/distance-sensor.md#colours) | a [smart camera](../sensors/smart-camera.md) from farther away |
| a person near, a sign with the hand | [radar and gesture sensors](../sensors/presence-sensor.md) | the camera that the robot has anyway |
| two small motors on two wires | [I2C Motor Driver](../motor-drivers/dc-motor-driver.md) | a driver on PWM pins, when you have them |
| find things in a picture | [Grove Vision AI V2](../sensors/smart-camera.md) | |
| motion under vibration | [BMI088](../sensors/imu.md) | |

**Better elsewhere:** the line finder sees one point, where [Pololu's QTR](../sensors/distance-sensor.md) sees six. The AS5600 angle sensor, the scale chip HX711 and the 16-channel servo board are the same chips as in the
lists of [encoders](../sensors/encoder.md), [force sensors](../sensors/force-sensor.md) and [servo drivers](../motors/pwm-servo.md).

## Gravity, part by part

DFRobot puts this plug on hundreds of modules, many of them for water, soil and gas. For the usual sensors of a robot take Qwiic: its plug does not hide which voltage and which signals are on it. What the system consists of:

| Part | Good | Not so good |
|---|---|---|
| Shields and HATs, above | a plug for every pin: also for analog, digital and servos | power on the servo terminal can reach the other plugs |
| I2C hub, DFR0759 | eight modules on one plug, for next to nothing | rows of pins, not plugs: the cables hold by friction |
| Multiplexer, DFR0576 | eight sensors with one address. As cheap as Adafruit's with Qwiic plugs | the same rows of pins, and signals of 3.3 V only |
| Address shifter, DFR1193 | nothing to switch in the program, only a new address to write into it | one for each sensor. Not for a BNO055, says the maker, because that chip holds the clock [20] |
| Isolator, DFR0565 | it makes 5 V of its own for the sensor, up to 150 mA, so that one in water shares no ground with the robot | wants 5 V within 0.15 V and gives 5 V [21]: feed no 3.3 V sensor with it |
| Adapter to Qwiic, DFR1271 | a very cheap bridge | only when the Gravity side has 3.3 V |

- **"Gravity" has a plug, "Fermion" has none.** Fermion boards of the same shop are for solder and pins, and cheaper.
- **4 pins may be I2C or serial.** Some modules have a small switch for it: look at it first when nothing answers.

## Traps

- **A cable from a no-name shop can be crossed.** One bundle of JST SH cables had the two ends wired the other way round [9]. Hold both plugs side by side and compare the colours, or beep them through.
- **Neighbouring digital plugs of Grove share a pin:** D2 carries the pins 2 and 3, D3 the pins 3 and 4 [1]. Two modules that use both signals must not sit side by side.
- **"Does not answer" is mostly not the sensor.** Run an I2C scanner first: [the fault, step by step](../../guides/find-a-fault.md#my-i2c-sensor-is-not-found-or-vanishes-while-the-robot-drives).

## Alternatives

- [CAN](can.md) and [RS485](rs485.md): longer, and hard to disturb.
- **USB** for a sensor beside a computer: a lock is missing there too.
- [Power plugs](../power/power-connector.md), for everything that moves.

## Sources

1. [Seeed Studio wiki: Grove, pins, kinds of signal and cables](https://wiki.seeedstudio.com/Grove_System/), accessed 2026-12-29
2. [SparkFun: Qwiic, questions and rules](https://www.sparkfun.com/qwiic), accessed 2026-12-29
3. Adafruit: [STEMMA and STEMMA QT, technical specs](https://learn.adafruit.com/introducing-adafruit-stemma-qt/technical-specs) and [comparison of the systems](https://learn.adafruit.com/introducing-adafruit-stemma-qt/stemma-qt-comparison), accessed 2026-12-29
4. [Adafruit: DFRobot Gravity is not compatible](https://learn.adafruit.com/introducing-adafruit-stemma-qt/dfrobot-gravity), accessed 2026-12-29. DFRobot's own order: [cable FIT0513](https://www.dfrobot.com/product-1581.html)
5. [Adafruit: Grove beside STEMMA](https://learn.adafruit.com/introducing-adafruit-stemma-qt/seeed-studio-grove), accessed 2026-12-29
6. M5Stack: [Unit PaHub](https://docs.m5stack.com/en/unit/pahub2) and [Core2](https://docs.m5stack.com/en/core/Core2), tables of HY2.0-4P, accessed 2026-12-29
7. [OpenELAB, a seller: M5Stack's ports and Grove](https://openelab.io/blogs/learn/m5stack-grove-interface-guide), accessed 2026-12-29
8. JST, data sheets: [SH](https://www.jst-mfg.com/product/pdf/eng/eSH.pdf), [GH](https://www.jst-mfg.com/product/pdf/eng/eGH.pdf), [PH](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf), accessed 2026-12-29
9. [Hackaday: the connector zoo of I2C](https://hackaday.com/2022/05/04/the-connector-zoo-i2c-ecosystems), 2022-05-04, accessed 2026-12-29
10. [SparkFun: I2C over long cables](https://news.sparkfun.com/2366), accessed 2026-12-29
11. [Texas Instruments: I2C pull-up resistors, SLVA689A](https://www.ti.com/lit/an/slva689/slva689.pdf), accessed 2026-12-29
12. [Pixhawk connector standard, DS-009](https://github.com/pixhawk/Pixhawk-Standards/blob/master/DS-009%20Pixhawk%20Connector%20Standard.pdf), accessed 2026-12-29
13. [Adafruit: TCA4307 hot-swap buffer](https://learn.adafruit.com/adafruit-tca4307/overview), accessed 2026-12-29
14. [Seeed Studio: circuit diagram of the Grove Qwiic Hub](https://files.seeedstudio.com/products/103020292/doc/Grove-Qwiic-Hub_v1.0_SCH_190808.pdf), accessed 2026-12-29
15. [Adafruit: Grove to STEMMA QT cable](https://www.adafruit.com/product/4528), accessed 2026-12-29
16. [Seeed Studio wiki: Grove Base Hat](https://wiki.seeedstudio.com/Grove_Base_Hat_for_Raspberry_Pi/), accessed 2026-12-29
17. [SparkFun: QwiicBus EndPoint](https://www.sparkfun.com/sparkfun-qwiicbus-endpoint.html), accessed 2026-12-29
18. [DFRobot wiki: IO Expansion HAT for Raspberry Pi](https://wiki.dfrobot.com/dfr0566), accessed 2026-12-29
19. [DFRobot wiki: IO Expansion Shield for Arduino](https://wiki.dfrobot.com/dfr0265), accessed 2026-12-29
20. [DFRobot wiki: I2C address shifter](https://wiki.dfrobot.com/dfr1193), accessed 2026-12-29
21. [DFRobot wiki: I2C isolator](https://wiki.dfrobot.com/dfr0565), accessed 2026-12-29
