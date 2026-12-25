---
type: guide
name: Choose a base and its motors
summary: Which wheels, motors, drivers and casters a wheeled robot of 1 to 80 kg needs - gear motors, bus servos, direct-drive wheels, hub servo motors, hoverboard wheels or swerve modules - with a rule to size them and what a pair of each can pull.
tags: []
keywords: [mobile-base, wheels, motors, hub-motor, gear-motor, swerve, omni, mecanum, casters, differential-drive, torque, sizing, ramp, carpet, amr]
question: Which wheels and motors should my robot's base have?
options: [dc-gear-motor, feetech-sts3215, waveshare-ddsm115, hoverboard-hub-motor, zltech-zllg, rev-maxswerve]
recommendation: "Two driven wheels and casters, unless the task needs sideways driving: 37 mm gear motors with encoders up to about 6 kg, two Waveshare DDSM115 wheels up to 12 kg, two ZLTECH hub motors with one ZLAC8015D driver from 12 to 50 kg; three or four swerve modules when a heavy two-armed robot must move in any direction."
evidence: researched
last_verified: 2026-12-23
---

# Choose a base and its motors

For a robot that rolls indoors: on tile, wood and carpet, over door sills and up a wheelchair ramp. Outdoor robots need more of
everything.

**You want a small first robot and no choices?** [Parts for a small driving robot](parts-for-a-small-driving-robot.md) is one list to order.

## Short answer

| Your robot weighs | Take | Motors and driver cost about |
|---|---|---|
| up to 2 kg | two [N20 gear motors](../components/motors/dc-gear-motor.md) with encoders, one ball caster | $35 |
| 2 to 6 kg | two 37 mm [gear motors](../components/motors/dc-gear-motor.md) with encoders, one caster | $40 to $130 |
| 5 to 12 kg | two [Waveshare DDSM115](../components/motors/waveshare-ddsm115.md) wheels, one or two casters | $130 |
| 12 to 50 kg | two [ZLTECH hub motors](../components/motors/zltech-zllg.md) on one [ZLAC8015D](../components/motor-drivers/zltech-zlac8015d.md), two casters | $220 and the driver |
| the same, very little money | two [hoverboard wheels](../components/motors/hoverboard-hub-motor.md) on an ODrive or on their own board | $60 and up |
| 30 to 100 kg, and it must drive sideways | three or four [swerve modules](../components/motors/rev-maxswerve.md) | $1,700 to $2,200 |

## First: must it drive sideways?

Two driven wheels and a caster are cheaper, stronger and count their way better. A base that moves in any direction parks an arm in front of
a shelf without shuffling. The one published test found 9 of 10 successes for such a base against 4 of 10 for a normal one, on one task
([TidyBot++](../robots/tidybot.md)). Take it for two-armed work at tables and shelves, not for carrying or mapping.

| Kind | Good | Bad | Robots |
|---|---|---|---|
| Two driven wheels, casters | cheap, strong, good odometry | cannot slide sideways | [TurtleBot3](../robots/turtlebot3.md), [AhaRobot](../robots/aharobot.md), [OpenAMRobot](../robots/openamrobot.md) |
| Three or four [omni wheels](../components/mechanical/wheel-caster.md) | sideways for little money | bumpy, slips, weak on carpet | [LeKiwi](../robots/lekiwi.md), [AlohaMini](../robots/alohamini.md) |
| Four [mecanum wheels](../components/mechanical/wheel-caster.md) | sideways, easy to buy | needs a flat floor with all four wheels on it; loses its way | [KUKA youBot](../robots/kuka-youbot.md), [OHHO OmniBot](../robots/ohho-omnibot.md) |
| Swerve modules | sideways on rubber tyres, strong | two motors a wheel, dear | [MABEL](../robots/mabel.md), [YOR](../robots/yor.md) |
| Tracks | climbs small things | scrubs the floor when it turns | [MOSS](../robots/moss.md) |

## Size the motors

**The rule** (computed): a robot needs about **1.6 N of push for each kilogram on a hard floor and 3.1 N on carpet.** That covers rolling, a
1:12 wheelchair ramp and a start of 0.5 m/s² together. It assumes a rolling resistance of 3 % on hard floors and 18 % on thick carpet,
planning figures on the safe side that nobody measured for your robot.

A pair of wheels pushes with 2 × torque ÷ wheel radius. Use the torque a motor gives **all day**, not the stall torque.
[The calculator](../concepts/size-a-drive-motor.md) takes your own ramp, wheel and carpet, and [another one](../concepts/wheels-and-odometry.md) gives the speed of each wheel.

| Two of these | Torque all day | Push | Carries on carpet | Speed |
|---|---|---|---|---|
| N20, 150:1, 65 mm wheel | 0.04 N·m | 3 N | 1 kg (1.7 kg on hard floors) | 0.6 m/s |
| 37 mm, 30:1, 65 mm wheel | 0.34 N·m | 21 N | 7 kg | 0.8 m/s |
| [STS3215](../components/motors/feetech-sts3215.md) 12 V, 100 mm wheel | 0.98 N·m | 39 N | 13 kg | **0.16 m/s** |
| DDSM115 | 0.96 N·m | 38 N | 12 kg | 0.6 m/s |
| ZLLG50, 130 mm | 3 N·m | 92 N | 30 kg | 1.8 m/s |
| ZLLG65-L, 170 mm | 5.5 N·m | 129 N | 42 kg | 1.8 m/s |
| ZLLG65-4096, 170 mm | 6 N·m | 141 N | 46 kg | 1.4 m/s |
| ZLLG55-ASM500, 140 mm | 8.5 N·m | 243 N | 79 kg | 1.2 m/s |
| Three MAXSwerve modules, 40 A a motor | 5.5 N·m a wheel | 430 N for a short time | far more than it weighs | |

Computed from the motors' pages; for the gear motors a quarter of stall torque, for the swerve modules REV's 5.50:1 gear [1]. Three things
to read from it:

- **A bigger wheel climbs better but pushes less.** Choose the smallest wheel that crosses your door sills.
- **Bus servos are strong enough and too slow.** They suit a robot that creeps between table and shelf.
- **Speed is easy.** 0.5 to 1 m/s is plenty indoors, and a robot with an arm out must go slower.

## Casters

Models: [Wheels and casters](../components/mechanical/wheel-caster.md).

- **Load:** divide the robot's mass by three, not four. On an uneven floor one caster hangs in the air [2].
- **Wheel size:** at least three times the height of the step it crosses [2]. A 50 mm caster manages about 15 mm.
- **How many?** One caster gives three points that always touch, and a small stance. Four casters around two fixed drive wheels stand wide,
  but a drive wheel can lose the floor: put springs on the drive wheels, or use two casters.
- **A swivelling caster kicks the robot sideways** when it reverses. Leave room for its whole circle, and test backing up slowly.

## Keep it standing

- **Put the battery and the motors as low as possible, and between the wheels.** [Mobile ALOHA](../robots/mobile-aloha.md) uses its battery as
  ballast for this reason.
- **Draw the shape between the points that touch the floor.** The centre of mass must stay inside it with the arms stretched out, on a
  ramp and while braking. Keep a margin of a few centimetres. [Work out where it tips](../concepts/tipping-and-braking.md), and check it in a [simulation](../build-with-ai/simulation/steps.md).
- **Try it:** load the base with weights, drive, brake hard and measure the motor current. TidyBot++'s
  authors loaded their base to 122 kg [3].

## Which driver

| Motor | Driver |
|---|---|
| Gear motors | [DRV8833, TB6612FNG or a bigger H-bridge](../components/motor-drivers/dc-motor-driver.md), with a PID loop on the microcontroller; or a board that holds the speed of four motors by itself |
| DDSM115 | inside the wheel; RS485 from any microcontroller, or [Waveshare's ESP32 board for them](../components/motors/waveshare-ddsm115.md) |
| ZLTECH hub motors | [ZLAC8015D](../components/motor-drivers/zltech-zlac8015d.md), one for two wheels |
| Hoverboard wheels | [ODrive](../components/motor-drivers/odrive.md), or their own board with free firmware |
| Swerve modules | two SPARK MAX a module, over CAN |

**A base must stop when nobody commands it.** Set a timeout in the driver or the microcontroller, add an emergency stop that needs no
computer, and remember that none of these motors holds a slope with the power off:
[Size the power and the emergency stop](size-the-power-and-the-emergency-stop.md).

## When the answer changes

- **Only hard floors and no ramps:** the motors carry about twice the mass in the table.
- **You own a hoverboard:** start with it. Its weak point is slow driving.
- **You want to start tomorrow:** buy a finished base. A [TurtleBot](../robots/turtlebot.md) carries sensors, an AgileX Tracer
  carries the four arms of [Mobile ALOHA](../robots/mobile-aloha.md).
- **Learning on a table:** [Makerspet](../robots/makerspet.md) and [ROSMO](../robots/rosmo.md) show the whole small base with files and code.

## Sources

1. [YAGSL: gear ratios of common swerve modules](https://yagsl.yassrobotics.com/reference/standard-conversion-factors), accessed 2026-12-23
2. [CasterHQ: casters for uneven floors, a seller's guide](https://casterhq.com/blogs/caster-university/casters-for-uneven-floors), accessed 2026-12-23
3. [TidyBot++ paper](https://arxiv.org/abs/2412.10447), accessed 2026-11-18
