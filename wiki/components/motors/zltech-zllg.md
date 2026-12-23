---
type: part
name: ZLTECH ZLLG hub servo motors
summary: 5 to 8 inch rubber wheels with a brushless motor and a 4,096-line encoder inside, 5.5 N·m rated and 16 N·m for a moment in the 6.5 inch ZLLG65, at about $110 each; the drive of many delivery robots, for bases of 25 to 100 kg.
tags: [zltech, zhongling, zllg65, zllg80, zllg55, zllg50, hub-motor, in-wheel, brushless, agv, amr, mobile-base]
category: actuator
subcategory: hub-motor
maker: ZLTECH (Shenzhen ZhongLing)
model: ZLLG65ASM250-L
specs: {rated_torque_nm: 5.5, peak_torque_nm: 16, speed_rpm: 200, voltage_v: 24, rated_current_a: 6.5, peak_current_a: 19, mass_g: 2950, wheel_diameter_mm: 170, encoder_lines: 4096, load_kg_pair: 120}
interfaces: [hall, quadrature-encoder]
cost: {usd: 110, qty: 1, as_of: 2026-12-23, source: "https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor"}
where_to_buy:
  - {seller: AIFITLAB, url: "https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor", as_of: 2026-12-23}
datasheet: "https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech"
alternatives: [hoverboard-hub-motor, waveshare-ddsm115, rev-maxswerve]
evidence: researched
last_verified: 2026-12-23
---

# ZLTECH ZLLG hub servo motors

A hoverboard wheel grown up: the motor sits in the wheel, but with a real encoder, published torque and a driver made for it. Two of them
and two or four casters are the simplest base for a robot of 25 to 50 kg. [OpenAMRobot](../../robots/openamrobot.md) plans its larger base on
the 8 inch ones.

## Specs

One 24 V reseller's list, read on 2026-12-23 [1]. "Pair" is the load the maker recommends for two wheels.

| Motor | Wheel | Rated / peak torque | Rated speed | Current, rated / peak | Mass | Pair | Price |
|---|---|---|---|---|---|---|---|
| ZLLG50-ASM200 V2.0 | 130 mm | 3 / 9 N·m | 270 rpm | 5 / 15 A | 1.95 kg | 60 kg | $110 |
| **ZLLG65-ASM250-L V3.15** | 170 mm | 5.5 / 16 N·m | 200 rpm | 6.5 / 19 A | 2.95 kg | 120 kg | $110 |
| ZLLG80-ASM250-L V3.0 | 200 mm | 5.5 / 16 N·m | 200 rpm | 6.5 / 19 A | 3.4 kg | 120 kg | $110 |
| ZLLG80-ASM250-4096 V2.18 | 198 mm | 6 / 18 N·m | 160 rpm | 6 / 18 A | 4.25 kg | 150 kg | $120 |
| ZLLG55-ASM500-24V V2.18 | 140 mm | 8.5 / 25 N·m | 170 rpm | 8.5 / 25 A | 4.6 kg | 300 kg | $175 |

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

1. [AIFITLAB: ZHONGLING hub motors, one page a version](https://aifitlab.com/products/zhongling-zllg65-asm250-l-v3-15-motor), accessed 2026-12-23
2. [ZLAC8015D manual V1.03 and ZLTECH's motor list, kept by OpenAMRobot](https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech), accessed 2026-12-23
3. [Firmware-Team docs: hub motor and driver](https://firmware-docs.readthedocs.io/en/latest/pages/hub-motor-and-driver.html), accessed 2026-12-23
4. [AIFITLAB: ZLLG65-ASM250-4096 V2.0](https://aifitlab.com/products/zhongling-zllg65-asm250-4096-v2-0-motor), accessed 2026-12-23
