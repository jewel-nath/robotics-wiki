---
type: lab-tool
name: Thermal camera
summary: "Which small thermal camera finds the hot motor, driver or plug of a robot, how many points it needs, why shiny metal looks cold, and how a piece of tape makes the reading right."
tags: [computer-vision, safety]
keywords: [infrared, thermal-imaging, thermography, emissivity, thermal-master, p1, p3, topdon, tc005, motor-temperature, hot-spot, flir, kapton]
kind: thermal-camera
evidence: researched
last_verified: 2026-12-25
---

# Thermal camera

It shows heat as colours. So you find the driver without a heat sink, the plug that sits loosely and the motor that works against its own brake, before
something smells.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Level | Take it when | Maker | Pixels | Rate (Hz) | Temperature (°C) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| P1, for USB-C, without macro lens | Budget | you own a phone with USB-C and look at motors, plugs and batteries | Thermal Master | 160 × 120 | 25 | up to 600 | USB C | [$116.10](https://thermalmaster.com/products/thermal-master-p1), 2026-12-25 | [2026-12-25](https://thermalmaster.com/products/thermal-master-p1) | A sale price. Measures from -20 °C. Error 2 °C or 2 %, says the maker. The 320 x 240 pixels of its page are computed ones. Try your phone first: not every one gives power to its plug |
| P3 | Good | you look for a hot part on a circuit board | Thermal Master | 256 × 192 | 25 | up to 600 | USB C | [$269.10](https://thermalmaster.com/products/thermal-master-p3-pcb-master), 2026-12-25 | [2026-12-25](https://thermalmaster.com/products/thermal-master-p3-pcb-master) | A sale price. Measures from -20 °C. Error 2 °C or 2 %, says the maker. The 512 x 384 pixels of its page are computed ones |
| TC005 | Pro | several people use it, or nobody wants to give a phone for it | TOPDON | 256 × 192 | — | — | USB | [$379](https://www.topdon.us/products/tc005), 2026-12-25 | [2026-12-25](https://www.topdon.us/products/tc005) | On the day of the check only to order ahead, for the middle of February 2027 |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| You look at | Take | Why |
|---|---|---|
| motors, plugs, batteries | P1 | 160 x 120 points are enough for things the size of a finger [1] |
| parts on a circuit board | P3 | 256 x 192 points, and a lens that is set by hand from close by [2] |
| robots of a whole class or workshop | TC005 | needs no telephone |

**Count the true points.** "512 x 384" and "super resolution" are computed from fewer ones. **One motor only?** A sensor on the motor or the temperature that a smart servo
reports is cheaper and always there.

## Using it

1. **Let motor and driver work** as hard as the robot will need them, for some minutes. Heat comes late.
2. **Look for what is hotter than its twin:** the left motor beside the right one. Differences are safer than numbers.
3. **On bare metal stick black electrical tape,** press it down, wait, and set the emissivity to 0.95 [3]. For the smallest parts a dab of paint does it.
   Do that with the power off.
4. **Write down air temperature and time,** or the picture says nothing next month.

## Traps

- **Shiny metal looks cold.** It sends out little heat and mirrors the rest. FLIR shows a can of hot water: 73 °C on its tape, and 24 °C, the air of the room, on the
  bare metal [4]. Aluminium motor cans and solder do the same.
- **What moves with you is a mirror image:** your own warmth. Look from another side.
- **It does not see through glass or plastic.** Open the cover.
- **The middle of a motor is hotter than its skin.** Stay well below the limit of the magnets and the glue.
- **It does not prove that a battery is safe.** A bad cell can look normal until it fails.
- **Your finger is no replacement.** What is too hot to hold is hot enough to burn you.

## Sources

1. [Thermal Master: P1](https://thermalmaster.com/products/thermal-master-p1), accessed 2026-12-25
2. [Thermal Master: P3](https://thermalmaster.com/products/thermal-master-p3-pcb-master), accessed 2026-12-25
3. [Fluke: infrared thermography on reflective surfaces](https://www.fluke.com/en-us/learn/blog/thermal-imaging/fixing-thermography-reflectivity), accessed 2026-12-25
4. [FLIR: low-cost materials to increase target emissivity](https://www.flir.com/discover/rd-science/use-low-cost-materials-to-increase-target-emissivity/), accessed 2026-12-25
