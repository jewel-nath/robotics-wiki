---
type: lab-tool
name: Soldering station, solder and flux
summary: "Which soldering iron and which solder to start with, at what temperature to work, what lead and flux do to your body and how to stay clear of them, and the mistakes that make a joint bad."
tags: [beginner-friendly, low-cost, safety]
keywords: [soldering-iron, solder, flux, wick, desoldering, sac305, lead-free, leaded, rosin, colophony, pinecil, hakko, fx-888dx, tip, usb-pd, chip-quik, smd]
kind: [soldering-station, solder-flux-wick]
evidence: researched
last_verified: 2026-12-25
---

# Soldering station, solder and flux

The iron heats pin and pad, the solder flows round both, and the flux in it cleans the metal. What you need besides is in the set
[A first soldering bench](../sets/first-soldering-bench/README.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Soldering station**

| Model | Level | Take it when | Maker | Power (W) | Temperature (°C) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pinecil V2 | Budget | you own a strong USB-C charger, have little room, or solder away from home too | PINE64 | — | — | 12-24 | — | — | USB C, barrel plug | [$25.99](https://pine64.com/product/pinecil-smart-mini-portable-soldering-iron/), 2026-12-25 | [2026-12-25](https://wiki.pine64.org/wiki/Pinecil) | Without a charger and without a stand. Its maker's wiki advises a USB-C PD charger with 65 W and 20 V. 24 V only at the round plug |
| FX-888DX | Good | you solder every week, or a class does | Hakko | 100 | 50-480 | 120 | 1,200 | 100 × 120 × 125 | — | [$129.95](https://www.sparkfun.com/hakko-fx-888dx-soldering-station.html), 2026-12-25 | [2026-12-25](https://cdn.sparkfun.com/assets/d/9/6/9/f/FX-888DX_Datasheet.pdf) | This one is for 120 V mains only. The iron itself takes 65 W. Mass and size are those of the station |

**Solder, flux and wick**

| Model | Level | Take it when | Maker | Diameter (mm) | Mass (g) | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| Lead-free solder, 0.031 in, 15 g | Solder, budget | you want to try before you buy a spool | SparkFun | 0.79 | 15 | [$4.95](https://www.sparkfun.com/solder-lead-free-15-gram-tube.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/solder-lead-free-15-gram-tube.html) | 96.5 % tin, 3 % silver, 0.5 % copper. The diameter is computed from inches |
| SAC305 lead-free solder, 0.5 mm, 50 g (1930) | Solder, good | you solder often, or parts with narrow pins | Adafruit | 0.5 | 50 | [$27.50](https://www.adafruit.com/product/1930), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/1930) | Its core is a rosin flux that need not be washed off. Rosin smoke can cause asthma |
| CQ4LF no-clean flux pen, 10 ml | Flux, budget | you solder pin headers, wires and larger parts | Chip Quik | — | — | [$7.95](https://www.adafruit.com/product/3468), 2026-12-25 | [2026-12-25](https://cdn-shop.adafruit.com/product-files/3468/3468_MSDS.pdf) | Its safety sheet warns of asthma when it is breathed in, and asks for good air and eye protection |
| SMD291 no-clean tack flux, 5 g syringe | Flux, good | you solder SMD parts or repair a joint | Chip Quik | — | 5 | [$11.50](https://www.sparkfun.com/chip-quik-no-clean-tack-flux-in-5cc-syringe-with-tips.html), 2026-12-25 | [2026-12-25](https://cdn.sparkfun.com/assets/2/0/5/1/b/SMD291-5M.pdf) | Must not freeze. Let it warm up for four hours when it comes from a refrigerator |
| No-clean solder wick no. 2, 1.5 mm, 1.5 m | Wick, budget | you correct a joint now and then | Chip Quik | — | — | [$2.95](https://www.sparkfun.com/solder-wick-2-5ft-generic.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/solder-wick-2-5ft-generic.html) | Out of stock on that day |
| Pro Wick no. 2, 1.4 mm, 1.5 m | Wick, good | you take parts off boards often | Techspray | — | — | [$10.95](https://www.sparkfun.com/solder-wick-2-5ft-techspray.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/solder-wick-2-5ft-techspray.html) | — |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You have | Take | Why |
|---|---|---|
| A strong USB-C charger, little room | Pinecil V2 | wants a charger with 65 W and 20 V to work well [1]. Buy an iron stand with it |
| 120 V mains, and solder every week | FX-888DX | stand, tip cleaner and dial are with it [2] |
| 230 V mains | Pinecil V2, or the version of the Hakko for your country | the one in the table is for 120 V only [2] |

| Solder | Good | Bad |
|---|---|---|
| Lead-free: tin, silver, copper | no lead on your hands and in your room | needs more heat, and flows less well |
| With lead: tin and lead, 63 to 37 | easiest for beginners | poisonous; not allowed in many products that are sold |

Start lead-free if children or students use the bench. Leaded wire is not among the picks above for that reason.

**Flux** is in the wire already. Extra flux helps with old, dull metal, with thick wires and with SMD parts.

## Using it

1. **Wear [glasses](../safety/safety-glasses.md), pull the smoke away** with a [fume extractor](fume-extractor.md) and open a window.
2. **Start at 350 °C for leaded and up to 400 °C for lead-free solder** [8], and go lower when it still flows. Between 250 and 400 °C the smoke can grow
   threefold [3].
3. **Clean the tip and wet it** with a little solder. A dull black tip carries no heat.
4. **Heat pin and pad together** for about two seconds, then give solder to the joint, not to the iron.
5. **Solder away first, then the iron.** Hold still until it is hard. Good: a smooth cone. Bad: a ball that sits on top.
6. **Put the iron into its stand** after every joint, and switch it off when you leave.
7. **Wash your hands and face, and brush your nails, before you eat** [4]. Do not eat or drink at the bench.

**Burnt?** Cool it under running cool water for 20 minutes, as soon as you can [5]. A large or deep burn is for a doctor.

## Traps

- **"No-clean" does not mean harmless.** It means that the rest may stay on the board. The safety sheet of the CQ4LF pen warns of asthma and
  asks for good air [6].
- **Smoke of rosin causes asthma,** and it gets worse with each time [7]. Coughing, a tight chest or a runny nose at the bench are signs [7].
- **A weak charger looks like a bad iron.** The Pinecil wants at least 3 A, and many quick chargers for phones give less at 12 V [1].
- **24 V only at the round plug of the Pinecil V2** [1], and never on both plugs at once.
- **Plumber's flux and solder paste for pipes** hold acid that eats boards. Buy what is made for electronics.
- **A battery on the board** is a short circuit that waits for your iron. Unplug it first.

## Sources

1. [PINE64: Pinecil](https://wiki.pine64.org/wiki/Pinecil), accessed 2026-12-25
2. [Hakko: data sheet of the FX-888DX (PDF)](https://cdn.sparkfun.com/assets/d/9/6/9/f/FX-888DX_Datasheet.pdf), accessed 2026-12-25
3. [HSE: controlling health risks from rosin-based solder flux fume, INDG249 (PDF)](https://www.hse.gov.uk/PUBNS/indg249.pdf), accessed 2026-12-25
4. [HSE: when are you most at risk from lead?](https://www.hse.gov.uk/lead/mostatrisk.htm), accessed 2026-12-25
5. [NHS: burns and scalds](https://www.nhs.uk/conditions/burns-and-scalds/), accessed 2026-12-25
6. [Chip Quik: safety data sheet of the liquid flux CQ4LF (PDF)](https://cdn-shop.adafruit.com/product-files/3468/3468_MSDS.pdf), accessed 2026-12-25
7. [HSE: solder fume and you, INDG248 (PDF)](https://www.hse.gov.uk/pubns/indg248.pdf), accessed 2026-12-25
8. [Adafruit: adjustable 60 W pen-style soldering iron, with its advice on temperatures](https://www.adafruit.com/product/3685), accessed 2026-12-25
