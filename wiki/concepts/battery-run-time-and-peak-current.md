---
type: concept
name: Battery, run time and peak current
summary: How many hours a pack lasts, and the amperes it must give when all motors pull at once and it is nearly empty, which is what trips a BMS and resets the computer; with a calculator.
tags: [power-design, safety]
keywords: [battery, run-time, runtime, capacity, watt-hour, amp-hour, c-rate, peak-current, bms, lifepo4, li-ion, voltage-sag, brownout, calculator]
area: power
calculator: tools/calc/battery.py
prerequisites: []
related: [size-the-power-and-the-emergency-stop, battery, bms, wire-voltage-drop-and-fuse]
evidence: researched
last_verified: 2026-12-30
---

# Battery, run time and peak current

A pack is chosen by two numbers. The energy says how long the robot runs. The peak current says whether it runs at all when both arms lift and the base starts.

## The idea

**Energy** is capacity times voltage: amp-hours times volts gives watt-hours. Divide by the watts of the robot, and keep a part for old age and cold.

**Current** is watts divided by volts. Converters and motor drivers take the same watts from an empty pack as from a full one, so they pull **more** amperes at the end. That is the
moment when the BMS switches off, all at once.

**C** is the current for each amp-hour: 1C empties the pack in an hour [1]. A pack of 24 Ah that may give 2C gives 48 A.

## The math

| Symbol | Is | Unit |
|---|---|---|
| Q | capacity | Ah |
| V, V₀ | nominal voltage, and voltage of the empty pack under load | V |
| P, P₁ | average and peak power of the robot | W |
| u | usable part of the capacity | 1 (85 % is 0.85) |

```text
energy (Wh)         = Q · V
run time (h)        = Q · V · u / P
peak current (A)    = P₁ / V₀
peak rate (C)       = P₁ / V₀ / Q
```

## Worked example

The robot of 35 kg from [Size the power and the emergency stop](../guides/size-the-power-and-the-emergency-stop.md#10-a-worked-example): 165 W on average, about 1,300 W when base and arms pull
together, on 8 LiFePO4 cells of 24 Ah that are empty at 22.4 V:

```bash
python tools/calc/battery.py --average-power 165 --peak-power 1300 --capacity 24 --nominal-voltage 25.6 --empty-voltage 22.4
```

```text
average power         165 W
peak power            1300 W
capacity              24 Ah
nominal voltage       25.6 V
empty voltage         22.4 V
usable                85 %  (assumed)

run time              3.17 h
energy                614 Wh
average current       6.45 A
peak current          58.0 A
peak rate             2.42 C
capacity for an hour  7.58 Ah
```

**Three hours, as wanted. But 58 A at the end:** a BMS for 60 A has no room left. Take a larger one, or limit the motors' current in their drivers.

## A walking robot

**Plan 20 to 30 W for each kilogram of a small robot dog that walks.** The power here is the energy that was used divided by the time (computed), so it holds for the way in which each maker walked:

| Dog | Mass | From | Average | For each kg |
|---|---|---|---|---|
| [Q8bot](../robots/q8bot.md), 8 servos | 0.22 kg | 60 % of 2,000 mAh at 3.7 V in an hour, **measured**, 650 m walked [2] | 4.4 W | 20 W |
| [Mini Pupper 4](../robots/mini-pupper.md), 12 servos, an ESP32-S3 | 0.41 kg | 650 mAh, 3 cells, about 45 minutes, stated [3] | 9.6 W | 23 W |
| the same legs with a Raspberry Pi 5 | 0.63 kg | 3,400 mAh, 3 cells, about 120 minutes, stated [3] | 19 W | 30 W |
| [HyperDog](../robots/hyperdog.md), 12 strong servos, a Jetson | 5 kg | 8.8 Ah at 8.4 V, about 50 minutes, stated [4] | 89 W | 18 W |

- **A stated time is a time for gentle walking.** Petoi's guide gives its Bittle more than an hour for stepping in place and less than half an hour for running, from one pack [5].
- **The peak is another world.** A dog of 1.5 kg with twelve STS3215 stands with at most 0.58 A at 12 V, measured [6]. All twelve blocked ask for 32 A (computed, 12 x 2.7 A). Size plugs, fuse and cells for the fall and not for the walk.
- **A pack that is too weak shows up as a fault of the bus:** [bus errors when it stands up](../guides/find-a-fault.md#a-legged-robot-gets-bus-errors-when-it-stands-up).

## In practice

- **Measure the average** with a watt meter in the battery lead, over an hour of real work.
- **The peak of motors** is stall current times voltage, for all that can stall together. An oscilloscope or a [current sensor](../components/sensors/current-sensor.md) that keeps the highest value shows
  the true one.
- **Leave a quarter free** between the peak and the lowest limit on the way: pack, BMS, plug, fuse and [wire](wire-voltage-drop-and-fuse.md).
- **A maker's figure for peaks has a time.** "40 A" may mean five seconds. Look at our list of [batteries](../components/power/battery.md).
- **What the sum leaves out:** the voltage sags under load by the pack's own resistance, most of all when it is cold or old. Capacity shrinks with high current [1]. Current that flows for a few milliseconds
  into empty capacitors is not in it either.

## Common mistakes

- **mAh compared across voltages.** 10,000 mAh at 3.7 V is 37 Wh; at 24 V it is 240 Wh. Compare watt-hours.
- **The average current used for the BMS.** The robot then stops at the first door sill.
- **Motors and computer on one thin line.** The voltage dips, and the computer restarts. Give it [its own converter](../guides/size-the-power-and-the-emergency-stop.md#6-one-converter-for-each-kind-of-load).
- **100 % planned.** Emptying a pack each time wears it out, and an arm falls when the BMS cuts.

## Sources

1. [MIT Electric Vehicle Team: a guide to understanding battery specifications](https://web.mit.edu/evt/summary_battery_specifications.pdf), accessed 2026-12-25
2. [Q8bot paper, section on the running time](https://arxiv.org/abs/2508.01149), accessed 2026-12-30
3. [CNX Software: Mini Pupper 4, batteries and running times](https://www.cnx-software.com/2026/12/21/mini-pupper-4-a-12-dof-robot-dog-with-esp32-s3-arduino-uno-q-or-raspberry-pi-5/), accessed 2026-12-30
4. [HyperDog paper](https://arxiv.org/abs/2209.09171), accessed 2026-12-30
5. [Petoi: battery guide](https://guide.petoi.com/technical-support/battery), accessed 2026-12-30
6. [OpenRoboticDog-RL: hardware, measured current](https://github.com/jounw/OpenRoboticDog-RL/blob/675423972882234419d6efd05e1e7975901290e4/rl/docs/HARDWARE.md), accessed 2026-12-30
