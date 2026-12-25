---
type: part
name: Emergency stop parts
summary: "The red button, the contactor or relay behind it, the green button that starts again and the diode across the coil: what they must cut and what must stay on, how to choose them for 12 V and 24 V robots, and why a button from a hobby shop, or a certified one alone, is not a certified safety function."
tags: [safety, power-design]
keywords: [emergency-stop, e-stop, estop, mushroom-button, contactor, relay, normally-closed, iso-13850, iec-60947-5-5, direct-opening, safety-relay, albright, sw80, schneider, automationdirect, gcx3131, xb4bs8442, kill-switch, start-button, reset-button, push-button, diode, flyback-diode, 1n4001, coil, relay-socket, 12v-relay, 782-2c-12d]
kind: emergency-stop
alternatives: [fuse]
evidence: researched
last_verified: 2026-12-25
---

# Emergency stop parts

Two parts: a red button that locks when somebody hits it, and a switch for large currents that opens when the button does. Two small ones
complete them: a green button that closes the switch again, and a diode across its coil. The guide says
[how to wire them](../../guides/size-the-power-and-the-emergency-stop.md#8-the-emergency-stop) and what falls or rolls afterwards. This page is
about which ones to buy.

> **A hobby button is not a certified safety function.** Neither is a certified button on a home-made circuit: what counts is the whole chain of
> button, wiring, switch and reset, judged for the risk of that robot. With these parts you make your own robot safer in your own room. A robot that you sell, or that works among
> other people, needs a risk assessment and certified parts: [arch-safety](../../../skills/arch-safety/SKILL.md).

**It is the last line, not the first.** By the standards an emergency stop is an addition to guards and safe design and never takes their place [1].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Voltage limit (V) | Rated current (A) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| GCX3131 | AutomationDirect | — | — | screw terminal | [$12](https://www.automationdirect.com/adc/shopping/catalog/pushbuttons_-z-_switches_-z-_indicators/emergency_stop_pushbuttons/gcx3131), 2026-12-24 | [2026-12-24](https://cdn.automationdirect.com/static/specs/cutsheet/gcx3131_cutsheet.pdf) | One normally closed contact, 22 mm hole, IP65. More contact blocks can be added |
| Harmony XB4BS8442 | Schneider Electric | 125 | 0.55 | screw terminal | [$91.51](https://www.digikey.com/en/products/detail/schneider-electric/XB4BS8442/17177727), 2026-12-24 | [2026-12-24](https://www.digikey.com/en/products/detail/schneider-electric/XB4BS8442/17177727), a seller's figures | One normally closed contact, 22 mm hole, IP66 and more. 0.55 A is at 125 V DC |
| SW80 | Albright International | 48 | 100 | M8 stud | — | [2026-12-24](https://www.albrightinternational.com/products/sw80/) | Breaks 600 A at 48 V. The coil is ordered for 6 to 240 V. The version with blowouts goes to 96 V. In USD only copies by others were found |
| V23134-J1053-D642 (1-1393304-1) | TE Connectivity | 24 | 70 | faston | [$12.09](https://www.digikey.com/en/products/detail/te-connectivity-potter-brumfield-relays/1-1393304-1/5338685), 2026-12-24 | [2026-12-24](https://www.digikey.com/en/products/detail/te-connectivity-potter-brumfield-relays/1-1393304-1/5338685), a seller's figures | 24 V is the nominal voltage of its contact. The coil takes 1.8 W and closes at 14.4 V |
| 782-2C-12D | AutomationDirect | 28 | 15 | — | [$7.50](https://www.automationdirect.com/adc/shopping/catalog/relays_-z-_timers/electro-mechanical_relays/782-2c-12d), 2026-12-25 | [2026-12-25](https://cdn.automationdirect.com/static/specs/78relays.pdf) | Keep the door of its test button open, or the red button does nothing. 15 A is for a load without a coil. Its coil has 177 Ω and closes from 9.6 V |
| 782-2C-SKT | AutomationDirect | — | — | screw terminal | [$5](https://www.automationdirect.com/adc/shopping/catalog/relays_-z-_timers/relay_-a-_timer_sockets/782-2c-skt), 2026-12-25 | [2026-12-25](https://cdn.automationdirect.com/static/specs/78relays.pdf) | For wire of 12 to 20 AWG, on a 35 mm rail or screwed down. The clips that hold the relay come with it |
| GCX3102 | AutomationDirect | — | — | screw terminal | [$5.75](https://www.automationdirect.com/adc/shopping/catalog/pushbuttons_-z-_switches_-z-_indicators/pushbuttons/gcx3102), 2026-12-25 | [2026-12-25](https://cdn.automationdirect.com/static/specs/cutsheet/GCX3102_cutsheet.pdf) | One normally open contact, closed only while it is pressed. 22 mm hole, IP65 |
| 1N4001 diodes, 10 pieces (755) | Adafruit | 50 | 1 | — | [$1.50](https://www.adafruit.com/product/755), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/755) | Adafruit names it for coils, relays and DC motors. The ring on it points to plus |
<!-- models:end -->

## What the switch must cut

| Cut | Keep on |
|---|---|
| **the power of every motor:** wheels, arms, lift, tools, also those with a converter of their own | the computer, the radio and the sensors, so that the robot can say what happened |
| in the plus lead, behind the main fuse and before the branches | the brakes that hold when they have no current: they close by themselves |

**A robot whose arms fall without power** should brake first and be cut about a second later (category 1 in the guide). A gripper that lets go
drops what it holds. Decide it before you wire it.

**It works without software.** [MOSS](../../robots/moss.md) reads its button with a microcontroller, and its own list says "Logic input only; not in the
motor-power path" [2]. That is a useful stop button, and no emergency stop.

## Which one

| Robot | Button | Switch |
|---|---|---|
| Small robot or servo arm on 12 V, up to about 10 A | GCX3131 or its like | the relay 782-2C-12D in its socket, with the green button GCX3102 and a diode 1N4001. [How they are wired](../../../playbooks/electronics.md#the-example-robot) |
| Small robot on 24 V | the same | the truck relay with a 24 V coil |
| Base and arms, 24 V and 48 V, from about 20 kg | the same, or Schneider's | SW80 contactor, coil in the pack's voltage |
| For other people, for sale | certified, two channels | a safety relay and two contactors, planned by somebody who knows how |

[YOR](../../robots/yor.md) leads the whole battery current through the normally closed contact of its button [3]. It works while the contact is made for that
current. A contactor is the better way from about 10 A.

**A good button** locks when pressed, opens its contact by the push itself and not by a spring, and shows that with an arrow in a circle on the
contact [4]. The standard for such buttons, IEC 60947-5-5, has a new edition of 2026 [5].

## Using it

Lines without a source number are the wiki's own advice.

- **Normally closed contact,** so that a cut wire stops the robot too.
- **Letting it out must not start anything.** That takes a second, deliberate act [1]: a green button, or a command after the robot has checked itself.
- **Direct current is harder to break than alternating current.** Schneider's contact is made for 6 A AC, but only 0.55 A at 125 V DC [6]. For its
  coil that is enough. AutomationDirect's sheet names no current at all [7]: ask.
- **A contactor for its voltage.** The SW80 without blowouts is for 48 V, with them for 96 V. It breaks 600 A at 48 V [8].
- **A diode or its like across the coil,** or the button burns. Albright offers it built in [8]. A small relay takes a 1N4001: 1 A, 50 V [10]. Its ring
  goes to plus. The wrong way round it is a short circuit as soon as the start button is pressed.
- **Where a hand finds it without looking:** on two sides of a base, and on the table beside an arm.
- **Test it once a week, with the robot moving.**

## Traps

- **The relay's own test button defeats the red one.** The 782-2C-12D has a small button that closes its contacts by hand, without any power on the coil, and a little door that holds the
  button down [9]. With that door shut the motors stay on, whatever the red button does. Leave it open, look at it before each test of the stop, and never press the
  button while the wheels stand on the floor.
- **A 12 V relay on an almost empty battery.** The 782-2C-12D closes from 80 % of 12 V, which is 9.6 V, and may have 13.2 V at most [9]. Three lithium cells give 12.6 V
  full and 9 to 10 V when empty: then it no longer closes, though a closed one stays closed. Charge, and do not look for a fault in the wiring.
- **15 A on the relay is not 15 A of motor.** The 782-2C-12D bears that at 28 V DC with a load without a coil. For motors its maker names a rating for alternating current only, and 1,000 switchings [9].
  Stay well below: about 10 A is our own judgement. Look at how it wears in the weekly test.
- **Car relays for 12 V.** At 24 V their contacts can weld shut, and then nothing stops. Take one that is made for 24 V.
- **A stop in an app or a ROS topic** fails with the program, the network or the battery of the phone. [OhhO Omnibot](../../robots/ohho-omnibot.md) has
  only that.
- **Copies.** Much of what is sold as "for Albright SW80" is an aftermarket part. For this place buy the real one.
- **The button cuts the bus supply only.** Look for the arm that is fed by a second converter.
- **Capacitors behind the switch** keep small motors alive for a moment. Measure how long.

## Alternatives

- **The "safe torque off" input** of a better motor driver does the cutting inside the driver. Read in its manual what it is certified for.
- **A wireless stop** as an addition, never alone.
- **A power switch** turns a robot off, but nobody finds it in a hurry.

## Sources

1. [Machinery Safety 101: emergency stop, what is so confusing about that?](https://machinerysafety101.com/2009/03/06/emergency-stop-whats-so-confusing-about-that/), accessed 2026-12-24
2. [MOSS bill of materials](https://github.com/metrox-eth/moss/blob/main/BOM.md), accessed 2026-12-24
3. [YOR: wiring and final assembly](https://build.yourownrobot.ai/4.-wiring), accessed 2026-12-24
4. [RS DesignSpark: emergency stops, EN 13850 and EN 60947-5-5](https://www.rs-online.com/designspark/emergency-stops-stop-switches-en-13850-and-en-60947-5-5), accessed 2026-12-24
5. [IEC 60947-5-5:2026, sample pages with contents and scope](https://cdn.standards.iteh.ai/samples/iec/iec-60947-5-5-2026/b214aa7594c5441a9911d284243cb30d/iec-60947-5-5-2026.pdf), accessed 2026-12-24
6. [DigiKey: Schneider Electric XB4BS8442](https://www.digikey.com/en/products/detail/schneider-electric/XB4BS8442/17177727), accessed 2026-12-24
7. [AutomationDirect: GCX3131 cut sheet](https://cdn.automationdirect.com/static/specs/cutsheet/gcx3131_cutsheet.pdf), accessed 2026-12-24
8. [Albright: SW80 contactor](https://www.albrightinternational.com/products/sw80/), accessed 2026-12-24
9. [AutomationDirect: relays and sockets of the 78 series, figures of the 782](https://cdn.automationdirect.com/static/specs/78relays.pdf), accessed 2026-12-25
10. [Adafruit: 1N4001 diodes](https://www.adafruit.com/product/755), accessed 2026-12-25
