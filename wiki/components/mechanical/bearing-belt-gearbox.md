---
type: part
name: Bearings, slides, belts and gearboxes
summary: "The parts between a motor and what it moves: ball bearings, thin ones for cables, turntables, linear rails and drawer slides, toothed belts with their pulleys, and a planetary gearbox for a stepper motor. Which one for a joint, a lift or a turning body, and how much play you buy."
tags: [3d-printed, lift, beginner-friendly]
keywords: [bearing, ball-bearing, 608, 6806, thin-section, flanged-bearing, turntable, lazy-susan, linear-rail, linear-guide, mgn12h, mgn9c, drawer-slide, telescopic, timing-belt, gt2, htd, pulley, gearbox, planetary-gearbox, reducer, backlash, strain-wave, harmonic-drive, nema17]
kind: [gearbox, bearing, belt-pulley]
alternatives: [dc-gear-motor, damiao-dm-j]
evidence: researched
last_verified: 2026-12-25
---

# Bearings, slides, belts and gearboxes

A motor's shaft should turn, and nothing else. Bearings carry the weight, belts and gears change speed for strength. Many robots avoid all of it with a
[bus servo](../motors/feetech-sts3215.md) or a [joint motor](../motors/damiao-dm-j.md), which has gears and bearings inside.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Gearbox**

| Model | Maker | Peak torque (N·m) | Gear ratio | Bore (mm) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| MG17-G5 | StepperOnline | 9 | 5 | 5 | 310 | 42 × 42 × 40 | — | [$13.55](https://www.omc-stepperonline.com/mg-series-planetary-gearbox-gear-ratio-5-1-backlash-30-arc-min-for-nema-17-stepper-motor-mg17-g5), 2026-12-25 | [2026-12-25](https://www.omc-stepperonline.com/mg-series-planetary-gearbox-gear-ratio-5-1-backlash-30-arc-min-for-nema-17-stepper-motor-mg17-g5) | Up to 30 arc minutes of play, which is half a degree. Only for motors with a short shaft of 6.5 to 10.5 mm. The output shaft is 8 mm. Up to 100:1 in the series |

**Bearing**

| Model | Maker | Bore (mm) | Load (kg) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| Ball bearing 8 × 22 × 7 mm, two (1600-0722-0008) | goBILDA | 8 | — | — | Ø22 × 7 | — | [$3.99](https://www.gobilda.com/1600-series-non-flanged-ball-bearing-8mm-id-x-22mm-od-7mm-thickness-2-pack/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/1600-series-non-flanged-ball-bearing-8mm-id-x-22mm-od-7mm-thickness-2-pack/) | The price is for two. The page names no load |
| Thin ball bearing 32 × 39 × 5 mm (1601-0039-0032) | goBILDA | 32 | — | 10 | Ø39 × 5 | — | [$11.99](https://www.gobilda.com/32mm-id-flanged-ball-bearing-39mm-od-5mm-thickness/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/32mm-id-flanged-ball-bearing-39mm-od-5mm-thickness/) | Has a flange that keeps it in a plate. The page names no load |
| Aluminium turntable bearing, 9 in (12K6809) | Lee Valley Tools | — | 50 | — | Ø229 × 13 | — | [$29.50](https://www.leevalley.com/en-us/shop/hardware/project-supplies/metal-parts/44014-aluminum-lazy-susan-bearings), 2026-12-25 | [2026-12-25](https://www.leevalley.com/en-us/shop/hardware/project-supplies/metal-parts/44014-aluminum-lazy-susan-bearings) | Made for furniture. 50 kg is 110 lb pressing straight down; nothing is said about a load that wants to tip it. Up to 29.5 in and 990 lb in the series |
| MGN12H rail with carriage | KB3D | — | — | — | — | — | [$28.99](https://kb-3d.com/store/motion/377-kb3d-mgn12h-linear-rail-guide-with-carriage-multiple-lengths-1646161437836.html), 2026-12-25 | [2026-12-25](https://kb-3d.com/store/motion/377-kb3d-mgn12h-linear-rail-guide-with-carriage-multiple-lengths-1646161437836.html) | The price is for 250 mm; up to 600 mm exist. Stainless steel, with a light preload (Z1). Its shop names no load. Clean and grease it before use |
| Viper-Slide, 336 mm (2500-0014-0336) | goBILDA | — | — | 243 | — | — | [$19.99](https://www.gobilda.com/steel-viper-slide-14-ball-carriage-336mm-length-244mm-travel/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/steel-viper-slide-14-ball-carriage-336mm-length-244mm-travel/) | 244 mm of travel, to either side. The page names no load. Kits of two and four with their belt exist |

**Belt and pulley**

| Model | Maker | Bore (mm) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| GT2 belt, 280 mm, 140 teeth (3423-0006-0280) | goBILDA | — | 2.5 | — | [$4.89](https://www.gobilda.com/2mm-pitch-gt2-timing-belt-6mm-width-280mm-pitch-length-140-tooth/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/2mm-pitch-gt2-timing-belt-6mm-width-280mm-pitch-length-140-tooth/) | 2 mm from tooth to tooth, 6 mm wide, neoprene with glass fibre. From 88 to 648 mm in the series |
| GT2 pulley, 20 teeth, 6 mm bore (3422-0006-0020) | goBILDA | 6 | 11 | — | [$7.99](https://www.gobilda.com/2mm-pitch-gt2-pinion-timing-pulley-6mm-bore-20-tooth/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/2mm-pitch-gt2-pinion-timing-pulley-6mm-bore-20-tooth/) | Aluminium, held by a set screw in steel. One turn moves the belt by 40 mm (computed) |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Ball bearing 8 × 22 × 7 mm, two (1600-0722-0008) | [STEP](https://www.gobilda.com/content/step_files/1600-0722-0008.zip) |
| Thin ball bearing 32 × 39 × 5 mm (1601-0039-0032) | [STEP](https://www.gobilda.com/content/step_files/1601-0039-0032.zip) |
| Viper-Slide, 336 mm (2500-0014-0336) | [STEP](https://www.gobilda.com/content/step_files/2500-0014-0336.zip) |
| GT2 pulley, 20 teeth, 6 mm bore (3422-0006-0020) | [STEP](https://www.gobilda.com/content/step_files/3422-0006-0020.zip) |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| An 8 mm shaft in a printed part | the 8 x 22 x 7 mm bearing | the size called 608, sold everywhere |
| Cables through the middle of a neck or a wrist | the 32 x 39 mm thin bearing | wide hole, little room |
| A body or a table that turns | the 9-inch turntable bearing | flat, carries 50 kg lying down |
| A lift or a gripper without play | an MGN12H rail | steel on balls. The [UMI gripper](../../robots/umi-gripper.md) has two of the smaller size, MGN9C |
| A lift that is longer than it is folded | Viper-Slides, stacked | each one adds 244 mm |
| Turn a second shaft, some distance away | a GT2 belt and two pulleys | quiet, no play to speak of, forgives a shock |
| A stepper motor that is too weak | MG17-G5 | five times the torque. [Moveo](../../robots/bcn3d-moveo.md) has a 5:1 planetary gearbox on one motor |

## Using it

- **Two bearings for each shaft,** as far apart as the part allows. One alone lets the shaft tip.
- **Print the seat, then test it.** Print a short ring with three sizes 0.1 mm apart, and take the one that the bearing goes into with a firm push.
- **Press on the ring that sits in the part,** never through the balls.
- **Belt ratio** = teeth of the large pulley ÷ teeth of the small one. 60 and 20 teeth give 3:1. At least six teeth of the small pulley should be in the belt.
- **Closed belts come in fixed lengths.** Look at the list first, then set the distance of the shafts, with a slot of 2 to 3 mm to tighten the belt.
- **[Torque behind a gearbox](../../concepts/gears-and-quasi-direct-drive.md)** = motor torque x ratio x efficiency. The MG17-G5 has 90 % [1], so 0.4 N·m become 1.8 N·m (computed). Its limit
  is 9 N·m [1].
- **Rail:** screw it to something flat and stiff, metal at best. Clean off the shipping oil and grease it. Several rails in one machine: tighten one, let
  the second one find its place.

## Traps

- **Backlash adds up to millimetres.** 30 arc minutes [1] are half a degree. At the end of an arm of 400 mm that is 3.5 mm (computed). A joint of an
  arm needs a better gearbox, a belt, or an encoder on the output side.
- **No strain wave gear in the list.** They have almost no play and are the usual choice for good arms, but on 2026-12-25 we could read no maker's
  figures and price for one. A joint motor with one inside is often the easier way.
- **A turntable carries weight, not a lever.** Its 50 kg press straight down. An arm that reaches out wants to tip it: use two bearings above each other.
- **Do not pull the carriage off its rail.** The balls fall out. Slide it onto the plastic piece that came with it.
- **The rail's shop names no load.** Another maker gives 4.27 kN for its own MGN12H [2]. That is the bearing's life test, not what your printed bracket
  holds.
- **A lift falls** when the power goes: a belt and a rail hold nothing. Add a brake, a spring or a screw: [Choose a lift](../../guides/choose-a-lift.md).
- **Fingers** go between belt and pulley. Cover both.

## Alternatives

- [Gear motors](../motors/dc-gear-motor.md) and [Dynamixel Y and P](../motors/robotis-dynamixel-y-p.md): motor and gearbox in one, matched by
  the maker.

## Sources

1. [StepperOnline: MG17-G5](https://www.omc-stepperonline.com/mg-series-planetary-gearbox-gear-ratio-5-1-backlash-30-arc-min-for-nema-17-stepper-motor-mg17-g5), accessed 2026-12-25
2. [LILY Bearing: MGN12H, 470 mm](https://www.lily-bearing.com/products/mgn12h1r470z0cm/), accessed 2026-12-25
