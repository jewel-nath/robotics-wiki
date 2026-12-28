---
type: part
name: Power plugs and wire
summary: "The plugs between battery, fuse box and motors: XT30, XT60 or Powerpole, what each carries, which half goes on the battery so that nothing can short, and the wire that fits."
tags: [power-design]
keywords: [xt30, xt60, xt90, powerpole, anderson, sb50, connector, plug, silicone-wire, awg, 12awg, 16awg, crimp, solder, barrel-plug, ec5, deans, jst-ph, ph2.0, bt2.0, a30, 1s, whoop]
kind: connector-wire
alternatives: [fuse]
evidence: researched
last_verified: 2026-12-28
---

# Power plugs and wire

A plug that cannot be put in the wrong way round is the cheapest protection a robot has. Take one family for the whole robot.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Voltage limit (V) | Rated current (A) | Peak current (A) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| XT30 connectors, 5 pairs (3803-0102-0005) | goBILDA | — | 30 | 65 | — | XT30 | [$4.99](https://www.gobilda.com/xt30-connector-pack-fh-mc-x-5-mh-fc-x-5/), 2026-12-24 | [2026-12-24](https://www.gobilda.com/xt30-connector-pack-fh-mc-x-5-mh-fc-x-5/) | The shop's figures. Its solder cups take wire up to 16 AWG, which carries less than 30 A |
| XT60 | Amass | 80 | 35 | — | — | XT60 | [$2.50](https://www.sparkfun.com/xt60-connectors-male-female-pair.html), 2026-12-24 | [2026-12-24](https://www.china-amass.net/uploads/57.XT60-F-SPEC-2025V0.pdf) | 35 A with 12 AWG wire. Its maker counts 100 matings. The price is for one pair |
| Powerpole PP45, 10 sets | Anderson Power | — | 45 | — | — | powerpole | [$19.99](https://powerwerx.com/anderson-powerpole-connectors-45amp-unassembled), 2026-12-24 | [2026-12-24](https://powerwerx.com/anderson-powerpole-connectors-45amp-unassembled), a seller's figures | For 10 AWG wire. 10 sets make 5 pairs. The 15 A and 30 A contacts fit the same housing |
| 12AWG silicone wire, 3 m | goBILDA | — | — | — | — | — | [$18.99](https://www.gobilda.com/12awg-premium-silicone-jacket-wire-3m-length/), 2026-12-24 | [2026-12-24](https://www.gobilda.com/12awg-premium-silicone-jacket-wire-3m-length/) | Its maker names no highest current |
| Breakout cable for N20 encoder motors | Maker's Pet | — | — | — | — | — | [$1.49](https://makerspet.com/product/breakout-cable-for-n20-encoder-motors/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/breakout-cable-for-n20-encoder-motors/) | JST ZH with 6 pins, 15 cm, 26 AWG, open ends |
| Breakout cable for the LD14P, 10 cm | Maker's Pet | — | — | — | — | — | [$1.49](https://makerspet.com/product/breakout-cable-for-ldrobot-ld14p-lidar/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/breakout-cable-for-ldrobot-ld14p-lidar/) | JST GH with 4 pins to single sockets of 2.54 mm. The one of 20 cm costs more |
| JST XH2.54 header, 2 pins, 5 pieces (CON-20) | ProtoSupplies | — | 3 | — | 7.4 × 5.75 × 7 | — | [$0.59](https://protosupplies.com/product/jst-xh2-54-2-pin-male-connector/), 2026-12-25 | [2026-12-25](https://protosupplies.com/product/jst-xh2-54-2-pin-male-connector/) | A copy of the JST part, says the shop. Which pin is plus is not fixed: measure at the battery |
| BT2.0 connectors, 5 pairs | BETAFPV | — | 9 | 15 | 6 × 4.2 × 10.5 | bt2.0 | [$4.99](https://betafpv.com/products/bt2-0-connectors-10pcs), 2026-12-28 | [2026-12-28](https://betafpv.com/products/bt2-0-connectors-10pcs) | The size is that of the male half |
| PH series, 2.0 mm, 2 pins | JST | 100 | 2 | — | — | JST PH | — | [2026-12-28](https://cdn.sparkfun.com/assets/0/e/f/7/2/ePH.pdf) | With 24 AWG wire |
<!-- models:end -->

## Which one

| Current all day | Take | Seen in |
|---|---|---|
| up to 2 A, one cell | JST PH 2.0, the small white plug | most gadgets with one flat cell |
| up to 9 A, one cell | BT2.0: [below](#one-cell-plugs) | small drones |
| up to about 15 A | XT30: small, soldered | [Upkie](../../robots/upkie.md), [MicroBan](../../robots/microban.md), the [JPL rover](../../robots/jpl-open-source-rover.md) |
| up to about 35 A | XT60: the same, larger | many model-car and drone packs |
| up to 45 A, or if you would rather crimp | Powerpole PP45 on 10 AWG wire | Bioenno's batteries |
| more | screw terminals with crimped lugs | large LiFePO4 boxes |

**Wire:** the table for amps and gauge is in [step 5 of the guide](../../guides/size-the-power-and-the-emergency-stop.md#5-wires). Silicone wire stays soft
where a cable moves. The [calculator for wire and fuse](../../concepts/wire-voltage-drop-and-fuse.md) counts length, bundle and heat too.

## Using it

Lines without a source number are the wiki's own advice.

- **The half with covered contacts goes on the battery,** the bare pins on the robot. The makers of [ToddlerBot](../../robots/toddlerbot.md) ask for it, so that a loose
  battery lead cannot short [1].
- **Solder an XT plug with its other half put in.** It keeps the pins straight when the plastic gets soft.
- **Powerpole: one row, red and black always the same way round.** The 15, 30 and 45 A contacts fit one housing and mate with each other [2]. The
  tool for them costs more than the plugs.
- **Take the strain off.** The cable is held beside the plug, not by the solder.

## One-cell plugs

| Plug | Made for | Resistance |
|---|---|---|
| JST PH 2.0 | 2 A with 24 AWG [5]. Drone makers print 4.5 A [6] | at most 10 mΩ for each contact when new, 20 aged [5] |
| BT2.0 | 9 A, 15 A for a moment (maker) [6] | — |
| A30 | 15 A [7] | 1.6 mΩ, says a shop [7] |

One tester drew 4 A for ten seconds: the cell with PH2.0 stood at 3.84 V, the one with BT2.0 at 3.92 V [8]. If the cells were alike, the PH2.0 costs 20 mΩ more (computed). At 8 A that is 0.16 V and 1.3 W in the plug.
**Read plus and minus with a meter before the first contact:** two makers can wire the same plug the other way round.

## Traps

- **The number in the name is not the current.** Amass itself gives 35 A for the XT60 with 12 AWG wire [3].
- **They wear out.** Amass counts 100 matings for the XT60 [3]. For a pack that is changed every day take Powerpole.
- **The wire is often the weak part.** The solder cups of an XT30 take 16 AWG at most [4], and in the guide's table that carries 22 A in free air, half in a
  bundle.
- **Barrel plugs** have no lock, two sizes look the same (5.5 x 2.1 and 5.5 x 2.5 mm), and they are for a few amps. Never for motors.

## Alternatives

- [Fuses and fuse boxes](fuse.md): the PD-5F brings Powerpole plugs and fuses together.
- **Lever connectors** share out small currents without solder, as [LeKiwi](../../robots/lekiwi.md) does. Read their rating.

## Sources

1. [ToddlerBot docs: DIY battery assembly](https://hshi74.github.io/toddlerbot/features/03_diy_battery.html), accessed 2026-12-24
2. [Powerwerx: 45 A Powerpole, what a set is and which wire fits](https://powerwerx.com/anderson-powerpole-connectors-45amp-unassembled), accessed 2026-12-24
3. [Amass: XT60-F specification, 2025](https://www.china-amass.net/uploads/57.XT60-F-SPEC-2025V0.pdf), accessed 2026-12-24
4. [goBILDA: XT30 connector pack](https://www.gobilda.com/xt30-connector-pack-fh-mc-x-5-mh-fc-x-5/), accessed 2026-12-24
5. [JST: PH connector, data sheet at SparkFun](https://cdn.sparkfun.com/assets/0/e/f/7/2/ePH.pdf), accessed 2026-12-28
6. [BETAFPV: BT2.0 connectors](https://betafpv.com/products/bt2-0-connectors-10pcs), accessed 2026-12-28
7. [DroneTrest: plugs of whoop batteries](https://www.dronetrest.com/t/overview-of-whoop-battery-connectors-explained/11339), accessed 2026-12-28
8. [Oscar Liang: PH2.0 against BT2.0 at 4 A](https://oscarliang.com/betafpv-meteor65-bt2/), accessed 2026-12-28
