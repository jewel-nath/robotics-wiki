---
type: part
name: Hobby PWM servos (SG90, MG90S, MG996R)
summary: The cheapest way to turn something to an angle, from the 9 g SG90 (0.18 N·m) to the 55 g MG996R (1.1 N·m), set by one pulse wire; good for desk robots, faces and small legs, with no way to know where the joint really is.
tags: [pwm-servo, hobby-servo, sg90, mg90s, mg996r, towerpro, pca9685, education, desk-robot]
category: actuator
subcategory: pwm-servo
maker: TowerPro and many others
model: SG90, MG90S, MG996R
specs: {stall_torque_nm: "0.18 (SG90) to 1.08 (MG996R at 6 V)", voltage_v: "4.8-6", mass_g: "9 to 55", signal: "one pulse of 1 to 2 ms, 50 times a second"}
interfaces: [pwm]
cost: {usd: 5.95, qty: 1, as_of: 2026-12-23, source: "https://www.adafruit.com/product/169"}
where_to_buy:
  - {seller: Adafruit, url: "https://www.adafruit.com/product/169", as_of: 2026-12-23}
datasheet: "https://towerpro.com.tw/product/mg996r/"
alternatives: [feetech-sts3215, robotis-dynamixel-x]
evidence: researched
last_verified: 2026-12-23
---

# Hobby PWM servos (SG90, MG90S, MG996R)

Motor, gears and a small controller in a plastic box: the length of a pulse sets the angle. They move the faces, ears and legs of desk
robots such as [Sesame](../../robots/sesame.md) and [Petoi's cats and dogs](../../robots/petoi-nybble-bittle.md).

## Specs

| Figure | SG90 | MG90S | MG996R |
|---|---|---|---|
| Stall torque | 0.18 N·m at 4.8 V [1] | 0.18 N·m at 4.8 V [2] | 0.92 N·m at 4.8 V, 1.08 at 6 V [3] |
| Speed | 0.10 s for 60° [1] | 0.10 s for 60° [2] | 0.19 s for 60° at 4.8 V [3] |
| Mass, gears | 9 g, plastic [1] | 13.4 g, metal [2] | 55 g, metal [3] |
| Stall current | 0.5 to 2 A while moving [1] | not given | 1.4 A [3] |

Adafruit sells the next size of each kind: a 9 g one at $5.95 [4], a metal 13 g one at $9.95 [5] and a standard 1 N·m one at $19.95 [6].

## Using it

- **Many servos from two wires:** a PCA9685 board gives 16 pulse outputs over I2C for $14.95 [7]. An ESP32-S3 makes 8 without one.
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

- [Feetech STS3215](feetech-sts3215.md): from $17, knows its angle, load and temperature, and needs one bus for all.
- [Dynamixel XL330](robotis-dynamixel-x.md): the 18 g smart servo, $27.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

## Sources

1. [TowerPro: SG90, with its answers to customers](https://towerpro.com.tw/product/sg90-7/), accessed 2026-12-23
2. [TowerPro: MG90S](https://towerpro.com.tw/product/mg90s-3/), accessed 2026-12-23
3. [TowerPro: MG996R](https://towerpro.com.tw/product/mg996r/), accessed 2026-12-23
4. [Adafruit: micro servo SG92R](https://www.adafruit.com/product/169), accessed 2026-12-23
5. [Adafruit: micro servo MG90D](https://www.adafruit.com/product/1143), accessed 2026-12-23
6. [Adafruit: standard servo, metal gears](https://www.adafruit.com/product/1142), accessed 2026-12-23
7. [Adafruit: 16-channel PWM and servo driver, PCA9685](https://www.adafruit.com/product/815), accessed 2026-12-23
