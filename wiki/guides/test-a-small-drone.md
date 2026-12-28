---
type: guide
name: Test a small drone before it flies free
summary: What the propellers of a 25 to 100 g drone can do to skin and eyes, which test stand shows what and what it hides, ten tests in order from the first volt to a failure in the air, the states its program needs, and how to measure a hover without a laboratory.
tags: [safety, flight-control, beginner-friendly]
keywords: [drone, quadcopter, propeller-injury, eye, safety-glasses, test-stand, thrust-stand, tether, gimbal, first-flight, failsafe, link-loss, state-machine, arming, kill-switch, hover-accuracy, apriltag, checklist, indoor]
question: How do I test a small drone so that nobody gets hurt and nothing breaks?
options: [small-drone-motor, battery, optical-flow, apriltag]
recommendation: "Glasses for everybody in the room whenever a motor can turn. Bench without propellers, thrust of one motor, one axis on a rod, four short strings, then free flight in a net, 0.5 m above foam. Two kinds of stop: one press lands, a second one cuts the motors. Try every fault without propellers before the first take-off."
evidence: researched
last_verified: 2026-12-28
---

# Test a small drone before it flies free

> **This is no risk assessment, and nothing here is certified.** It gives the facts for one. What the law asks is another question: in some countries every drone needs a permit, small or not. For Bangladesh see [the import guide](import-electronics-into-bangladesh.md#drones).

For drones of 25 to 100 g that somebody built or programmed. Figures without a number in brackets are the wiki's own advice or computed by it, and were not measured.

## What the blades do

| What | Found |
|---|---|
| **Skin** | the speed of the blade's tip decides, not its length or its rpm. Above 25 m/s minor abrasions, above 60 m/s minor cuts, on the skin of unborn calves as a stand-in [1] |
| **Eyes** | blades of toy helicopters at 16 to 25 m/s scratched the cornea in every one of 25 tests on donated eyes; nothing worse was found [2] |
| **Children** | of 26 in US emergency rooms 58 % were hurt at head or face. A third were hurt without a touch of the drone, for example while they fetched it [3] |

Tip speed = π · diameter · turns a second. The 45 mm propellers of a Crazyflie reach 56 m/s at full power (from Bitcraze's rpm [4]), the 31 mm ones of a StampFly 54 m/s in a hover (from its bench [8]). **That is above the speed at which eyes were tested.** A larger propeller turns more slowly for the same thrust, and
is the kinder one.

**So:** glasses for everybody in the room, on the bench too. Hair tied back. No face above the drone or in the plane of its blades. Never land it towards a person or catch it. One pilot, with a thumb on Stop.

## Two kinds of stop

One press **lands**. A second press **cuts the motors**. Below 10 cm the first one may cut at once. The last stop is the plug of the battery, so it must be reachable when the drone lies on its back. This follows the ladder of the StampFly's authors [5].

## The states its program needs

`start → self-test → ready → armed → take-off → flying → landing → ready`, and from anywhere `stopped`, which stays until a person clears it.

| Event | Do | Starting values |
|---|---|---|
| Somebody asks to arm | only when it is calibrated, level, the battery is fine and the link fresh; otherwise say why in words | tilt under 15 to 20° |
| Sticks are old | treat them as centred | 0.2 s [6] |
| The link is lost | hold level and height, then land | 0.5 s, or 2 s with height hold [6] |
| The battery is low | warn, then land | 3.34 V for 2 s under load [6] |
| It lies on its side, or is hit hard | stop | 70° [6]; 3 g [11] |
| Hover power, and it has not left the floor | stop, and say so | 1.5 s |
| A motor takes current and does not turn | stop | 0.3 s |
| The distance sensor is silent | sink slowly by less thrust | |
| The flow sensor is silent | hold level and height, no place; land | 5 s |
| It is too high | sink | a limit of 1.2 to 2 m indoors |
| The flight task hangs | **a hardware timer** switches the PWM off | 20 to 50 ms |
| It restarted | never arm by itself; tell the reason of the reset | |

Which of the open programs do what: [the comparison](choose-a-flight-firmware-for-an-esp32.md#what-each-does-when-something-fails).

## Stands, and what they hide

| Stand | Shows | Hides |
|---|---|---|
| Motor upside down on a tin on a kitchen scale, blowing up | thrust, grams for each watt | how fast the motor follows |
| A rod through one axis | wrong signs, P and D | lift, the other axes; friction hides small oscillation |
| Four strings of 15 cm to a base [7] | take-off, wrong signs, the first hover | holding a place |
| Net and foam floor, 2 x 2 x 2 m | flight | nothing |

- **The rod must go through the centre of mass.** A distance d beside it makes a pendulum of ω = √(m · g · d / I). For 60 g and 3.2 · 10⁻⁵ kg·m² (assumed) 5 mm give 9.6 rad/s, about as fast as the loop that you want to tune; 1 mm gives 4.3. It must stop in any position when you let go.
- **On the scale tape the cables to its tray only.** Taped to the table as well, they moved the zero by 3 g on one bench [8]. Keep wires out of the side where the air goes in. The same propeller gave 4 % less on another day [8].

## Ten tests in order

No step before the one above has passed. **Steps 1 to 3 without propellers.** The pass marks are the wiki's own: change them for your drone, but write them down before the test.

| # | Test | Passes when |
|---|---|---|
| 1 | Laboratory supply with a limit of 0.5 A, 3.0 to 4.2 V | 3.3 V stays within 3 %, nothing gets warm |
| 2 | Plug in and reset, 20 times | no motor twitches; each one alone turns the right way at the right corner |
| 3 | Every fault of the table above: phone off, sensor covered, low voltage, a task that hangs | the right thing happens, and it says so |
| 4 | Thrust of one motor at 3.3, 3.5 and 3.8 V, on the scale | four of them lift twice the weight; motors of one kind within 10 % |
| 5 | Full power for 30 s, bolted down, behind a clear box | 3.3 V never below 3.2, no restart, motors under 60 °C |
| 6 | Log the motion sensor, bolted to soft foam, power in steps | [no clipping](../components/sensors/imu.md#what-a-drones-vibration-does); no peak that stays put below 80 Hz |
| 7 | One axis on the rod: turning speed first, then angle | a push of 20° is gone in half a second, without ringing |
| 8 | Four strings: arm only; light on its feet; a hop of 5 to 10 cm; hover for 20 s | no lean, no slow turn, no growing swing |
| 9 | First free flight: net, foam, 0.5 m, 10 s, height hold | it stays within 10 cm of its height and lands by itself |
| 10 | Faults in the air at 0.5 m, a second person ready | it lands by itself, three times of three |

**Count on days, not on an evening.** The StampFly's authors plan 4 to 6 hours for the bench and 4 to 6 for the first eleven flights [5].

**It does not fly well?** Go in this order: the real rate of the motion sensor, the right voltage of the motors, their direction, the filter of the derivative, loose motors, and only then the gains [9]. [How far gains can go](../concepts/pid-control.md#a-drone-with-brushed-motors).

## Measure the hover without a laboratory

- **A camera on a shelf and an AprilTag of 5 cm on the drone.** Against motion capture such a set-up was wrong by 12 mm at 1280 x 720 and 16 mm at 640 x 480 (median, after a fixed offset of 46 mm was taken away; the camera sat on a robot's arm) [10].
- **Never by the drone's own log:** [it agrees with itself](../components/sensors/optical-flow.md#using-it).
- **Speed of a propeller:** record its sound with a phone and look at the spectrum. With two blades, rpm = Hz · 30.
- **Flight time:** hover at 1 m and stop the watch when it lands by itself. Weigh drone and cell, and note the room's temperature.

## The battery

Small, and enough to set fire to what lies beside it. Charge it off the drone, with somebody in the room, and never after a crash before you have looked at it: [one cell for a small drone](../components/power/battery.md#one-cell-for-a-small-drone).

## Sources

1. [Duma and others: injury threshold for drone blades, 2021, abstract](https://doi.org/10.1007/s10439-021-02759-2), accessed 2026-12-28
2. [Eye injury risk of toy helicopter blades, 2012, abstract](https://pubmed.ncbi.nlm.nih.gov/22846260/), accessed 2026-12-28
3. [Injuries of children by drones in US emergency rooms, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8171217/), accessed 2026-12-28
4. [Bitcraze: PWM to thrust, with rpm](https://www.bitcraze.io/documentation/repository/crazyflie-firmware/master/functional-areas/pwm-to-thrust/), accessed 2026-12-28
5. [StampFly Ecosystem: hardware check-out, with the limits of its firmware](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/blob/527d736ca04ba65fb7afea937fea37074400c05b/firmware/vehicle/docs/hardware_checkout.md), accessed 2026-12-28
6. [tinyflight: parameters of its safety logic](https://github.com/hybridgroup/tinyflight/blob/34d20854c11f0a6f933d54c3404d0c26d5c4dade/pkg/params/params.go), accessed 2026-12-28
7. [tinyflight: first flight in four steps](https://github.com/hybridgroup/tinyflight/blob/34d20854c11f0a6f933d54c3404d0c26d5c4dade/docs/joystick.md), accessed 2026-12-28
8. [stampfly-motor-autotest: notes of a thrust bench](https://github.com/kouhei1970/stampfly-motor-autotest), accessed 2026-12-28
9. Flix, [troubleshooting](https://github.com/okalachev/flix/blob/master/docs/troubleshooting.md) and [how it was made](https://habr.com/en/articles/814127/), accessed 2026-12-28
10. [AprilTags against motion capture](https://arxiv.org/abs/2610.06215), accessed 2026-12-28
11. [StampFly Ecosystem: parameters of its firmware](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/tree/527d736ca04ba65fb7afea937fea37074400c05b/firmware/vehicle), accessed 2026-12-28
