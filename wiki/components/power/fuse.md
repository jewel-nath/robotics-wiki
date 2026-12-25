---
type: part
name: Fuses and fuse boxes
summary: "The fuses of a battery robot: a main fuse on the battery that can break its short circuit, blade fuses for the branches, the holders and boxes for both, and why a glass fuse from a drawer is the wrong one."
tags: [power-design, safety]
keywords: [fuse, blade-fuse, ato, atc, atof, mrbf, fuse-holder, fuse-block, fuse-box, main-fuse, power-distribution, distribution-block, interrupt-rating, littelfuse, blue-sea, powerwerx, 32v, 58v]
kind: fuse
alternatives: [bms]
evidence: researched
last_verified: 2026-12-24
---

# Fuses and fuse boxes

A fuse protects the wire behind it from burning. It does not protect a motor or a person. Every battery robot needs one main fuse and one for each branch. How
many amps, and which wire: [work it out](../../concepts/wire-voltage-drop-and-fuse.md); the rules are in [steps 4 and 5 of the guide](../../guides/size-the-power-and-the-emergency-stop.md#4-fuses-protect-wires).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Voltage limit (V) | Channels | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| ATOF 15 A (0287015.PXCN) | Littelfuse | 32 | — | 15 | — | — | ATO blade | [$0.45](https://www.digikey.com/en/products/detail/littelfuse-inc/0287015-PXCN/2519816), 2026-12-24 | [2026-12-24](https://www.digikey.com/en/products/detail/littelfuse-inc/0287015-PXCN/2519816), a seller's figures | The same series goes from 2 to 30 A and more |
| FHAC0002ZXJ | Littelfuse | 32 | — | 30 | — | — | ATO blade | [$12.58](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0002ZXJ/2004063), 2026-12-24 | [2026-12-24](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0002ZXJ/2004063), a seller's figures | — |
| ST Blade fuse block (5025) | Blue Sea Systems | 32 | 6 | 100 | 250 | — | ATO blade, screw terminal | [$59.99](https://www.tackledirect.com/blue-sea-5025-st-blade-fuse-block-6-circuits.html), 2026-12-24 | [2026-12-24](https://www.bluesea.com/products/5025/ST_Blade_ATO_Fuse_Block_-_6_Circuits) | 100 A for the block and 30 A for each branch. The fuses are not in the box |
| PD-5F | Powerwerx | — | 4 | 40 | — | 94 × 60 × 33 | powerpole, ATO blade | [$49.99](https://powerwerx.com/pd-5f-powerpole-fused-distribution-block), 2026-12-24 | [2026-12-24](https://powerwerx.com/pd-5f-powerpole-fused-distribution-block) | Comes with fuses: 40 A at the input, 25, 10, 5 and 1 A at the outputs |
| MRBF terminal fuse 60 A (5178) | Blue Sea Systems | 58 | — | 60 | 30 | — | M8 stud | [$19.15](https://www.zoro.com/blue-sea-systems-blue-sea-60a-fuse-terminal-5178/i/G210919762/), 2026-12-24 | [2026-12-24](https://www.bluesea.com/products/5178/MRBF_Terminal_Fuse_-_60A) | Breaks 10,000 A at 14 V, 5,000 A at 32 V and 2,000 A at 58 V. The series goes from 30 to 300 A. Needs a holder such as the 5191 |
| MRBF terminal fuse block (5191) | Blue Sea Systems | 58 | — | 300 | 70 | — | M8 stud | [$32.99](https://marineengineparts.com/blue-sea-systems-5191-mrbf-terminal-fuse-block-30-to-300a/), 2026-12-24 | [2026-12-24](https://www.bluesea.com/products/5191) | The fuse is not in the box. Sits on a 3/8 inch stud |
<!-- models:end -->

## Which one

| Where | Take |
|---|---|
| Small robot, up to 30 A | one blade fuse in an inline holder, close to the plus pole. [MOSS](../../robots/moss.md) has 15 A there |
| Main fuse of a large LiFePO4 pack | an MRBF fuse on its block, right on the pole |
| Two to six branches | a fuse box such as the ST Blade. [YOR](../../robots/yor.md) has ten fuses: eight of 10 A for its wheel motors, two of 5 A for computer and grippers |
| A robot that is often rebuilt | the PD-5F with Powerpole plugs |

**Three numbers must fit:**

1. **Amps:** below what the wire can carry.
2. **Volts, for direct current:** above the full pack. Blade fuses such as Littelfuse's stand at 32 V [1]: enough for 8 LiFePO4 cells (29.2 V), too
   little for 8 Li-ion cells (33.6 V). MRBF fuses go to 58 V [2].
3. **Breaking current:** how large a short circuit it can still stop. Blue Sea gives 5,000 A at 32 V for its MRBF fuse [2]. A big LiFePO4 pack
   with a small fuse of unknown origin is a fire that waits.

## Using it

Lines without a source number are the wiki's own advice.

- **The main fuse comes first.** What lies between pole and fuse is unprotected, so keep it to a few centimetres. The MRBF block sits on the pole itself.
- **Carry spares** of each size in the robot, and write the amps beside each holder.
- **Fuse the charging lead too,** when the robot has a charging plug of its own.
- **Look for the reason before you change a fuse.** The larger one that "holds" makes the wire the fuse.

## Traps

- **Glass fuses 5 x 20 mm** are often rated for the mains only. The one of the [JPL rover](../../robots/jpl-open-source-rover.md) is listed for 125 V AC [3]; what it does at a
  battery its list does not say. Take one with a DC rating.
- **The fuse is slower than the electronics.** It will not save a motor driver from a short. The driver's own limit must.
- **Loose blades get hot.** A holder that has turned brown goes into the bin.
- **100 A for the block is not 100 A for a branch.** Blue Sea's box gives 30 A to each [4].
- **A holder for 30 A on a thin lead** carries what the lead can. Read the gauge of its wire.

## Alternatives

- **A circuit breaker for direct current** can be switched on again. It is larger. Check that it is rated for direct current.
- **The cut-off in a [BMS](bms.md) or a power station** comes on top and does not replace the fuse at the pole.
  [XLeRobot-Pro](../../robots/xlerobot-pro.md) relies on its power station alone.
- **Plugs and wire** that go with it: [Power plugs and wire](power-connector.md).

## Sources

1. [DigiKey: Littelfuse 0287015.PXCN](https://www.digikey.com/en/products/detail/littelfuse-inc/0287015-PXCN/2519816), accessed 2026-12-24
2. [Blue Sea Systems: MRBF terminal fuse 60 A](https://www.bluesea.com/products/5178/MRBF_Terminal_Fuse_-_60A), accessed 2026-12-24
3. [JPL Open Source Rover: parts list, line B1](https://github.com/nasa-jpl/open-source-rover/blob/master/parts_list/README.md), accessed 2026-12-24
4. [Blue Sea Systems: ST Blade fuse block 5025](https://www.bluesea.com/products/5025/ST_Blade_ATO_Fuse_Block_-_6_Circuits), accessed 2026-12-24
