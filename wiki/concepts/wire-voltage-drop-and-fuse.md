---
type: concept
name: Wire, voltage drop and fuse
summary: The fuse for a branch of a battery robot and the thinnest wire that the fuse still protects, in AWG and mm², with the voltage that gets lost on the way; with a calculator for up to 60 V direct current.
tags: [power-design, safety]
keywords: [wire, cable, awg, mm2, wire-gauge, fuse, ampacity, voltage-drop, current, derating, bundle, cable-chain, copper, short-circuit, fire, calculator]
area: power
calculator: tools/calc/wire_and_fuse.py
prerequisites: [battery-run-time-and-peak-current]
related: [size-the-power-and-the-emergency-stop, fuse, power-connector]
evidence: researched
last_verified: 2026-12-25
---

# Wire, voltage drop and fuse

**A fuse protects the wire.** Not the motor, not the driver, not you. It must blow before the wire's plastic melts, so fuse and wire are chosen together.

This page is for batteries up to 60 V direct current. **For anything that is plugged into the wall ask an electrician.** The result helps to choose; a person who
knows the robot checks it before the battery is connected.

## The idea

Two things can go wrong. A thin wire **gets hot**: how much current it bears depends on its size, on the air round it, and on the wires beside it. A long wire **loses voltage**: the
motor is weak, and a computer restarts. The first rules short wires, the second long ones and low voltages.

The order is fixed: current, then fuse, then wire. The fuse is larger than the current, or it blows for nothing. The wire carries more than the fuse, or it burns first.

## The math

| Symbol | Is | Unit |
|---|---|---|
| I | the most that flows for longer than a few seconds | A |
| L | length of the cable, one way | m |
| A | cross-section of the copper | mm² |
| ρ | resistance of copper: 0.0172 at 20 °C [1], 0.0206 at 70 °C (computed with 0.393 % for each degree [1]) | Ω·mm²/m |
| t | air round the wire | °C |
| n | loaded pairs in one bundle | |

```text
fuse                    = next size above 1.25 · I
what the wire carries   = table(A, place) · √((70 − t) / 30) / √n
                          and never more than the table
must hold               : I < fuse ≤ what the wire carries
lost voltage (V)        = 2 · L · ρ / A · I
area of a gauge (mm²)   = π/4 · (0.127 · 92^((36 − AWG) / 39))²
```

**The table** is that of IEC 60204-1, the standard for the electrics of machines: copper with PVC insulation, for good at 70 °C, in air of 40 °C, three loaded wires in a tube or closed channel (method B1) or
one cable in free air (method E) [2][3]. Where the editions of 1997 and 2016 differ, the lower figure counts. For wire below 0.75 mm², which the standard names only for signals, the
calculator takes the careful half of a [common table for thin wire](../guides/size-the-power-and-the-emergency-stop.md#5-wires). The square root for warm air gives the standard's own factors, 0.91 at 45 °C and 0.58
at 60 °C [3]. The one for bundles is ours: n wires that cool like one.

## Worked example

The arm of the 35 kg robot in [our guide on power](../guides/size-the-power-and-the-emergency-stop.md#10-a-worked-example) takes 12 A at worst, through 1 m of cable inside the body, from a pack that is empty at
22.4 V:

```bash
python tools/calc/wire_and_fuse.py --current 12 --length 1 --voltage 22.4
```

```text
current       12 A
length        1 m
voltage       22.4 V
voltage drop  3 %  (assumed)
place         closed  (assumed)
circuits      1  (assumed)
air           40 °C  (assumed)

fuse          15 A
wire          14 AWG
metric wire   2.5 mm²
wire carries  16.4 A
lost voltage  0.238 V
lost share    1.06 %
wire heat     2.86 W
```

**A 15 A fuse and 14 AWG,** as the guide says. Put four such pairs in one bundle, `--circuits 4`, and each needs 8 AWG: keep them apart.

At 12 V the length decides. 5 A over 3 m needs 14 AWG too, though 18 AWG would bear the heat.

## In practice

- **The fuse sits at the battery's end,** within a few centimetres. What lies before it is not protected. [Which fuse](../components/power/fuse.md) must also fit the voltage and be able to break the short circuit of the pack.
- **A blade fuse is slow.** At 1.35 times its number it may take ten minutes, at twice the number five seconds [4]. That is why the wire must carry more than the fuse, and why the fuse saves no
  electronics.
- **Warm air weakens fuses too.** A fuse in a hot box blows earlier than printed.
- **Silicone wire** bears more heat than PVC. The calculator gives no credit for it, because the plug and the wire beside it do not bear more.
- **Count the copper on the circuit board too.** A track 0.3 mm wide has 1.6 mΩ for each millimetre on an outer layer of 35 µm, and 3.8 on an inner one of 15 µm (computed with the ρ above). 40 mm of it, there and back, can lose more than the battery's plug.
- **Check it:** after ten minutes at full load the wire may be warm in your hand, never hot. Feel the plugs too; a bad crimp is worse than a thin wire.

**What the sum leaves out:** the surge when a motor starts or capacitors fill, how much a short circuit of your pack gives, the plugs and crimps, a wire wound up on a reel, copper-clad aluminium sold as copper, moving cables that break
strand by strand, and every rule for mains, vehicles or products for sale.

## Common mistakes

- **A larger fuse because the old one blew.** Now the wire is the fuse. Look for the fault.
- **One way counted.** The current also comes back: 1 m of cable is 2 m of copper.
- **A thin branch behind a thick fuse.** Each step down to a thinner wire needs a fuse of its own.
- **AWG read the wrong way.** A smaller number is a thicker wire; three numbers less is twice the copper.

## Sources

1. [U.S. National Bureau of Standards: Copper Wire Tables, handbook 100](https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf), accessed 2026-12-25
2. [IDEC for the Japan Machinery Federation: IEC 60204-1:2016, with its table 6](https://www.jmf.or.jp/jmf/wp-content/uploads/2024/04/IEC-60204-1_2016.pdf), accessed 2026-12-25
3. [Siemens: catalogue NC Z, currents and factors for warm air by IEC 60204-1:1997](http://www.setams-sa.com.ar/manualessiemens/manuales_catalogos_siemens/NCZ_01.03_Ing.pdf), accessed 2026-12-25
4. [Littelfuse: ATO blade fuses, times to open, at Farnell](https://www.farnell.com/datasheets/47240.pdf), accessed 2026-12-25
