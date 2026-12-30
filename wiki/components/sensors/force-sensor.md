---
type: part
name: Force sensors and load cells
summary: "Load cells with their amplifiers, thin films that feel pressure and six-axis sensors for a wrist: what each can really tell, how to choose the range, and when the current of the motor is enough."
tags: [grasping, torque-control, calibration]
keywords: [force-sensor, load-cell, strain-gauge, hx711, nau7802, fsr, force-sensing-resistor, force-torque-sensor, six-axis, ft-300, px6d, tal220b, weight, scale]
kind: force-sensor
alternatives: [touch-sensor, robotiq-2f-85]
evidence: researched
last_verified: 2026-12-24
---

# Force sensors and load cells

How heavy is it, how hard does the hand press, what pushes against the arm? A sensor for a wrist costs
nearly three hundred times as much as a film for a finger.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rate (Hz) | Force (N) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TAL220B load cell, 5 kg | SparkFun | — | 49 | — | — | 55 × 12.7 × 12.7 | bridge | [$15.50](https://www.sparkfun.com/load-cell-5kg-straight-bar-tal220b.html), 2026-12-24 | [2026-12-24](https://www.sparkfun.com/load-cell-5kg-straight-bar-tal220b.html) | 49 N is computed from 5 kg. It needs an amplifier such as the two below |
| Load Cell Amplifier HX711 | SparkFun | 10-80 | — | 2.7-5 | — | — | clock data | [$4.95](https://www.sparkfun.com/sparkfun-load-cell-amplifier-hx711.html), 2026-12-24 | [2026-12-24](https://www.sparkfun.com/sparkfun-load-cell-amplifier-hx711.html) | 10 or 80 readings a second. Two wires of its own kind, not I2C |
| NAU7802 board (4538) | Adafruit | — | — | 3.3-5 | 2.3 | 25.3 × 23 × 4.5 | I2C | [$5.95](https://www.adafruit.com/product/4538), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/4538) | Always address 0x2A. The second input is on boards since June 2025 |
| MF01A-N-221-A01 | Alpha | — | 0.3-10 | — | 0.9 | 60.4 × 18.33 × 0.56 | analog | [$3.95](https://www.adafruit.com/product/166), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/166), a seller's figures | Two pieces differ by 10 %: good for more or less, not for grams. Its round field is 1/2 inch wide |
| FT 300-S | Robotiq | 100 | 300 | — | 440 | — | RS485 | [$10,643](https://www.roboticscenter.ai/store/product/robotiq-ft-300s-force-torque-sensor), 2026-12-25 | [2026-12-24](https://blog.robotiq.com/hubfs/Product-sheets/FT%20300/ur/Product_sheet-FT300S_FC_EN.pdf) | 30 N·m too. IP65. The price is a dealer's, on back order: the maker names none |
| PX6D-75A | PaXini Tech | 1,000 | 50 | 9-24 | 180 | Ø75 × 24 | RS485, CAN, USB, EtherCAT | [$1,080](https://aifitlab.com/products/paxini-tech-px6d-6-axis-force-torque-sensor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/paxini-tech-px6d-6-axis-force-torque-sensor), a seller's figures | 2 N·m too. One bus, chosen when you order; the USB version takes 5 V. Error 0.5 % of the full range, by the maker's own word |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| NAU7802 board (4538) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/4538%20NAU7802/4538%20NAU7802%20Rev%20C.step), licence MIT | 25.4 × 22.86 × 1.57 | 4 × Ø2.5, 20.32 × 17.78 apart, the first at (2.54, 2.54) | 8.55 above, 1.88 below | With the terminal block, whose pins reach out below |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Question | Take | How good |
|---|---|---|
| Is something in the hand? More or less? | the FSR film | two pieces differ by 10 % [1]: a threshold, not a weight |
| How many grams? | a bar load cell with NAU7802 or HX711 | grams, after calibration with a known weight |
| Which way does the arm push? | six axes at the wrist | newtons and newton metres in all directions |
| Did the arm hit something? | the current or the torque of the joints | rough, but it costs nothing: [Choose a joint motor](../../guides/choose-a-joint-motor.md) |

- **NAU7802 or HX711?** The first speaks I2C and reads two cells. The second needs two pins and careful timing for each cell, and has more examples.
- **FT 300-S or PX6D?** The FT 300-S is made for industrial arms, with 300 N and ready software for them [2]. The PX6D-75A is lighter, gives 1,000 readings a second and
  is made in versions for CAN, RS485, EtherCAT and USB [3].
- **Some arms have it inside:** the e-Series of [Universal Robots](../../robots/universal-robots.md) at its flange.

## Using it

- **Choose at least twice the greatest force** that you expect, says Adafruit [4]. Count the weight of the gripper and the knock of a sudden stop too.
- **One end fixed, one end free.** The bar must bend: put a spacer at both ends, and nothing under the middle. The arrow shows the way of the load [4].
- **Take away the empty weight at each start,** then calibrate with something that you weighed on a kitchen scale.
- **80 readings a second instead of 10** make an HX711 [5] quick enough to stop a gripper, with more noise.
- **Short, twisted wires** from the cell to the amplifier. The signal is a few thousandths of a volt.
- **Do not solder an FSR** unless you are quick: the heat melts its plastic. Plug or clamp it [1].

## Traps

- **It drifts.** Warm motors beside a load cell move its zero. Take the zero again when the hand is empty.
- **A wrist sensor feels the gripper's weight,** and that turns with the arm. The software must take it away for each pose.
- **"5 kg" is the limit of the bar,** not of your lever. A load 20 cm out twists it far more than the same load in the middle.
- **It is no safety device.** A sensor and a program that you wrote do not make an arm safe beside people.

## Alternatives

- [Touch and tactile skins](touch-sensor.md): where it presses, not only how hard.
- **The current of a servo:** [Feetech](../motors/feetech-sts3215.md) and [Dynamixel](../motors/robotis-dynamixel-x.md) servos report their load.

## Sources

1. [Adafruit: round force-sensitive resistor](https://www.adafruit.com/product/166), accessed 2026-12-24
2. [Robotiq: FT 300-S product sheet](https://blog.robotiq.com/hubfs/Product-sheets/FT%20300/ur/Product_sheet-FT300S_FC_EN.pdf), accessed 2026-12-24
3. [AIFITLAB: PaXini PX6D](https://aifitlab.com/products/paxini-tech-px6d-6-axis-force-torque-sensor), accessed 2026-12-24
4. [Adafruit: strain gauge load cells](https://www.adafruit.com/product/4630), accessed 2026-12-24
5. [SparkFun: load cell amplifier HX711](https://www.sparkfun.com/sparkfun-load-cell-amplifier-hx711.html), accessed 2026-12-24
