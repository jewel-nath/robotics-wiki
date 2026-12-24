---
type: lab-tool
name: Multimeter
summary: "Which multimeter to buy for robots, what the letters CAT on it mean, why a fuse behind the current socket matters, and how to measure voltage, a short circuit and current without harm to you, the meter or the board."
tags: [safety, power-design, beginner-friendly, low-cost]
keywords: [dmm, digital-multimeter, voltmeter, ammeter, continuity, cat-ii, cat-iii, cat-iv, iec-61010, true-rms, fuse, probes, test-leads, fluke, brymen, eevblog, artech]
kind: multimeter
evidence: researched
last_verified: 2026-12-25
---

# Multimeter

It measures voltage, current and resistance, and beeps when two points are joined. It is the first measuring tool to buy: most faults of a
small robot are a wrong voltage, a missing ground or a short circuit.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Level | Take it when | Maker | Counts | Voltage limit (V) | Rated current (A) | Mass (g) | Size (mm) | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A875 Smart Digital Multimeter | Budget | you work on batteries, USB and small boards, and never open anything that is plugged into the wall | Artech | 6,000 | 600 | 10 | 200 | 141 × 77 × 35 | [$27.95](https://www.sparkfun.com/artech-smart-digital-multimeter-a875.html), 2026-12-25 | [2026-12-25](https://cdn.sparkfun.com/assets/a/f/6/3/f/A875_E-Catalgoue.pdf) | CAT II 600 V, says its data sheet. Its 10 A socket has no fuse. The shop sells it without its two AAA batteries |
| BM235, EEVblog edition | Good | you want one meter for many years, or you will now and then measure in a mains device | Brymen | 6,000 | 1,000 | 10 | 334 | 161 × 80 × 50 | [$125](https://eevblog.store/products/eevblog-bm235-multimeter), 2026-12-25 | [2026-12-25](http://www.eevblog.com/files/BM235-Manual-EEVblog.pdf) | CAT II 1000 V, CAT III 600 V, CAT IV 300 V, says its manual. Ships from Australia |
| 87V | Pro | you measure in cabinets and at motor drives as a trained person, or many people share the meter | Fluke | 6,000 | 1,000 | 10 | 624 | 201 × 98 × 52 | [$579.99](https://www.fluke.com/en-us/product/electrical-testing/digital-multimeters/fluke-87v), 2026-12-25 | [2026-12-25](https://www.fluke.com/en-us/product/electrical-testing/digital-multimeters/fluke-87v) | CAT III 1000 V, CAT IV 600 V. Shows up to 19,999 in its fine mode. Mass and size with its holster |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You measure | Take | Why |
|---|---|---|
| Batteries, USB, servos, boards | A875 | finds the kind of measurement by itself |
| The same for many years, and a mains device now and then | BM235 | CAT III 600 V, with a fuse for each current socket [1] |
| Cabinets, motor drives, a workshop with many hands | 87V | CAT III 1000 V and CAT IV 600 V [2] |

**What CAT means.** The number says where in the mains a meter may be used, because short, very high voltages are stronger near the supply:

| On the meter | For | Examples |
|---|---|---|
| CAT II | what is plugged into a socket | household devices, portable tools [3] |
| CAT III | the fixed wiring of a building | distribution panels, motors that stand in a plant [3] |
| CAT IV | where the mains comes in, and all lines outside | the electricity meter, overhead lines [3] |

- Choose by the highest category that you may ever measure in, and then by the voltage [3]. The voltage alone says little.
- No CAT on a meter, or in its manual: keep it for batteries and boards.

## Using it

1. **Look at the leads first.** Damaged insulation or bare metal: do not use them. Use the leads of the meter, or others with the same rating [1].
2. **Leads in the right sockets:** black in COM, red in V. Move the red one to a current socket only to measure current, and back at once.
3. **A short circuit** is looked for without power: battery off, then the beep between plus and minus.
4. **Voltage** is measured across a part, with the power on. Hook the black lead to ground and hold only the red one.
5. **Current** flows through the meter: open the circuit and put the meter in the gap. A robot's drive takes more than 10 A for a moment, so
   use a [current sensor](../../components/sensors/current-sensor.md) or a clamp meter there.

**Mains is not a first exercise.** Leave the inside of anything that is plugged in to somebody who has learnt it.

## Traps

- **A current socket is a short circuit.** With the red lead still in it, touching a battery sends everything through the leads. In the BM235 a
  fuse blows [1]. The 10 A socket of the A875 has none, says its data sheet [4].
- **The shop says CAT IV, the manual says at what voltage.** The BM235 is sold as "CAT IV" [5]; its manual gives CAT IV only up to 300 V, and
  CAT III up to 600 V [1]. The manual counts.
- **A blown fuse is replaced by the same type.** The maker names ceramic fuses for up to 1000 V [1]. A cheap glass fuse can burst.
- **It beeps, and the joint is bad all the same.** The A875 beeps below about 40 Ω [4]. Read the number for a power wire.
- **An empty battery in the meter** makes voltages read wrong. Change it when its sign appears.

## Sources

1. [Brymen BM235, manual of the EEVblog edition (PDF)](http://www.eevblog.com/files/BM235-Manual-EEVblog.pdf), accessed 2026-12-25
2. [Fluke: 87V Industrial Multimeter](https://www.fluke.com/en-us/product/electrical-testing/digital-multimeters/fluke-87v), accessed 2026-12-25
3. [Fluke: guide to digital multimeter safety](https://www.fluke.com/en-us/learn/blog/safety/multimeter-guide), accessed 2026-12-25
4. [Artech A875, data sheet at SparkFun (PDF)](https://cdn.sparkfun.com/assets/a/f/6/3/f/A875_E-Catalgoue.pdf), accessed 2026-12-25
5. [EEVblog store: BM235](https://eevblog.store/products/eevblog-bm235-multimeter), accessed 2026-12-25
