---
type: part
name: Wheels and casters
summary: "Wheels without a motor: omni and mecanum wheels that also roll sideways, rubber wheels that grip, and the ball or swivel caster that only supports. Which fits which robot, how to join a wheel to a shaft, and why sideways costs grip, height and exact counting."
tags: [low-cost, beginner-friendly, 3d-printed]
keywords: [wheel, omni-wheel, omniwheel, mecanum, mecanum-wheel, traction-wheel, colson, swerve, caster, ball-caster, swivel-caster, hub, wheel-hub, d-shaft, set-screw, durometer, shore, lekiwi, holonomic, skid-steer, dfrobot, fit0654, fit0662, yahboom, tyre, hex-coupling]
kind: [wheel, caster]
alternatives: [waveshare-ddsm115, zltech-zllg, rev-maxswerve]
evidence: researched
last_verified: 2026-12-29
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
| Omni wheel, 72 mm (3624-0014-0072) | goBILDA | 72 | 14 | — | 89 | — | — | [$19.99](https://www.gobilda.com/72mm-omni-wheel-14mm-bore-50a-durometer/), 2026-12-28 | [2026-12-28](https://www.gobilda.com/72mm-omni-wheel-14mm-bore-50a-durometer/) | 28 mm wide by the maker's STEP. To run free it turns on two flanged bearings of 8 x 14 mm |
| 4" omni-directional wheel (276-8107) | VEX Robotics | 101.6 | — | — | 105 | — | — | — | [2026-12-25](https://www.vexrobotics.com/wheels.html) | Sold in pairs. The shop showed only Hong Kong dollars, HK$255 for two. Made for VEX's square shafts, so another motor needs a printed hub |
| 100 mm omni wheel (14049) | Nexus Robot | 100 | — | 20 | 290 | Ø100 × 16 | — | [$23.69](https://www.robotshop.com/products/100mm-omnidirectional-wheel-brass-bearing-rollers), 2026-12-25 | [2026-12-25](https://www.robotshop.com/products/100mm-omnidirectional-wheel-brass-bearing-rollers), a seller's figures | 18 rubber rollers on brass tubes. The hub for your shaft is sold apart. The price has the US customs duty in it |
| Hogback wheel, 96 mm (3626-0014-0096) | goBILDA | 96 | — | — | 82 | — | — | [$9.99](https://www.gobilda.com/hogback-traction-wheel-96mm-diameter-50a-durometer/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/hogback-traction-wheel-96mm-diameter-50a-durometer/) | Silicone rubber of 50 Shore A. Needs a hub for your shaft |
| Wheel 90×10 mm, pair (1439) | Pololu | 90 | 3 | — | 23 | Ø90 × 10 | — | [$9.49](https://www.pololu.com/product/1439), 2026-12-25 | [2026-12-25](https://www.pololu.com/product/1439/specs) | The price is for two. The hole has a D shape. A hub screws on for thicker shafts |
| Colson wheel, 4 in (am-5171) | Swerve Drive Specialties | 100 | — | — | — | Ø100 × 38 | — | [$18](https://andymark.com/products/sds-colson-wheel), 2026-12-25 | [2026-12-25](https://andymark.com/products/sds-colson-wheel), a seller's figures | Made to fit SDS MK4 and MK4i modules. The price is for the wheel alone; with a hub or a gear it costs more. 38 mm is 1.5 in |
| 43 mm wheel for an N20 motor | Maker's Pet | 43 | 3 | 0.23 | 6 | — | — | [$3.50](https://makerspet.com/product/43mm-wheel-for-n20-motor/), 2026-12-25 | [2026-12-25](https://makerspet.com/product/43mm-wheel-for-n20-motor/) | The price is for one. The load is the maker's guess. Push it on once: each time it gets looser |
| Mecanum wheels, 48 mm, set of four (FIT0662-1) | DFRobot | 48 | — | — | — | — | — | [$15.60](https://www.dfrobot.com/product-2041.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2041.html) | The price is for four, two left and two right. 24.5 mm wide. A hexagonal hole of 7 mm: the coupling for your motor shaft is bought apart. Plastic, nine rollers of silicone rubber |
| Mecanum wheels, 80 mm, set of four (FIT0654-1) | DFRobot | 80 | — | 10 | — | — | — | [$19.60](https://www.dfrobot.com/product-2042.html), 2026-12-29 | [2026-12-29](https://www.dfrobot.com/product-2042.html) | The price is for four, two left and two right. 37.5 mm wide. A hexagonal hole of 7 mm: the coupling is bought apart. The maker does not say whether the 10 kg are for one wheel. 18 sets in stock on the day |
| Mecanum wheels, 97 mm, set of four with 6 mm couplings | Yahboom | 97 | — | — | 143 | Ø97 × 47.6 | — | [$35.60](https://www.yahboom.store/products/mecanum-wheel), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/mecanum-wheel) | The price is for all four, two left and two right, the mass for one. The maker names no load. The same with 3 mm couplings. 80 mm $25.09 in ABS or $34.60 in nylon, 65 mm $29.70, 60 mm for TT motors $26.99 |
| Rubber wheel, 65 mm, classic | Yahboom | 67.5 | — | — | 36.5 | Ø67.5 × 26.5 | — | [$1.29](https://www.yahboom.store/products/wheel-set), 2026-12-29 | [2026-12-29](https://www.yahboom.store/products/wheel-set) | For one wheel. Its real diameter is 67.5 mm: put that into your program. A coupling for a shaft of 3 or 6 mm costs $0.49 more |

**Caster**

| Model | Maker | Wheel (mm) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Ball caster, 3/4" metal (955) | Pololu | 19 | 30 | — | [$4.49](https://www.pololu.com/product/955), 2026-12-25 | [2026-12-25](https://www.pololu.com/product/955) | 20 to 28 mm high, with its spacers. The diameter is that of the ball |
| Ball caster, 1" plastic (2691) | Pololu | 25.4 | 16.5 | — | [$5.95](https://www.pololu.com/product/2691), 2026-12-25 | [2026-12-25](https://www.pololu.com/product/2691) | 29 mm high. The diameter is that of the ball |
| Swivel caster, M8 stud (3621-0001-0001) | goBILDA | — | 105 | — | [$7.99](https://www.gobilda.com/swivel-caster-wheel-m8-x-1-25mm-male-stud/), 2026-12-25 | [2026-12-25](https://www.gobilda.com/swivel-caster-wheel-m8-x-1-25mm-male-stud/) | Polyurethane on a ball-bearing swivel. The page names neither its load nor its height |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| Mecanum wheel set, 96 mm (3213-3606-0002) | [STEP](https://www.gobilda.com/content/step_files/3213-3606-0002.zip) |
| Omni wheel, 96 mm (3624-0014-0096) | [STEP](https://www.gobilda.com/content/step_files/3624-0014-0096.zip) |
| Omni wheel, 72 mm (3624-0014-0072) | [STEP](https://www.gobilda.com/content/step_files/3624-0014-0072.zip) |
| Hogback wheel, 96 mm (3626-0014-0096) | [STEP](https://www.gobilda.com/content/step_files/3626-0014-0096.zip) |
| Ball caster, 3/4" metal (955) | [STEP](https://www.pololu.com/file/0J1641/pololu-ball-caster-with-0-750in-metal-ball.step) |
| Ball caster, 1" plastic (2691) | [STEP](https://www.pololu.com/file/0J1176/pololu-ball-caster-with-1in-plastic-ball-and-plastic-rollers.step) |
| Swivel caster, M8 stud (3621-0001-0001) | [STEP](https://www.gobilda.com/content/step_files/3621-0001-0001.zip) |
| 43 mm wheel for an N20 motor | [STEP](https://github.com/makerspet/store/blob/main/WHEEL-43MM/v1.0.0/Wheel_43mm_v100.step), licence Apache-2.0 |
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
| The same for a first small robot | DFRobot's sets of 48 or 80 mm | a ninth of the price, in plastic. Order the couplings for their hexagonal hole of 7 mm with them |
| The same, larger, with the couplings in the bag | Yahboom's set of 97 mm | plastic too, 143 g a wheel, for motor shafts of 6 or 3 mm. No word on its load |
| Two driven wheels of a small car, for almost nothing | Yahboom's 65 mm tyre and a coupling | soft rubber over foam. Measure it: the maker's own table says 67.5 mm, and with 65 in the program the robot drives 4 % too far (computed) |
| A heavy base with [swerve modules](../motors/rev-maxswerve.md) | Colson wheel, 4 in | [CMU's Pixel](../../robots/cmu-pixel.md) drives on Colson wheels |
| The third foot, up to a kilogram or two | a ball caster | small and light |
| The third foot of anything heavier | a swivel caster | rolls over a sill that stops a ball |
| Two free feet in front, under an [arm that reaches forward](../../guides/choose-a-base-and-its-motors.md#casters-in-front-or-behind-when-an-arm-reaches-forward) | two 72 mm omni wheels | they need no room to swing and do not kick when the robot backs up |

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

## Over a sill

A wheel of radius r climbs a sharp edge of height h when it is pulled with load × √(h · (2r − h)) ÷ (r − h) [3]. From that (computed, slow driving, rigid wheel):

| Free wheel or ball | 10 mm edge | 13 mm | 20 mm |
|---|---|---|---|
| ball, 25 mm | 4.6 × its load | never | never |
| 40 mm | 1.7 × | 2.7 × | never |
| 50 mm | 1.3 × | 1.8 × | 4.9 × |
| 60 mm | 1.1 × | 1.5 × | 2.8 × |
| 75 mm | 0.9 × | 1.2 × | 1.9 × |

**A driven wheel has the same limit in its grip.** Standing before the edge, a 100 mm tyre needs friction of 0.74 for 10 mm and 1.3 for 20 mm; rubber on a clean floor gives 0.6 to 0.9 (assumed). Two things help: **a run-up**, which is worth up to 6 mm at 0.35 m/s,
and **a bevelled sill**. So 20 mm with a sharp edge is no task for a small robot without sprung or lifting wheels.

**What makers promise:** [TurtleBot3](../../robots/turtlebot3.md) 10 mm [4], Kobuki 12 mm on 70 mm wheels [5], every Roomba 16 mm [6].

**On carpet** a small wheel rolls much harder: a 75 mm wheelchair caster under 10 kg took 0.9 N on tile and 5.6 N on low pile, a 100 mm one 0.6 and 3.4 N (measured by M. Huang [7]). Nobody we found has measured balls, or thick pile.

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
3. [University College Cork: pulling a wheel over a step, problem 7.2.1](https://www.ucc.ie/en/media/electronicjournals/understandingphysics/pdfs/solutions/chapter7solutions/7.2.1Solution.pdf), accessed 2026-12-28
4. [ROBOTIS: TurtleBot3 features](https://emanual.robotis.com/docs/en/platform/turtlebot3/features/), accessed 2026-12-28
5. [Kobuki: specifications](https://kobuki.readthedocs.io/en/devel/specifications.html), accessed 2026-12-28
6. [iRobot: the highest threshold that Roomba crosses](https://homesupport.irobot.com/articles/en_US/Knowledge/5825), accessed 2026-12-28
7. [M. Huang, Georgia Tech, 2017: rolling resistance of wheelchair casters and wheels, tables 12 and 13](https://repository.gatech.edu/server/api/core/bitstreams/5ccf90db-a8dd-4f49-a172-9ffa98ddcabb/content), accessed 2026-12-28
