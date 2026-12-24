---
type: part
name: Hobby PWM servos (SG90, MG90S, MG996R)
summary: The cheapest way to turn something to an angle, from the 9 g SG90 (0.18 N·m) to the 55 g MG996R (1.1 N·m), set by one pulse wire; good for desk robots, faces and small legs, with no way to know where the joint really is.
tags: [beginner-friendly]
keywords: [pwm-servo, hobby-servo, sg90, mg90s, mg996r, towerpro, pca9685, education, desk-robot]
kind: pwm-servo
alternatives: [feetech-sts3215, robotis-dynamixel-x]
evidence: researched
last_verified: 2026-12-23
---

# Hobby PWM servos (SG90, MG90S, MG996R)

Motor, gears and a small controller in a plastic box: the length of a pulse sets the angle. They move the faces, ears and legs of desk
robots such as [Sesame](../../robots/sesame.md) and [Petoi's cats and dogs](../../robots/petoi-nybble-bittle.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**PWM servo**

| Model | Maker | Stall torque (N·m) | No-load speed (rpm) | Supply (V) | Stall current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SG90 | TowerPro | 0.18 | 100 | 4.8 | — | 9 | 23 × 12.2 × 29 | PWM | — | [2026-12-24](https://towerpro.com.tw/product/sg90-7/) | Torque at 4.8 V; 0.10 s for 60° |
| MG90S | TowerPro | 0.18 | 100 | 4.8 | — | 13.4 | 22.8 × 12.2 × 28.5 | PWM | — | [2026-12-24](https://towerpro.com.tw/product/mg90s-3/) | Torque at 4.8 V; 0.10 s for 60° |
| MG996R | TowerPro | 1.08 | 53 | 4.8-6.6 | 1.4 | 55 | 40.7 × 19.7 × 42.9 | PWM | — | [2026-12-24](https://towerpro.com.tw/product/mg996r/) | Torque at 6 V, 0.92 N·m at 4.8 V; 0.19 s for 60° at 4.8 V |
| SG92R | TowerPro | 0.25 | 100 | 3-6 | — | 9 | 23 × 11 × 29 | PWM | [$5.95](https://www.adafruit.com/product/169), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/169), a seller's figures | Speed at 4.8 V; 0.1 s for 60° |
| MG90D | TowerPro | 0.21 | 100 | 4.8-6 | — | 13.4 | 22.8 × 12.2 × 28.5 | PWM | [$9.95](https://www.adafruit.com/product/1143), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/1143), a seller's figures | Torque and speed at 4.8 V; 0.1 s for 60° |
| Standard servo, metal gears (1142) | Adafruit | 1 | 62.5 | 4.8-6 | — | 62.4 | 40.7 × 19.7 × 42.9 | PWM | [$19.95](https://www.adafruit.com/product/1142), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/1142) | Torque and speed at 6 V; 0.16 s for 60°. Its label reads TowerPro MG995R |

**Servo adapter**

| Model | Maker | Channels | Bus or plug | Price | Read |
|---|---|---|---|---|---|
| PCA9685 16-channel servo driver (815) | Adafruit | 16 | I2C, PWM | [$14.95](https://www.adafruit.com/product/815), 2026-12-23 | [2026-12-23](https://www.adafruit.com/product/815) |
<!-- models:end -->

## Specs

| Figure | SG90 | MG90S | MG996R |
|---|---|---|---|
| Gears | plastic [1] | metal [2] | metal [3] |
| Current | 0.5 to 2 A while moving [1] | not given | stall current in the table above |

Adafruit sells one of each size: a 9 g one [4], a 13.4 g one with metal gears [5] and a standard one of 1 N·m [6].

**The signal:** one pulse of about 1 to 2 ms, 50 times a second. Servos differ: Adafruit's standard one turns 120° on pulses of
1.5 to 2.5 ms, and further on longer ones [6].

## Using it

- **Many servos from two wires:** a PCA9685 board gives 16 pulse outputs over I2C [7]. An ESP32-S3 makes 8 without one.
- **Power them apart from the brain.** A few servos that start together pull several amps and reset the microcontroller. Give them their
  own 5 to 6 V supply, join the grounds, and put a large capacitor at the servos.
- **Turn the pulses off** when nothing has to be held. It stops the buzzing and saves the battery.

## Traps

- **You never know where the joint is.** Nothing comes back, so a blocked leg looks like a good one to your code.
- **They jump at power-on** to whatever the first pulse says. Send the resting angle first, then switch their power on.
- **Many are copies.** TowerPro itself warns of fakes [1]. A copy often has less torque and other end stops: test each one.
- **Not for an arm that learns.** Imitation learning needs the joint's measured angle:
  [Feetech STS3215](feetech-sts3215.md) is the cheapest servo that gives it.

## Alternatives

- [Feetech STS3215](feetech-sts3215.md): dearer, but it knows its angle, load and temperature, and needs one bus for all.
- [Dynamixel XL330](robotis-dynamixel-x.md): an 18 g smart servo, dearer again.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

## Sources

1. [TowerPro: SG90, with its answers to customers](https://towerpro.com.tw/product/sg90-7/), accessed 2026-12-23
2. [TowerPro: MG90S](https://towerpro.com.tw/product/mg90s-3/), accessed 2026-12-23
3. [TowerPro: MG996R](https://towerpro.com.tw/product/mg996r/), accessed 2026-12-23
4. [Adafruit: micro servo SG92R](https://www.adafruit.com/product/169), accessed 2026-12-23
5. [Adafruit: micro servo MG90D](https://www.adafruit.com/product/1143), accessed 2026-12-24
6. [Adafruit: standard servo, metal gears](https://www.adafruit.com/product/1142), accessed 2026-12-23
7. [Adafruit: 16-channel PWM and servo driver, PCA9685](https://www.adafruit.com/product/815), accessed 2026-12-23
