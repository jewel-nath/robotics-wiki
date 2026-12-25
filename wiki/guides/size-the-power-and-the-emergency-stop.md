---
type: guide
name: Size the power and the emergency stop
summary: How to choose the battery, its voltage, the fuses, the wires and the emergency stop of a robot from 1 to 80 kg, step by step with a table for each and a worked example, and what falls or rolls when the power goes.
tags: [safety, power-design]
keywords: [battery, lifepo4, li-ion, bms, fuse, wire-gauge, awg, contactor, emergency-stop, e-stop, stop-category, iso-13850, iec-60204, power-budget, runtime, regeneration, voltage]
question: How big must my robot's battery, fuses and wires be, and how does it stop in an emergency?
options: [damiao-dm-j, zltech-zlac8015d, rev-maxswerve, raspberry-pi, nvidia-jetson-orin]
recommendation: "Small servo robots: a 3-cell lithium pack at 12 V with its own converter for the computer. Robots from about 20 kg: an 8-cell LiFePO4 pack (22 to 29 V), charged only to 28 V, with a main fuse at the battery, one fuse a branch, and an emergency-stop button that cuts the motors through a contactor while the computer stays on."
evidence: researched
last_verified: 2026-12-23
---

# Size the power and the emergency stop

Most robots of this wiki leave their fuses and their stop button to you, and several have neither. This page goes through it in order. It is
for robots up to about 30 V. Above 60 V DC other rules begin, and an electrician.

**A lithium battery can start a fire, and a robot arm can break a finger.** If you are not sure of a step, ask somebody who has done it.

## 1. Add up the watts

| Part | Plan with |
|---|---|
| ESP32 or Teensy board | 1 W |
| [Raspberry Pi 5](../components/computers/raspberry-pi.md) with cameras | 10 W, but its converter must give 25 W |
| [Jetson](../components/computers/nvidia-jetson-orin.md) | its power mode: 25 W for an Orin Nano, 40 W for an Orin NX |
| 2D lidar, depth camera | 1 to 3 W each; a [Mid-360](../components/sensors/livox-mid-360.md) 6.5 W |
| Driving at 0.5 m/s | 0.3 W for each kilogram on a hard floor, 1.8 W on thick carpet, 1.1 W up a wheelchair ramp (computed, half lost in the drive) |
| An arm on bus servos, at work | 10 to 20 W, not standing still for free: they heat while they hold |
| An arm on CAN motors, held out | 20 to 60 W; measure it |

These are planning figures, not measurements, apart from the lidar and computers, whose pages have their sources. **Measure your robot** with a
watt meter in the battery lead as soon as it moves.

## 2. Choose the battery

**Energy in Wh = watts × hours ÷ 0.85.** The 0.85 is the part of a lithium battery that you should use. A robot that draws 100 W runs 2.5 hours
from 300 Wh (computed). [The calculator](../concepts/battery-run-time-and-peak-current.md) does it for your pack, and gives the peak current
at the empty pack, which is higher than at the full one.

| Kind | Take it for | Know |
|---|---|---|
| **LiFePO4** | anything from about 5 kg, near people and children | the calmest lithium kind; heavier; 3.2 V a cell |
| **Li-ion** (18650, 21700) | small and flying robots | lighter for the same energy; needs more care; 3.6 V a cell |
| Power-tool battery | a first test | good protection and charger inside; draws only what its electronics allow |
| Power station | computers in a lab robot | easy; its 230 V output wastes energy; motors that brake confuse it |
| Lead-acid | ballast that also gives power | [TidyBot++](../robots/tidybot.md) uses one so |

**Which one to buy:** [Batteries](../components/power/battery.md), with the rules for charging, storing and flying. Always with a
**[BMS](../components/power/bms.md)**, the board that watches every cell and switches off in time. Its rating in amps must be above your peak.

**Charge LiFePO4 above +5 °C only** [1]. A battery from a cold car goes indoors first.

## 3. Watch the voltage: "24 V" is not 24 V

| Pack | Empty | Most of the time | Full |
|---|---|---|---|
| 3 cells Li-ion, "12 V" | 9.9 V | 11 to 12 V | 12.6 V |
| 6 cells Li-ion | 20.4 V | 21.6 to 23.4 V | 25.2 V |
| 7 cells Li-ion, e-bike "24 V" | 21 V | 25 to 27 V | **29.4 V** |
| 8 cells LiFePO4, "24 V" | 22.4 V [1] | 25.6 to 26.8 V | 28.4 V, up to **29.2 V** |

Now compare it with what each part can stand:

| Part | Limit |
|---|---|
| [REV SPARK MAX](../components/motors/rev-maxswerve.md) | rated to 24 V, breaks above 30 V |
| [Livox Mid-360](../components/sensors/livox-mid-360.md) | 27 V |
| [Damiao](../components/motors/damiao-dm-j.md) DM-J4310 and DM-J4340, 24 V version | 15 to 32 V |
| Damiao DM-J8009P | 24 to 48 V |
| [ZLAC8015D](../components/motor-drivers/zltech-zlac8015d.md) | 24 to 48 V |
| [Feetech STS3215](../components/motors/feetech-sts3215.md), 12 V version | 14 V |
| [Dynamixel](../components/motors/robotis-dynamixel-x.md) XM430, XM540 | 10 to 14.8 V |
| Dynamixel XL430 | 12.0 V by its sheet, which still recommends a 3-cell pack |
| Raspberry Pi 5 | 5.1 V, exactly |

**Stop charging an 8-cell LiFePO4 pack at 28.0 V,** 3.5 V a cell. You lose a few per cent of the energy. In return the parts live longer, and
the battery has room for step 7.

## 4. Fuses protect wires

- **One main fuse right at the battery's plus pole.** Everything before it can burn.
- **One fuse for each branch:** left arm, right arm, base, lift, computer. A blown one tells you where the fault is.
- **Size:** about 1.25 times the branch's normal current, and never more than its wire can carry. A bigger fuse is not a repair.
- **Fuse and wire together:** [the calculator](../concepts/wire-voltage-drop-and-fuse.md) takes current, length, voltage, bundle and heat.
- **Which fuse and which box:** [Fuses and fuse boxes](../components/power/fuse.md).
- **Read the voltage printed on it.** It must be above your full battery, for DC. Glass fuses for the mains are no good for a battery.

## 5. Wires

| Copper wire | Carries at most, short and in free air [2] | Drops at 20 A over 1 m, there and back |
|---|---|---|
| 20 AWG, 0.5 mm² | 11 A | 1.3 V |
| 18 AWG, 0.8 mm² | 16 A | 0.8 V |
| 16 AWG, 1.3 mm² | 22 A | 0.5 V |
| 14 AWG, 2.1 mm² | 32 A | 0.3 V |
| 12 AWG, 3.3 mm² | 41 A | 0.2 V |
| 10 AWG, 5.3 mm² | 55 A | 0.1 V |
| 8 AWG, 8.4 mm² | 73 A | 0.1 V |
| 6 AWG, 13.3 mm² | 101 A | 0.05 V |
| 4 AWG, 21.1 mm² | 135 A | 0.03 V |

The last column is computed for copper at 20 °C; a wire that has warmed up to 70 °C loses a fifth more. **Plan with half of the first figure.** It is a bold one: the machine standard IEC 60204-1 allows 12 AWG about
21 A in a closed channel and 26 A in free air of 40 °C ([table and sources](../concepts/wire-voltage-drop-and-fuse.md#the-math)). Several loaded pairs in one bundle bear less still. Take silicone wire where
it bends, and crimp the lugs: solder breaks where a wire moves. The plugs: [Power plugs and wire](../components/power/power-connector.md).

## 6. One converter for each kind of load

Which one, and when it must step up as well as down: [Voltage converters](../components/power/voltage-converter.md).

- **Computer:** its own converter from the battery, never from the servos' supply.
- **Servos:** their own converter or battery. One team watched a shared supply fall from 12.2 V to 0.3 V when an arm and the head moved
  together ([XLeRobot](../robots/xlerobot.md)).
- **Motors that take the battery's voltage** get it directly, through fuse and contactor.
- **All grounds meet in one place.** Motor current must not run home through a signal wire.

## 7. Braking gives energy back

A motor that slows the robot is a generator. The voltage rises until something takes the energy. A full battery, or a BMS that has just cut off,
takes none, and then the drivers fail. So stop charging early (step 3), fit the brake resistor that the driver's maker asks for, and never put a
diode or a [bench supply](../lab-tools/measuring/dc-power-supply.md) that cannot take current between motors and battery.

## 8. The emergency stop

A big red button, within reach, that needs **no software** to work. Machine safety knows two right ways [3]:

| Question | Category 0: cut | Category 1: stop, then cut |
|---|---|---|
| What happens | the power to the motors goes at once | the drivers brake and hold, a timer cuts the power about a second later |
| Take it for | light robots that cannot hurt or drop anything | bases that roll on, and arms that would fall |
| If the software hangs | the same | the timer still cuts |

Stopping and leaving the power on (category 2) is no emergency stop [3].

**How to build it,** with the parts from [Emergency stop parts](../components/power/emergency-stop.md):

1. **Wire the button on its normally closed contact,** so that a press, a broken wire and a loose plug all stop the robot.
2. **Let it hold a contactor closed** that carries the motors' current. The button itself carries only the coil. An Albright SW80 carries 100 A
   all day and breaks 600 A at 48 V DC [4]. A car relay is made for 14 V: at 28 V its contacts can weld.
3. **Letting the button out must not start the robot.** A second button closes the contactor again. **Stop the programs before you press that one:**
   if they went on asking for speed, the wheels may [race](../concepts/pid-control.md#common-mistakes).
4. **Keep the computer, the radio and the sensors on.** The robot can then say what happened. A
   [current monitor](../components/sensors/current-sensor.md) shows how full the pack is and which branch took too much.
5. **A [wireless stop](../components/communication/rc-receiver.md) comes on top,** never instead. Losing the radio must also stop the robot.

**What the wiki's robots do:** YOR cuts everything with one normally closed button. OpenAMRobot has two that cut the motors through relays.
Nori's stop stays latched until somebody resets it. AlohaMini and most robots on bus servos have none: add one between supply and servos.

**A robot that you sell, or that works among strangers,** needs certified parts and a risk assessment instead of this list:
[arch-safety](../../skills/arch-safety/SKILL.md) goes through both.

## 9. What moves after the stop?

Go through your robot with this list **before** you need it.

| Part | With the power off |
|---|---|
| Wheels with gears or hub motors | **roll on.** From 0.8 m/s on a hard floor up to about 2 m, and down any ramp (computed with 1.5 % rolling resistance) |
| Arms on servos or CAN motors | **fall**, slowly on servos, fast on CAN motors |
| A gripper | lets go, or stays shut, by its gears. Know which |
| A desk column or fine lead screw | holds |
| A belt, a rack, a ball screw | **falls** without a brake |

If an arm can fall on somebody, use category 1, a rest pose, a spring or a brake. If the base can roll into somebody, use category 1 or motors
with a parking brake.

## 10. A worked example

A robot of 35 kg with two CAN arms, two hub motors and an Orin NX (all figures computed or planned as above):

| Step | Result |
|---|---|
| Watts | computer 40, sensors 10, arms 2 × 40, driving on carpet a third of the time 20, drivers and losses 15: **165 W** |
| Battery for 3 hours | 165 × 3 ÷ 0.85 = **580 Wh**: 8 LiFePO4 cells of 24 Ah |
| Peak | base 2 × 15 A, arms 2 × 10 A, computer 2 A: about **50 A** for seconds |
| BMS, main fuse, main wire | 80 A, because the empty pack must give 58 A for the same watts; 60 A; 4 AWG by the half rule of step 5, and 6 AWG only if it is short and lies free |
| Branches: fuse and wire | base 30 A on 8 AWG, each arm 15 A on 14 AWG, computer 5 A on 18 AWG |
| Stop | category 1: the driver's stop input at once, contactor after 1 s |

## Before the first power-on

- Measure from plus to minus with a meter: no short circuit, no swapped wires.
- **First power from a lab supply with a low current limit,** not from the battery.
- Wheels off the ground, arms free to fall on something soft, one person at the button.
- Press the stop **while it moves**, before you teach it anything else. Then once a week.

<!-- papers:start -->
## Papers

- **[Emergency stop of a humanoid](../papers/safety.md#emergency-stop-of-a-humanoid),** 2026: Plan what the body does after the stop: a standing robot without power falls, so lower it first while it still has its balance.
<!-- papers:end -->

## Sources

1. [Victron: Lithium Smart battery manual, technical data](https://www.victronenergy.com/media/pg/Lithium_Battery_Smart/en/technical-data.html), accessed 2026-12-23
2. [PowerStream: wire gauge and current limits](https://www.powerstream.com/Wire_Size.htm), accessed 2026-12-23
3. [Machinery Safety 101: emergency stop categories, after ISO 13850 and IEC 60204-1](https://machinerysafety101.com/2010/09/27/emergency-stop-categories/), accessed 2026-12-23
4. [Albright: SW80 DC contactor](https://www.albrightinternational.com/products/sw80/), accessed 2026-12-23
