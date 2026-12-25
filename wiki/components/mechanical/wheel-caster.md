---
type: part
name: Wheels and casters
summary: "Wheels without a motor: omni and mecanum wheels that also roll sideways, rubber wheels that grip, and the ball or swivel caster that only supports. Which fits which robot, how to join a wheel to a shaft, and why sideways costs grip, height and exact counting."
tags: [low-cost, beginner-friendly, 3d-printed]
keywords: [wheel, omni-wheel, omniwheel, mecanum, mecanum-wheel, traction-wheel, colson, swerve, caster, ball-caster, swivel-caster, hub, wheel-hub, d-shaft, set-screw, durometer, shore, lekiwi, holonomic, skid-steer]
kind: [wheel, caster]
alternatives: [waveshare-ddsm115, zltech-zllg, rev-maxswerve]
evidence: researched
last_verified: 2026-12-25
---

# Wheels and casters

For wheels that you put on a motor of your own. A wheel with the motor inside saves the hub and the gearbox:
[DDSM115](../motors/waveshare-ddsm115.md) for small robots, [ZLTECH's hub motors](../motors/zltech-zllg.md) for heavy ones. Which base your robot
needs is worked out in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Wheel**

| Model | Maker | Wheel (mm) | Bore (mm) | Load (kg) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| Mecanum wheel set, 96 mm (3213-3606-0002) | goBILDA | 96 | — | — | 207 | — | — | [$169.99](https://www.gobilda.com/96mm-mecanum-wheel-set-70a-durometer-bearing-supported-rollers/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/96mm-mecanum-wheel-set-70a-durometer-bearing-supported-rollers/) | The price is for all four, the mass for one. The rollers turn in ball bearings |
| Omni wheel, 96 mm (3624-0014-0096) | goBILDA | 96 | 14 | — | 119 | — | — | [$21.99](https://www.gobilda.com/96mm-omni-wheel-14mm-bore-50a-durometer/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/96mm-omni-wheel-14mm-bore-50a-durometer/) | Screws to goBILDA's hubs on its 16 or 32 mm pattern. Rollers of 50 Shore A |
| 4" omni-directional wheel (276-8107) | VEX Robotics | 101.6 | — | — | 105 | — | — | — | [2026-12-25](https://www.vexrobotics.com/wheels.html) | Sold in pairs. The shop showed only Hong Kong dollars, HK$255 for two. Made for VEX's square shafts, so another motor needs a printed hub |
| 100 mm omni wheel (14049) | Nexus Robot | 100 | — | 20 | 290 | Ø100 × 16 | — | [$23.69](https://www.robotshop.com/products/100mm-omnidirectional-wheel-brass-bearing-rollers), 2026-12-25 | [2026-12-25](https://www.robotshop.com/products/100mm-omnidirectional-wheel-brass-bearing-rollers), a seller's figures | 18 rubber rollers on brass tubes. The hub for your shaft is sold apart. The price has the US customs duty in it |
| Hogback wheel, 96 mm (3626-0014-0096) | goBILDA | 96 | — | — | 82 | — | — | [$9.99](https://www.gobilda.com/hogback-traction-wheel-96mm-diameter-50a-durometer/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/hogback-traction-wheel-96mm-diameter-50a-durometer/) | Silicone rubber of 50 Shore A. Needs a hub for your shaft |
| Wheel 90×10 mm, pair (1439) | Pololu | 90 | 3 | — | 23 | Ø90 × 10 | — | [$9.49](https://www.pololu.com/product/1439), 2026-12-25 | [2026-12-25](https://www.pololu.com/product/1439/specs) | The price is for two. The hole has a D shape. A hub screws on for thicker shafts |
| Colson wheel, 4 in (am-5171) | Swerve Drive Specialties | 100 | — | — | — | Ø100 × 38 | — | [$18](https://andymark.com/products/sds-colson-wheel), 2026-12-25 | [2026-12-25](https://andymark.com/products/sds-colson-wheel), a seller's figures | Made to fit SDS MK4 and MK4i modules. The price is for the wheel alone; with a hub or a gear it costs more. 38 mm is 1.5 in |
| 43 mm wheel for an N20 motor | Maker's Pet | 43 | 3 | 0.23 | 6 | — | — | [$3.50](https://makerspet.com/product/43mm-wheel-for-n20-motor/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/43mm-wheel-for-n20-motor/) | The price is for one. The load is the maker's guess. Push it on once: each time it gets looser |

**Caster**

| Model | Maker | Wheel (mm) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Ball caster, 3/4" metal (955) | Pololu | 19 | 30 | — | [$4.49](https://www.pololu.com/product/955), 2026-12-25 | [2026-12-25](https://www.pololu.com/product/955) | 20 to 28 mm high, with its spacers. The diameter is that of the ball |
| Ball caster, 1" plastic (2691) | Pololu | 25.4 | 16.5 | — | [$5.95](https://www.pololu.com/product/2691), 2026-12-25 | [2026-12-25](https://www.pololu.com/product/2691) | 29 mm high. The diameter is that of the ball |
| Swivel caster, M8 stud (3621-0001-0001) | goBILDA | — | 105 | — | [$7.99](https://www.gobilda.com/swivel-caster-wheel-m8-x-1-25mm-male-stud/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/swivel-caster-wheel-m8-x-1-25mm-male-stud/) | Polyurethane on a ball-bearing swivel. The page names neither its load nor its height |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| A small robot on 3 mm motor shafts | two 90 x 10 mm wheels and a ball caster | pushed on by hand, no hub |
| Two or four driven wheels, up to a few kilograms | Hogback wheel, 96 mm | grips, and turns on the spot with less scrubbing, says its maker |
| Three wheels, every direction, like [LeKiwi](../../robots/lekiwi.md) | the 100 mm Nexus wheel, or VEX's 4 in one | both are in LeKiwi's parts list [1] |
| The same with goBILDA parts | goBILDA's 96 mm omni wheel | screws to its hubs |
| Four wheels, every direction, smooth floor | the 96 mm mecanum set | the rollers have ball bearings |
| A heavy base with [swerve modules](../motors/rev-maxswerve.md) | Colson wheel, 4 in | [CMU's Pixel](../../robots/cmu-pixel.md) drives on Colson wheels |
| The third foot, up to a kilogram or two | a ball caster | small and light |
| The third foot of anything heavier | a swivel caster | rolls over a sill that stops a ball |

## Using it

- **How fast must each wheel turn?** [Wheels and odometry](../../concepts/wheels-and-odometry.md) computes it for omni, mecanum and two wheels.
- **The hub is half the work.** Order it with the wheel: the wheel has holes for screws, the motor a round or a D-shaped shaft, and the hub joins the two. A
  clamping hub holds better than a set screw.
- **Three omni wheels stand 120° apart,** with the shafts pointing to the middle. Three always touch the floor.
- **Four mecanum wheels** need a left and a right kind. Seen from above, the rollers form an X. Built the other way, the robot does not turn.
- **All four must press on the floor.** Give a mecanum base a hinge between front and back, or a frame that twists a little.
- **Load:** divide the robot's mass by one wheel less than it has. Of the wheels here only the Nexus one has a figure, 20 kg [2]. Test the others with
  twice the load.
- **A wheel pushes with torque ÷ radius.** A bigger one is faster and weaker.

## Traps

- **Sideways is not free.** Rollers slip, count badly and jump on tiles and cables. Correct the position with a camera, a lidar or a gyroscope.
- **Omni and mecanum wheels stop at a door sill** that a rubber wheel of the same size climbs, because their rollers are small.
- **Hair and threads** wind around rollers and ball casters. Clean them each month.
- **A ball caster scratches soft floors** and collects dust. On carpet take a swivel caster.
- **A swivel caster kicks** when the robot reverses: leave room for its whole circle.
- **VEX wheels fit VEX's square shafts.** For another motor print a hub, as LeKiwi does.
- **Wet or dusty floors** take half the grip away. Test braking there, not in the lab.

## Alternatives

- [Swerve modules](../motors/rev-maxswerve.md): sideways on rubber, for a heavy robot and a larger budget.
- [Hoverboard wheels](../motors/hoverboard-hub-motor.md): motor, tyre and bearing in one, used ones for little money.

## Sources

1. [LeKiwi: bill of materials](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/BOM.md), accessed 2026-12-25
2. [RobotShop: Nexus Robot 100 mm omni wheel](https://www.robotshop.com/products/100mm-omnidirectional-wheel-brass-bearing-rollers), accessed 2026-12-25
