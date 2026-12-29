---
type: part
name: Batteries
summary: "Which battery a robot should carry, from one flat cell to a 24 V box: ready packs with protection first, bare cells last, with the rules for charging, storing, a damaged pack and the plane, each from an official body or a maker."
tags: [power-design, safety]
keywords: [battery, lipo, li-ion, lifepo4, lfp, nimh, 18650, 21700, battery-pack, power-bank, power-station, power-tool-battery, 3s, 4s, 8s, 12v, 24v, molicel, murata, vtc6, bioenno, litime, ryobi, dewalt, anker, solix, talentcell, gens-ace, charger, charging, storage, flight, air-transport, 1s, lihv, whoop, drone, internal-resistance, c-rating, swollen]
kind: [battery, power-supply]
alternatives: [bms]
evidence: researched
last_verified: 2026-12-28
---

# Batteries

A robot needs a pack that gives its peak current, fits its voltage and switches itself off in time. How large it must be is worked out in
[Size the power and the emergency stop](../../guides/size-the-power-and-the-emergency-stop.md), and a [calculator](../../concepts/battery-run-time-and-peak-current.md) gives hours and
peak current. This page helps to choose the thing itself.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Battery**

| Model | Maker | Voltage (V) | Capacity (Ah) | Energy (Wh) | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lithium ion battery 3.7 V 2000 mAh (2011) | Adafruit | 3.7 | 2 | — | — | — | 34 | 60 × 36 × 7 | JST PH | [$12.50](https://www.adafruit.com/product/2011), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/2011) | Out of stock on 2026-12-24. Adafruit suggests charging with 100 to 500 mA |
| LB-012 | ROBOTIS | 11.1 | 1.8 | — | 9 | — | 106 | 88 × 35 × 26 | — | [$68.54](https://robotis.us/products/lipo-battery-11-1v-1800mah-lb-012), 2026-12-24 | [2026-12-24](https://robotis.us/products/lipo-battery-11-1v-1800mah-lb-012) | Rated 5C, which is 9 A (computed). ROBOTIS sells its charger LBC-010 for it |
| 3S 5300 mAh 60C hardcase, EC5 (GEA53003S60E5) | Gens ace | 11.1 | 5.3 | — | — | — | — | — | EC5 | [$72.09](https://www.horizonhobby.com/product/11.1v-5300mah-3s-60c-hardcase-lipo-battery-ec5/GEA53003S60E5.html), 2026-12-24 | [2026-12-24](https://www.horizonhobby.com/product/11.1v-5300mah-3s-60c-hardcase-lipo-battery-ec5/GEA53003S60E5.html), a seller's figures | The seller's page names no protection inside, so treat it as a pack without one |
| YB1206000 | TalentCell | 11.1 | 6 | — | 3 | — | 370 | — | barrel plug | — | [2026-12-24](https://talentcell.com/lithium-ion-battery/12v/yb1206000.html) | Gives 12.6 V full and 9 V empty. Its maker names no price and sends buyers to Amazon |
| 12V NiMH nested battery, 3000 mAh (3100-0012-0020) | goBILDA | 12 | 3 | — | — | — | 597 | — | XT30 | [$64.99](https://www.gobilda.com/12v-nimh-nested-battery-3000mah-mh-fc-xt30-connector/), 2026-12-24 | [2026-12-24](https://www.gobilda.com/12v-nimh-nested-battery-3000mah-mh-fc-xt30-connector/) | 20 A mini blade fuse in its lead. Needs a charger for NiMH |
| BLF-1220AS | Bioenno Power | 12 | 20 | — | 30 | 40 | 2,600 | 182 × 77 × 171 | powerpole | [$204.99](https://www.bioennopower.com/products/12v-20ah-lfp-battery-abs-blf-1220as), 2026-12-24 | [2026-12-24](https://www.bioennopower.com/products/12v-20ah-lfp-battery-abs-blf-1220as) | Protection inside. The peak is for 5 s |
| BLF-2420AS | Bioenno Power | 24 | 20 | — | 20 | 40 | 5,300 | 224 × 120 × 176 | screw terminal | [$359.99](https://www.bioennopower.com/products/copy-of-24v-20ah-lfp-battery-pvc-blf-2420as), 2026-12-24 | [2026-12-24](https://www.bioennopower.com/products/copy-of-24v-20ah-lfp-battery-pvc-blf-2420as) | Protection inside. The peak is for 5 s. The price is without a charger |
| 24V 100Ah | LiTime | 24 | 100 | 2,560 | 100 | — | 20,800 | 532 × 207 × 216 | screw terminal | [$519.99](https://www.litime.com/products/litime-24v-100ah-lifepo4-lithium-battery), 2026-12-24 | [2026-12-24](https://www.litime.com/products/litime-24v-100ah-lifepo4-lithium-battery) | Its maker says that it is not for loads with a high current at the start, such as engines. Mass and size are turned from pounds and inches |
| 18V ONE+ 4Ah (PBP005) | RYOBI | 18 | 4 | — | — | — | — | — | tool rail | [$99](https://www.ryobitools.com/products/33287195121), 2026-12-24 | [2026-12-24](https://www.ryobitools.com/products/33287195121) | Its maker names no highest current. Upkie runs on a pack of this kind |
| 15 Power Bank SE, 20000 mAh (PB200) | CUKTECH | 14.4 | — | 72 | — | — | — | — | USB C, USB | — | [2026-12-24](https://cuktech.com/collections/frontpage/products/cuktech-15se-power-bank-20000mah-85w-max) | By USB-C it gives 5 V 3 A and up to 20 V 3.25 A, and more only in a quick mode of its own. Its maker names no price |
| SOLIX C300 DC | Anker | — | — | 288 | — | — | 2,800 | 124 × 119 × 201 | USB C, USB, car socket | — | [2026-12-24](https://www.ankersolix.com/products/c300-dc) | 300 W for all outlets together. Sold out at its maker on 2026-12-24. LiFePO4 cells. Mass and size are turned from pounds and inches |
| INR-18650-P28A | Molicel | 3.6 | 2.8 | — | 35 | — | 46 | Ø18.6 × 65.2 | — | [$7.70](https://www.batteryjunction.com/products/molicel-inr18650-p28a), 2026-12-24 | [2026-12-24](https://www.molicel.com/product/inr-18650-p28a/) | A bare cell without protection. The shop named a wait until 4 January |
| VTC6 | Murata | 3.6-3.7 | 3 | — | 15 | — | — | — | — | [$13.14](https://www.batteryjunction.com/products/sony-vtc6-18650-3000-flat), 2026-12-24 | [2026-12-24](https://www.batteryjunction.com/products/sony-vtc6-18650-3000-flat), a seller's figures | A bare cell without protection |
| INR-21700-P45B | Molicel | 3.6 | 4.5 | — | 45 | — | 69 | Ø21.6 × 70.2 | — | [$8.75](https://www.batteryjunction.com/products/molicel-inr21700-p45b), 2026-12-24 | [2026-12-24](https://www.molicel.com/product/inr-21700-p45b/) | A bare cell without protection. The shop named a wait until 15 February |
| 3x2 AA battery holder | Maker's Pet | 9 | — | — | — | — | 15 | 58 × 47.5 × 28.5 | — | [$3.50](https://makerspet.com/product/3x2-aa-battery-holder/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/3x2-aa-battery-holder/) | The cells are not in it, and the mass is without them. Open wires of 26 AWG: look twice which one is plus |
| 14500 7.4 V 800 mAh Li-ion battery (PC003) | Bambu Lab | 7.4 | 0.8 | — | 3 | — | 50 | — | — | [$4.59](https://us.store.bambulab.com/products/14500-7-4v-800mah-li-ion-battery-1pcs), 2026-12-25 | [2026-12-25](https://us.store.bambulab.com/products/14500-7-4v-800mah-li-ion-battery-1pcs) | It switches off below 5.8 V. Charge with 0.16 A as a rule and 0.8 A at most. Plug XH2.54 with 2 pins |
| BT2.0 550 mAh 1S battery, pack of 4 | BETAFPV | 3.8 | 0.55 | — | 22 | 44 | 14 | 69.5 × 16.2 × 6.5 | bt2.0 | [$15.99](https://betafpv.com/products/bt2-0-550mah-1s-battery-4pcs), 2026-12-28 | [2026-12-28](https://betafpv.com/products/bt2-0-550mah-1s-battery-4pcs) | The price is for four. The currents are the label's 40C and 80C. No protection inside. Full at 4.35 V, which only a charger for LiHV reaches |

**Power supply**

| Model | Maker | Supply (V) | Output (V) | Rated current (A) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| 7.4 V lithium battery charger, XH2.54 (XB003) | Bambu Lab | 5 | 7.4 | 0.5 | USB | [$5.49](https://us.store.bambulab.com/products/7-4v-lithium-battery-charger-with-xh2-54-connector-1pcs), 2026-12-25 | [2026-12-25](https://us.store.bambulab.com/products/7-4v-lithium-battery-charger-with-xh2-54-connector-1pcs) | Only on a plain USB socket of 5 V and 1 to 2 A. The maker warns of fire with a fast charger |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Lithium ion battery 3.7 V 2000 mAh (2011) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/2011%202000mAh%20Battery/2000mAh%20Battery.step), licence MIT |
| 3x2 AA battery holder | [STEP](https://github.com/makerspet/store/blob/main/BAT-HLD-3x2AA/3x2AA_Battery_Holder.step), licence Apache-2.0 |
| 14500 7.4 V 800 mAh Li-ion battery (PC003) | [STEP](https://store.bblcdn.com/s1/default/e41addf8a9cc4ff1adfff83eeeea5e87/14500_7.4V_800mAh_Li-ion_Battery-PC003_3D_Model.zip) |
<!-- models:end -->

## Which one

**Take a finished pack with protection inside.** Build one from cells only if somebody at your side has done it before.

| The robot | Take | Seen in |
|---|---|---|
| A gadget or a desk pet, one cell | a flat pouch with its protection board on it, such as Adafruit's | [Stack-chan](../../robots/stack-chan.md) |
| Bus servos on 5 V and a Raspberry Pi | a power bank | [LeKiwi](../../robots/lekiwi.md) in its 5 V version |
| A small robot on 12 V | a 3-cell pack with protection. Check its amps: the TalentCell gives 3 A, less than one arm can ask for | [TurtleBot3](../../robots/turtlebot3.md), LeKiwi in its 12 V version |
| A drone under 100 g | one light cell of 300 to 750 mAh with a BT2.0 plug: [below](#one-cell-for-a-small-drone) | [StampFly](../../robots/stampfly.md), [Crazyflie](../../robots/crazyflie.md) |
| A walking or balancing robot of a few kilograms | a power-tool battery, with a holder from its maker or printed | [Upkie](../../robots/upkie.md) on RYOBI, [Pupper v3](../../robots/pupper-v3.md) on DeWalt |
| Two arms on a cart | a small power station | [XLeRobot](../../robots/xlerobot.md), [XLeRobot-Pro](../../robots/xlerobot-pro.md) |
| A 24 V base with arms, from about 20 kg | an 8-cell LiFePO4 pack | [YOR](../../robots/yor.md), [OpenAMRobot](../../robots/openamrobot.md) |
| A fast car | a 3-cell model-car pack, with an alarm for low voltage | [F1TENTH](../../robots/f1tenth.md) |
| A school or contest whose rules ask for nickel cells | the NiMH pack | goBILDA's kits |

## A power-tool pack

Five cells, 72 to 100 Wh, its own fast charger, a rail that holds it, and a shop in every town. That makes it the easiest removable pack for a robot of 5 to 10 kg on 12 to 24 V. "20 V" and "18 V" are the same thing: 21 V full, about 15 V when it should stop.

**It does not protect itself, or not all of itself.** That is the trap:

| Make | Who stops it when it is empty |
|---|---|
| DeWalt | the tool. The poles are always live: "it's up to the equipment to perform a low voltage cutoff" (a teardown [15]) |
| Makita | the tool; the pack counts deep discharges and may lock itself for ever (a teardown [16]) |
| Ryobi | the pack, in an old 1.3 Ah one that was opened [17] |
| Others | not known. Measure it before you trust it |

- **So your robot needs a cut-off of its own,** at about 15 V, best on its power board. [Pupper v3](../../robots/pupper-v3.md) has none, and its makers write: not longer than 40 minutes [18].
- **Or buy a dock that has one.** goBILDA's Smart Dock for DeWalt's rail opens at 14 V after 5 seconds, at 12 V at once, and when it gets hot [19]. It costs about as much as the pack. It trips on current only at 200 A, so a fuse still belongs behind it. After a cut
  take the pack out: the dock goes on drawing a little.
- **No maker we found names the highest current.** 10 to 15 A for seconds are less than any saw takes (our judgement).
- **Below 100 Wh** a pack flies in the cabin and is easier to send. By air a loose pack goes on cargo planes only, at most 30 % charged; since January 2026 the 30 % hold for packs beside a device too [20].

## One cell for a small drone

Here grams and resistance count, and the label says little. The Czech shop Rotorama measures every cell on one bench; eight of 300 to 550 mAh, labelled 75C to 150C, gave [21]:

| Figure | Measured |
|---|---|
| Capacity | 88 to 101 % of the label |
| Resistance with plug and leads | 39 to 74 mΩ |
| Voltage at 30C, half empty | 3.19 to 3.44 V |
| Mass | 8 to 15 g |

- **Work out the drop from the resistance:** 8 A through 75 mΩ of cell, plug and wires are 0.6 V (computed). A drone that hovers at 3.8 V may stand at 3.2 V at full power.
- **LiHV cells are charged to 4.35 V** and need a charger that knows it. A usual one, such as the TP4056 on many boards, stops at 4.2 V: safe, but not full.
- **A protection board inside may cut off in the air.** One of Bitcraze's early cells did so above 4 A [22]. A cell without one needs a drone that lands in time: at 3.3 to 3.4 V under load.
- **A cell for a gadget** gives 1C or 2C. It cannot fly a drone.
- **Which plug:** [not the small white one](power-connector.md#one-cell-plugs).

## The rules that prevent a fire

| Do | Because |
|---|---|
| **Charge only with a [charger](../../lab-tools/measuring/battery-charger.md) made for this chemistry and this number of cells** | Bioenno forbids lead-acid chargers on its LiFePO4 packs [1]. Adafruit: never faster than 1C, better 0.5C, so 1 A for a 2 Ah cell [2] |
| **Charge between 0 and 40 °C,** and never leave it alone | the limit of the U.S. Fire Administration [3]. LiTime and others also forbid it below 0 °C: it damages the cells [4] |
| **Do not charge it in the robot unless its maker allows it** | ROBOTIS forbids it for its pack [5] |
| **Store it at room temperature, about half full,** away from what can burn, out of the sun and the hot car | half full by ROBOTIS [5], the rest by the Fire Administration [3] |
| **Look after a stored pack:** charge it every two to three months | Bioenno says 8 to 10 weeks, TalentCell three months [6][7] |
| **Cover the poles** whenever nothing is plugged in | bare cells short on keys and coins, warns the U.S. product safety commission [8] |
| **Stop using it** when it smells, changes its colour or shape, leaks, gets too hot or makes noises | the Fire Administration's list [3] |
| **Never into the household waste.** Tape the poles and take it to a collection point | U.S. environmental agency [9] |

**A swollen or dented cell:** the environmental agency says to tape its poles and to lay it in sand, cat litter or vermiculite, in a plastic container and not in a metal one [23].

**If it burns:** do not fight it. Get everybody out and call the fire service [10]. What a [bag, a box and an extinguisher](../../lab-tools/safety/lipo-bag-extinguisher.md) can do
and what not.

**In a plane** (rules of the U.S. aviation authority; airlines can be stricter) [11]: loose packs and power banks only in the cabin, never in
checked bags, poles covered. Up to 100 Wh is free, 101 to 160 Wh needs the airline's word and is limited to two, more is forbidden for
passengers. A damaged or recalled pack does not fly. A 24 V, 20 Ah pack has 480 Wh (computed), and the Anker 288 Wh: neither may come along.

## Using it

Lines without a source number are the wiki's own advice.

- **"12 V" is a range.** The TalentCell gives 12.6 V full and 9 V empty [7]. The guide has the
  [table for each number of cells](../../guides/size-the-power-and-the-emergency-stop.md#3-watch-the-voltage-24-v-is-not-24-v).
- **C is current for each amp-hour.** The LB-012 has 1.8 Ah and 5C: 9 A (computed). Take what the robot asks with its motors blocked, not while it rolls.
- **Main fuse at the plus pole,** also with protection inside: see [Fuses](fuse.md).
- **Two packs, one for the motors and one for the computer,** spare you resets when a motor starts. [AlohaMini](../../robots/alohamini.md) does it.

## Traps

- **A pack without a BMS does not stop.** Packs for model cars and planes go on until they are ruined, so that a plane does not fall. Adafruit advises
  against them in anything else [12]. If you use one: an alarm on its balance plug, and a balance charger.
- **Bare cells look like batteries for sale.** The product safety commission tells people not to buy single 18650 cells at all [8]. They are parts for pack
  makers. In a robot they belong behind a [BMS](bms.md), fixed in a holder, all of the same type and age.
- **Do not join two packs yourself.** In parallel one can push its charge into the other, up to a fire, and in a row they do not charge
  evenly [13]. Only where the maker says how: LiTime allows two of its 24 V boxes in a row, of the same kind [4].
- **A large box is not made for every motor.** LiTime writes that its 24 V 100 Ah is not suitable for loads with a high current at the start [4]. Ask
  before you hang a base on it.
- **A power bank gives 5 V, but not 5 A.** By USB-C the CUKTECH gives 3 A at 5 V, and 65 W only at 20 V [14]. A Raspberry Pi 5 starts with that but
  limits its USB ports. See [Voltage converters](voltage-converter.md).
- **The BMS cuts all at once.** At the end of the pack an arm falls and the computer loses its file. Read the voltage, and stop earlier by software.

## Alternatives

- **A cable:** a robot that stays on its table needs no battery. A 12 V supply is cheaper and never empty.
- **Your own pack,** with a [BMS](bms.md) and [the tools for it](../../lab-tools/sets/build-a-battery-pack/README.md): [ToddlerBot](../../robots/toddlerbot.md) and [MOSS](../../robots/moss.md) publish theirs with every step.
- **Buying in Bangladesh:** [Import electronics](../../guides/import-electronics-into-bangladesh.md) says why the battery is bought there.

## Sources

1. [Bioenno Power: BLF-2420AS](https://www.bioennopower.com/products/copy-of-24v-20ah-lfp-battery-pvc-blf-2420as), accessed 2026-12-24
2. [Adafruit: Li-Ion and LiPoly batteries, proper charging](https://learn.adafruit.com/li-ion-and-lipoly-batteries/proper-charging), accessed 2026-12-24
3. [U.S. Fire Administration: battery fire safety](https://www.usfa.fema.gov/prevention/home-fires/prevent-fires/batteries/), accessed 2026-12-24
4. [LiTime: 24V 100Ah](https://www.litime.com/products/litime-24v-100ah-lifepo4-lithium-battery), accessed 2026-12-24
5. [ROBOTIS: LB-012, storage and caution](https://robotis.us/products/lipo-battery-11-1v-1800mah-lb-012), accessed 2026-12-24
6. [Bioenno Power: questions and answers](https://www.bioennopower.com/pages/faq), accessed 2026-12-24
7. [TalentCell: YB1206000](https://talentcell.com/lithium-ion-battery/12v/yb1206000.html), accessed 2026-12-24
8. [U.S. Consumer Product Safety Commission: warning on loose 18650 cells](https://www.cpsc.gov/Newsroom/News-Releases/2021/CPSC-Issues-Consumer-Safety-Warning-Serious-Injury-or-Death-Can-Occur-if-Lithium-Ion-Battery-Cells-Are-Separated-from-Battery-Packs-and-Used-to-Power-Devices), accessed 2026-12-24
9. [U.S. Environmental Protection Agency: used lithium-ion batteries](https://www.epa.gov/recycle/used-lithium-ion-batteries), accessed 2026-12-24
10. [U.S. Fire Administration: educating your community](https://www.usfa.fema.gov/a-z/lithium-ion-batteries/community-education/), accessed 2026-12-24
11. [U.S. Federal Aviation Administration: PackSafe, lithium batteries](https://www.faa.gov/hazmat/packsafe/lithium-batteries), accessed 2026-12-24
12. [Adafruit: "RC" type batteries](https://learn.adafruit.com/li-ion-and-lipoly-batteries/rc-type-batteries), accessed 2026-12-24
13. [Adafruit: multi-battery packs](https://learn.adafruit.com/li-ion-and-lipoly-batteries/multi-battery-packs), accessed 2026-12-24
14. [CUKTECH: 15 Power Bank SE](https://cuktech.com/collections/frontpage/products/cuktech-15se-power-bank-20000mah-85w-max), accessed 2026-12-24
15. [Syonyk: DeWalt 20V MAX 6 Ah pack, teardown (2017)](https://sevarg.net/2017/04/22/dewalt-20v-max-60ah-pack-teardown), accessed 2026-12-28
16. [Syonyk: Makita BL1830 pack, teardown (2020)](https://www.sevarg.net/2020/01/18/makita-and-rayovac-battery-pack/), accessed 2026-12-28
17. [Syonyk: Ryobi ONE+ packs, teardown (2017)](https://www.sevarg.net/2017/05/21/ryobi-one-lithium-nicd-tool-battery/), accessed 2026-12-28
18. [Pupper v3: operation](https://pupper-v3-documentation.readthedocs.io/en/latest/using_pupper/operation.html), accessed 2026-12-28
19. [goBILDA: Smart Dock, manual](https://www.gobilda.com/content/downloads/3104-0020-0001_User-Manual.pdf), accessed 2026-12-28
20. [IATA: lithium battery guidance document 2026](https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf), accessed 2026-12-28
21. [Rotorama: measured cells, one cell in a row](https://batt.rotorama.cz/en?cells=1), accessed 2026-12-28
22. [Bitcraze forum: motors tested, and the first cell's cut-off](https://forum.bitcraze.io/viewtopic.php?t=871), accessed 2026-12-28
23. [U.S. Environmental Protection Agency: collecting damaged small batteries, May 2026](https://www.epa.gov/system/files/documents/2026-05/collecting_household_small_format_damaged_and_defective_batteries.pdf), accessed 2026-12-28
