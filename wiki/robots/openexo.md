---
type: robot
name: OpenExo
summary: Northern Arizona University's modular leg and arm exoskeleton for research, with CAD, circuit boards, firmware and build guides under open licences; the most complete open exoskeleton that we found, and not for personal or medical use.
tags: [torque-control, can-bus, teensy, 3d-printed, safety]
keywords: [exoskeleton, wearable, ankle, hip, elbow, bowden-cable, cubemars, ak60, ak80, maxon, arduino-nano-33-ble, gait, rehabilitation, nau, biomechatronics, lerner]
types: [exoskeleton]
tier: A
drive: []
openness: full
maker: Biomechatronics Lab, Northern Arizona University
year: 2024
license: {hardware: CERN-OHL-P-2.0, software: LGPL-3.0, docs: }
links: {repo: "https://github.com/naubiomech/OpenExo", docs: "https://wiki.theopenexo.org/", cad: "https://wiki.theopenexo.org/hardware/hip-device/hip-device-files", paper: "https://doi.org/10.1126/scirobotics.adt1591", site: "https://theopenexo.nau.edu/", shop: }
specs: {arms: , dof: 2, payload_kg: , reach_mm: , mass_kg: 2.9, size_mm: , speed_mps: , runtime_h: }
stack: {actuators: "CubeMars AK series motors on CAN (AK60-6, AK70-10, AK80-9), or Maxon motors, direct or through Bowden cables", mcu: [pjrc-teensy-4-1, "Teensy 4.1 for control, Arduino Nano 33 BLE for Bluetooth, on the project's own board"], compute: "none; a PC or iOS app shows data over Bluetooth", sensors: ["force-sensing resistors under heel and toes", "torque sensor (ankle and elbow)", "motor encoders"], sim_models: [], ros2: none}
cost: {type: bom, usd: 2500, as_of: 2024-10-03, source: "https://doi.org/10.1101/2024.10.02.616295"}
build: {difficulty: 4, hours: , print_hours: }
maturity: {last_commit: 2026-12-15, stars: 412, active: true}
use_cases: [research, locomotion]
evidence: researched
last_verified: 2026-12-25
---

# OpenExo

An exoskeleton is a robot that a person wears; its motors push along with the joints. OpenExo is a set of parts for building one for the hips, the
ankles, both, or the elbows, all run by the same circuit board and firmware [1][3]. A university lab made it, published it in Science Robotics in
2025, and keeps working on it [1]. For a builder this is the place to see how an exoskeleton is
really made.

**The makers say it is not approved by the FDA and not meant for personal, medical or commercial use** [1]. Read [Safety](#safety) before anything
else.

## Specs

| Item | Value | Source |
|---|---|---|
| Variant in frontmatter | The hip device with direct drive; `dof: 2` counts its two motors | [3][4] |
| Mass | 2.9 kg for the hip device; 3.9 kg for the ankle device with AK80-9 motors, sized for a tall man | [3] |
| Torque used in the tests | Steps of 6 Nm at the hip, 28 Nm at the ankle, 10 Nm at the elbow | [3] |
| Error of the torque | 0.30 Nm at the hip, 2.00 Nm at the ankle, 0.84 Nm at the elbow (root mean square) | [3] |
| Battery in the tests | 22.2 V, 1800 mAh | [3] |
| Hottest motor in a hip test | 76.7 °C, still rising when the battery reached its limit | [3] |

These were measured by its own makers, on very few people, and stand in the preprint of the paper [3].

## How it works

### Mechanics and actuation

**Hip:** a motor sits on each side of a belt and turns a carbon-fibre bar that is strapped to the thigh [3][4]. **Ankle and elbow:** the
motors stay at the waist and pull the joint through Bowden cables, like the brake of a bicycle, so the leg or arm carries little weight [3].

### Electronics and firmware

A [Teensy 4.1](../components/microcontrollers/pjrc-teensy-4-1.md) runs the control and an Arduino Nano 33 BLE the radio, both on one board [3].
The motors listen on [CAN](../components/communication/can.md), so another size of the same family fits without new electronics [3]. An SD card
holds the settings: which joints there are and which motor [3]. A second board is for Maxon motors [1].

### Software and control

1. **The motor's torque:** open loop at the hip, closed loop with a torque sensor at the ankle and elbow [3].
2. **Where in the step the person is:** from pressure sensors under heel and toes [3].
3. **How much help:** a library of controllers from published papers [1][2].

### Simulation

We found no simulation model.

## What it is used for

Research on walking, lifting and rehabilitation. In the lab's tests two people walking uphill with the hip device used 8 and 14% less energy
than without it [3]. Two people are an example, not a proof.

## Cost and BOM

The preprint gives **about $2,000 to $2,500** for the hip hardware (October 2024, type `bom`; the frontmatter takes the upper end) [3]. The project's page
says $1,000 to $2,000 for each driven joint, by motor and transmission [1]. Each device has a parts list in the wiki [4].

## Building it

The hip guide is the start, even for other devices [4]. It asks for printed parts, plates and tubes of carbon fibre, blocks of aluminium 7075
from a workshop, a circuit board made from the files, and wiring. The makers use a CNC machine, a drill press and a hand grinder, or a workshop
[4]. Carbon-fibre dust hurts lungs and skin: cut it with a mask, gloves and suction, or let somebody else cut it.

## What is open

| Item | Format | Where | Licence |
|---|---|---|---|
| CAD, circuit boards, parts lists | Files in the wiki | [wiki](https://wiki.theopenexo.org/) [4] | CERN-OHL-P-2.0 |
| Firmware | C++ | [OpenExo](https://github.com/naubiomech/OpenExo) [2] | LGPL-3.0 |
| PC program, documents | Python, web | The same [1][2] | LGPL-3.0; documents not stated |

Both licences allow use in a product. The makers' own terms on the project page do not intend that [1], and the law for medical devices comes on top.

## Safety

A motor that is strapped to a leg can throw a person down or bend a joint the wrong way. **No build from these files is safe to wear just because
it works on the bench.** Tests on people belong in a lab, with training, a stop button in a second person's hand and the consent of an ethics
board; that is our own advice. The project's safety page adds [5]:

- **Never run a motor whose bar is not strapped to a leg.** The bar then spins fast enough to injure.
- **Wear a harness** when walking on a treadmill or steps.
- **After each change of hardware or software** start with care: it may move in ways that nobody expects.
- **The motors may reach 100 °C** by their rating, and skin is hurt at 60 °C. Keep them off the body.
- **Bowden cables can snap** under load: look at them often. Look at the carbon bars for cracks and splinters.
- **Battery:** charge it in a fireproof container, never alone, and never leave it plugged in. Never touch the board while it is connected.

## Strengths and limits

- **Strengths:** a whole design under free licences [2]; three joints from one board [3]; active, last change on 2026-12-15 [2]; a safety page and a
  forum [1][5].
- **Limits:** machined parts [4]; tested on few people [3]; no approval as a medical device [1].

## What to reuse

- One board and firmware for many bodies, set by a file on an SD card.
- Motors at the waist and cables to the joint, for any limb that must stay light.
- The table of dangers and answers as a model for a robot near people. See also [emergency stop](../components/power/emergency-stop.md).

## Related robots

- [EduExo Pro](eduexo-pro.md): a finished kit for lessons, for one arm.
- [AirExo-2](airexo-2.md): an exoskeleton without motors that records how arms move.

The **Open Source Leg** is often named beside it. It is a prosthesis: it takes the place of a leg and is not worn over one, so it is not in this list.

## Sources

1. [OpenExo project page](https://theopenexo.nau.edu/), accessed 2026-12-25
2. [OpenExo repository: LICENSE.md, README and last push](https://github.com/naubiomech/OpenExo), accessed 2026-12-25
3. [Williams et al.: OpenExo, preprint of 2024-10-03](https://www.biorxiv.org/content/10.1101/2024.10.02.616295v1), accessed 2026-12-25
4. [OpenExo wiki: hip device build guide](https://wiki.theopenexo.org/hardware/hip-device/hip-device-build-guide), accessed 2026-12-25
5. [OpenExo wiki: safety overview](https://wiki.theopenexo.org/home/openexo-safety-overview), accessed 2026-12-25
