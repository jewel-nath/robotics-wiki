---
type: part
name: Motors for small drones
summary: "Coreless brushed motors (716, 720, 8520) and small brushless ones (0802 to 1102) for drones under 100 g on one lithium cell: thrust measured at the voltage that is left in flight, the one transistor that a brushed motor needs, and why the size in the name does not fix the thrust."
tags: [flight-control, low-cost]
keywords: [coreless-motor, brushed-motor, whoop, tiny-whoop, 716, 720, 8520, 615, 0702, 0802, 08028, 1002, 1102, thrust, propeller, grams-per-watt, mosfet, irlml6344, ao3400a, si2302, schottky, pwm-frequency, esc, bluejay, am32, dshot, 1s, quadcopter]
kind: [coreless-motor, bldc-motor]
alternatives: [dc-gear-motor]
evidence: researched
last_verified: 2026-12-28
---

# Motors for small drones

Two families turn the propellers of a drone under 100 g. **Coreless brushed motors** are named by diameter and length: a 716 is 7 mm thick and 16 mm long. **Small brushless ones** are named by their stator: an 0802 has one of 8 x 2 mm. Both run from
one lithium cell. Which one your drone needs is worked out in [the guide](../../guides/choose-parts-for-a-small-indoor-drone.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Coreless motor**

| Model | Maker | Supply (V) | Rated current (A) | Peak current (A) | Speed constant (rpm/V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 mm DC motor (7 x 16 mm, called 716) | Bitcraze | 4.2 | 1 | — | 14,000 | 2.7 | Ø7 × 16 | — | [$4](https://store.bitcraze.io/products/7-mm-dc-motor), 2026-12-28 | [2026-12-28](https://store.bitcraze.io/products/7-mm-dc-motor) | Shaft 0.8 mm, so the propeller needs a hole of 0.8 mm |
| 7 x 20 mm DC motor, pack of 4 (thrust upgrade) | Bitcraze | 3.4 | — | 2.6 | 13,000 | 3.6 | Ø7 × 20 | — | [$15](https://store.bitcraze.io/products/4-x-7x20-mm-dc-motor-pack-for-crazyflie-2-x-thrust-upgrade), 2026-12-28 | [2026-12-28](https://store.bitcraze.io/products/4-x-7x20-mm-dc-motor-pack-for-crazyflie-2-x-thrust-upgrade) | The price is for four. Shaft 1 mm. 0.75 Ω |

**BLDC motor**

| Model | Maker | Supply (V) | Peak current (A) | Speed constant (rpm/V) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| 08028-10000KV brushless motor | Bitcraze | 4.2 | 1.8 | 10,000 | 2.4 | — | [$20](https://store.bitcraze.io/products/crazyflie-2-1-brushless-08028-10000kv-brushless-motor), 2026-12-28 | [2026-12-28](https://www.bitcraze.io/?p=13220) | 30 g of thrust at 4 V with a 55 mm propeller. Shaft 1 mm. Needs a speed controller |
| 08028 12000KV brushless motors, pack of 4 | BETAFPV | — | — | 12,000 | 2.3 | — | [$22](https://betafpv.com/products/08028-12000kv-brushless-motors), 2026-12-28 | [2026-12-28](https://betafpv.com/products/08028-12000kv-brushless-motors) | The price is for four, reduced from $39.99. Sold out on 2026-12-28. Its maker gives no thrust |
<!-- models:end -->

## Thrust, measured

**Compare thrust at the voltage that is left in flight, not at 4.2 V.** Four motors at full power pull one cell down to 3.0 to 3.5 V.

| Motor | Propeller | At | Thrust of one | Current | Who measured |
|---|---|---|---|---|---|
| 716 | 45 mm, 2 blades | 3.30 V, 94 % power | 14.5 g | 1.05 A | Bitcraze, 2015: a quarter of four motors, electronics taken off [1] |
| 716 | 31 mm, 4 blades, in a duct | 4.17 V, 90 % | 18.2 g | 1.43 A | bench of a StampFly, 2026 [2] |
| 8520, no name | 55 mm | 3.5 V; 4.2 V | 25.5 g; 34.5 g | 1.6 A; 2.1 A | Not Black Magic, read off its plots [3] |
| 8520, T-Power | 55 mm | 3.5 V; 4.2 V | 35.3 g; 48.2 g | 2.3 A; 3.3 A | the same [3] |
| 0802, 23,000 KV | 2 blades | 3.3 V, sagging cell | 25.4 g | 3.4 A | thruststand_test, 2023 [4] |
| 1102, 22,000 KV | 65 mm, 2 blades | 3.35 V, sagging cell | 37.4 g | 5.0 A | the same [4] |
| 08028, 10,000 KV | 55 mm | 4 V | 30 g | 1.8 A | its maker [5] |

- **"8520" is a size, not a motor.** Two makes on the same bench and propeller differ by 38 % at 3.5 V (computed from the table). Put one on a scale before you draw a drone round it.
- **A larger propeller can be too large.** The no-name 8520 lifted more grams for each watt with 55 mm than with 75 mm [3].
- **Racing motors are no better in a hover.** Bitcraze puts usual racing sets at 2 g/W [5]; the 716 with 45 mm gave 4.2 in the table above (computed). A brushless motor wound for slow, large propellers, the 08028, reaches 5 by its maker [5].
- **Tables of makers can be copies.** Flywoo's ROBO 1002 and RCinPower's GTS V3 1002 are listed with the same ten rows, although they are different motors [6][7].

## One transistor for a brushed motor

A propeller turns one way only, so a brushed motor needs one N-channel MOSFET between motor and ground, and no H-bridge.

| Part | Value | Why |
|---|---|---|
| Resistor from gate to ground | 10 kΩ | keeps the motor off while the controller starts and its pins float |
| Resistor in the gate line | 47 to 220 Ω | the Crazyflie has 47 [8], SparrowFlight 220 [9] |
| Diode across the motor | a Schottky, such as BAT54 or B5819W | takes over the motor's current when the transistor opens; both drones have one [8][9] |
| Capacitors at each motor | 100 nF and 10 µF | keeps the pulses off the supply [9] |

- **Choose the MOSFET by its resistance at 2.5 V,** because the pin gives 3.3 V and less when the cell sags: IRLML6344 at most 37 mΩ, AO3400A 48 mΩ, Si2302DDS 75 mΩ [10][11][12].
- **Look for pull-ups on what you plug in.** The camera board of a [XIAO Sense](../microcontrollers/seeed-xiao.md) pulls one pin up with 4.7 kΩ. Against 10 kΩ to ground that leaves 2.2 V at the gate (computed), and the motor runs. SparrowFlight took 1 kΩ there [9].
- **Keep motors off the pins that a chip reads at its start:** GPIO 12 and 15 on the ESP32, 0, 3, 45 and 46 on the S3. On the C3 a pull-down on 8 or 9 even stops the chip from starting [18].
- **These motors want fast switching.** One 716 has 0.59 Ω and 0.79 µH [13], so its current dies away in microseconds. Computed for its hover point at 4.28 V: 3.5 W from the battery at 15 kHz, 2.9 W at 150 kHz, 2.7 W at 328 kHz, the rate of the Crazyflie. **Nobody was found who
  measured this on a brushed drone.**
- **A blocked propeller is the hard case.** A 716 then takes about 6.7 A (computed: 4.2 V over 0.63 Ω), more than a small transistor bears for long. Let the program stop a motor that is commanded and does not lift.

## A speed controller for a brushless one

- **On one cell no gate driver is needed.** Small EFM8 chips switch three pairs of MOSFETs straight from their pins; the Crazyflie 2.1 Brushless flies so [14]. OpenAIO-Whoop has whole KiCad files of such a board under CERN-OHL-S; its page says that it is not a release for
  manufacture, and no proof of a flight was found [15].
- **Firmware:** [Bluejay](https://github.com/bird-sanctuary/bluejay) for EFM8 chips and [AM32](https://github.com/am32-firmware/AM32) for ARM chips, both GPL-3.0. They stay programs of their own in chips of their own.
- **An ESP32-S3 cannot do it for four motors.** It has six complementary pairs of outputs, enough for two three-phase motors [16]. It can send the digital signal DShot to four controllers, one from each of its four RMT channels [16].

## Traps

- **A motor for 6 V looks the same.** Flix's author fitted such ones by mistake: the drone was weak and flew for the first 20 to 30 seconds only [17]. Its page now asks for exactly 3.7 V, not for "3.7 to 6 V" [19].
- **Brushed motors wear out.** Users report tens of hours, and Ryze is quoted with more than 40 for its Tello; no controlled test was found. So use plugs, and keep spares.
- **A loose motor spoils the measured attitude.** Flix's cure is a small piece of tape in its seat [20].
- **Its magnet disturbs a compass** beside it.

## Alternatives

- [DC gear motors](dc-gear-motor.md) for wheels, [DC motor drivers](../motor-drivers/dc-motor-driver.md) when a motor must turn both ways.
- Drones that carry a computer need motors on 2 to 6 cells: [Holybro X500 V2](../../robots/holybro-x500-v2.md).

## Sources

1. [Bitcraze: PWM to thrust, table of 2015](https://www.bitcraze.io/documentation/repository/crazyflie-firmware/master/functional-areas/pwm-to-thrust/), accessed 2026-12-28
2. [stampfly-motor-autotest: bench of one motor](https://github.com/kouhei1970/stampfly-motor-autotest), accessed 2026-12-28
3. [Not Black Magic: motor test stand](https://notblackmagic.com/projects/motor-test-stand/), accessed 2026-12-28
4. [diegosdantonio: thruststand_test, raw tables](https://github.com/diegosdantonio/thruststand_test), accessed 2026-12-28
5. [Bitcraze: the brushless motor of the Crazyflie](https://www.bitcraze.io/?p=13220), accessed 2026-12-28. It writes "5 W/g" where grams for each watt are meant
6. [fpv-db: Flywoo ROBO 1002](https://fpv-db.com/motors/flywoo-robo-1002/), accessed 2026-12-28
7. [fpv-db: RCinPower GTS V3 1002](https://fpv-db.com/motors/rcinpower-gts-v3-1002/), accessed 2026-12-28
8. [Bitcraze: Crazyflie 2.1, schematic rev. B](https://www.bitcraze.io/documentation/hardware/crazyflie_2_1/crazyflie_2.1_schematics_rev.b.pdf), accessed 2026-12-28
9. [SparrowFlight: flight controller, README and schematic](https://github.com/lileetung/SparrowFlight/tree/cf2ccd0670f4630827e3ad017ca45280a8501a91/hardware/flight-controller), accessed 2026-12-28
10. [Infineon: IRLML6344 data sheet](https://www.infineon.com/dgdl/irlml6344pbf.pdf?fileId=5546d462533600a401535668c9822638), accessed 2026-12-28
11. [Alpha & Omega: AO3400A data sheet](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf), accessed 2026-12-28
12. [Vishay: Si2302DDS data sheet](https://www.vishay.com/docs/63653/si2302dds.pdf), accessed 2026-12-28
13. [StampFly Ecosystem: resistance and inductance of its motor](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/blob/527d736ca04ba65fb7afea937fea37074400c05b/analysis/scripts/ct_cq_bench_20261015/rout/README.md), accessed 2026-12-28
14. [Bitcraze: Crazyflie 2.1 Brushless, schematic rev. G](https://www.bitcraze.io/documentation/hardware/crazyflie_2_1_brushless/cf2.1_bl_schematics_Rev.G.pdf), accessed 2026-12-28
15. [OpenAIO-Whoop repository](https://github.com/OpenDrone-hw/OpenAIO-Whoop), accessed 2026-12-28
16. [ESP32-S3 Series Datasheet v2.2](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf), accessed 2026-12-28
17. [Oleg Kalachev: how Flix was made, on Habr](https://habr.com/en/articles/814127/), accessed 2026-12-28
18. [Sprig-Drone: README, a Flix on one board with an ESP32-C3](https://github.com/Frapais/Sprig-Drone), accessed 2026-12-28
19. [Flix: README, parts list](https://github.com/okalachev/flix), accessed 2026-12-28
20. [Flix: assembly guide, motors](https://github.com/okalachev/flix/blob/master/docs/assembly.md), accessed 2026-12-28
