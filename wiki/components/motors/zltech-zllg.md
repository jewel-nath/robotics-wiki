---
type: part
name: ZLTECH ZLLG hub servo motors
summary: 5 to 8 inch rubber wheels with a brushless motor and an encoder inside, 5.5 N·m rated and 16 N·m for a moment in the 6.5 inch ZLLG65; the drive of many delivery robots, for bases of 25 to 100 kg.
tags: []
keywords: [zltech, zhongling, zllg65, zllg80, zllg55, zllg50, hub-motor, in-wheel, brushless, agv, amr, mobile-base]
kind: hub-motor
alternatives: [hoverboard-hub-motor, waveshare-ddsm115, rev-maxswerve]
evidence: researched
last_verified: 2026-12-24
---

# ZLTECH ZLLG hub servo motors

A hoverboard wheel grown up: the motor sits in the wheel, but with a real encoder, published torque and a driver made for it. Two of them
and two or four casters are the simplest base for a robot of 25 to 50 kg. [OpenAMRobot](../../robots/openamrobot.md) plans its larger base on
the 8 inch ones.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Rated torque (N·m) | Peak torque (N·m) | Rated speed (rpm) | Supply (V) | Rated current (A) | Peak current (A) | Wheel (mm) | Load on two (kg) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZLLG50-ASM200 V2.0 | 3 | 9 | 270 | 24 | 5 | 15 | 130 | 60 | 1,950 | hall, quadrature encoder | [$110](https://aifitlab.com/products/zhongling-zllg50-asm200-v2-0-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg50-asm200-v2-0-motor), a seller's figures | — |
| ZLLG65-ASM250-L V3.15 | 5.5 | 16 | 200 | 24 | 6.5 | 19 | 170 | 120 | 2,950 | hall, quadrature encoder | [$110](https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor), a seller's figures | Its encoder has 4,096 lines |
| ZLLG65-ASM250-4096 V2.0 | 6 | 18 | 160 | 24 | 6 | 18 | — | 150 | 3,750 | hall, quadrature encoder | [$120](https://aifitlab.com/products/zhongling-zllg65-asm250-4096-v2-0-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg65-asm250-4096-v2-0-motor), a seller's figures | The seller gives a 130 mm wheel, which does not fit the name |
| ZLLG80-ASM250-L V3.0 | 5.5 | 16 | 200 | 24 | 6.5 | 19 | 200 | 120 | 3,400 | hall, quadrature encoder | [$110](https://aifitlab.com/products/zhongling-zllg80-asm250-l-v3-0-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg80-asm250-l-v3-0-motor), a seller's figures | — |
| ZLLG80-ASM250-4096 V2.18 | 6 | 18 | 160 | 24 | 6 | 18 | 198 | 150 | 4,250 | hall, quadrature encoder | [$120](https://aifitlab.com/products/zhongling-zllg80-asm250-4096-v2-18-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg80-asm250-4096-v2-18-motor), a seller's figures | — |
| ZLLG55-ASM500-24V V2.18 | 8.5 | 25 | 170 | 24 | 8.5 | 25 | 140 | 300 | 4,600 | hall | [$175](https://aifitlab.com/products/zhongling-zllg55-asm500-24v-v2-18-motor), 2026-12-24 | [2026-12-24](https://aifitlab.com/products/zhongling-zllg55-asm500-24v-v2-18-motor), a seller's figures | Absolute encoder, 16 to 21 bit; polyurethane tyre |
<!-- models:end -->

## Specs

The figures and prices above are one reseller's, for the 24 V versions, read on 2026-12-24 [1]. "Load on two" is what the maker recommends
for a pair of wheels.

**What a pair pulls** (computed): two ZLLG65-L give 129 N rated and 376 N for a moment, at up to 1.8 m/s. A bigger wheel with the same
torque pulls less: the 200 mm ZLLG80-L gives 110 N.

## Using it

- **Driver:** the [ZLAC8015D](../motor-drivers/zltech-zlac8015d.md) runs two of them, over CANopen or RS485 [1][2].
- **Mounting:** the axle does not turn, and the cable leaves through it. Clamp it against turning: at peak it twists with 16 N·m.
- **Read the version, not only the name.** The same "ZLLG65" exists with 1,024 or 4,096 encoder lines and with IP54 or IP65 [1].

## Traps

- **"Electric brake" is no parking brake** [1]. With the power off the wheels roll. ZLTECH also makes versions with a real one: OpenAMRobot's
  motors end in **-B**.
- **Sources disagree on torque.** For the ZLLG65ASM250-4096 V2.0 a student team writes 8 N·m [3], a seller 6 [4]. Take the lower figure, and
  measure torque per amp on your own wheel before you rely on it.
- **Braking feeds the battery.** ZLTECH asks for a resistor above 100 rpm or with fast stops [2].

## Alternatives

- [Hoverboard hub motor](hoverboard-hub-motor.md): a third of the price and nearly the same look, but nobody publishes its torque.
- [Waveshare DDSM115](waveshare-ddsm115.md): for robots up to 10 kg.
- [REV MAXSwerve](rev-maxswerve.md): when the robot must also drive sideways.

## Sources

1. [AIFITLAB: ZHONGLING hub motors, one page a version](https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor), accessed 2026-12-24
2. [ZLAC8015D manual V1.03 and ZLTECH's motor list, kept by OpenAMRobot](https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech), accessed 2026-12-23
3. [Firmware-Team docs: hub motor and driver](https://firmware-docs.readthedocs.io/en/latest/pages/hub-motor-and-driver.html), accessed 2026-12-23
4. [AIFITLAB: ZLLG65-ASM250-4096 V2.0](https://aifitlab.com/products/zhongling-zllg65-asm250-4096-v2-0-motor), accessed 2026-12-24
